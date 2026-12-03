"""The official RoboCasa environment in the server process: build, reset, step, render, read.

Runs in the RoboCasa Python environment (robosuite master, robocasa with the determinism patch,
MuJoCo).  Nothing here is seen by the model directly; :mod:`.server` answers the episode side.

Frame: everything the episode side gets is in the *start frame*, the base frame at the start of the
episode: origin on the floor under the base (body ``mobilebase0_base``), +x forward, +y left, +z up.
It stays fixed while the base drives.  Base and hand poses are the forward kinematics of the robot's
own joints (proprioception); cameras are given as pinhole models in the same frame.

Hand orientation ("tool" axes): x points from the wrist out between the fingers (the approach
direction), y is the line the fingers open along, z = x × y.
"""

from __future__ import annotations

import contextlib
import time

import numpy as np

from .. import arm as A
from ..arm import planar, planar_pose  # noqa: F401  (the server builds base poses with them)
from ..gpucheck import check_depth, check_time
from . import protocol as P

GRIP_SITE = "gripper0_right_grip_site"
BASE_BODY = "mobilebase0_base"
ARM_BASE_BODY = "robot0_link0"
SHOULDER_BODY = "robot0_link2"
FINGER_JOINTS = ("gripper0_right_finger_joint1", "gripper0_right_finger_joint2")
FINGER_STROKE_M = 0.08
TORSO_JOINT = "mobilebase0_joint_torso_height"
ROBOT_PREFIXES = ("robot0_", "gripper0_", "mobilebase0_")
#: the robot's root body (child of the world): the base's joints (two slides and the heading) move the base in its frame
ROOT_BODY = "robot0_base"
#: start perturbation: draws tried (the range halved every 10), the clearance the robot keeps to the kitchen (m; the
#: floor left out; never more than the recorded start's own), looked for up to PERTURB_MARGIN
PERTURB_TRIES = 30
PERTURB_CLEARANCE = 0.04
PERTURB_MARGIN = 0.06
SITE_TO_TOOL = A.PANDA_SITE_TO_TOOL
#: System1's raw 16-d state, in this order (sys1_sys2 sim/subtask_env.py STATE_OBS_KEYS)
S1_STATE_KEYS = ("robot0_base_pos", "robot0_base_quat", "robot0_base_to_eef_pos", "robot0_base_to_eef_quat",
                 "robot0_gripper_qpos")
#: stream that keeps the reset's unseeded generators apart from env.rng (seeded with the bare seed)
FALLBACK_STREAM = 0x5EED


def make(task: str, size: int = P.IMAGE_SIZE, split: str = "pretrain50"):
    """The environment as robocasa's create_env builds it for the split (pictures are rendered on
    demand only)."""
    import robocasa  # noqa: F401  (registers the kitchen tasks)
    import robosuite
    from robosuite.controllers import load_composite_controller_config

    if P.split_of(split) in ("pretrain", "demo"):  # create_env(split="pretrain"): the seed draws the kitchen
        # (demo: replaced by the recorded episode's own scene at reset)
        scene = dict(layout_ids=P.PRETRAIN_SCENES, style_ids=P.PRETRAIN_SCENES, layout_and_style_ids=None)
    else:  # reset() narrows the list to the kitchen of the seed
        scene = dict(layout_ids=None, style_ids=None, layout_and_style_ids=[tuple(k) for k in P.PRETRAIN50])
    return robosuite.make(
        env_name=task,
        robots=P.ROBOT,
        controller_configs=load_composite_controller_config(controller=None, robot=P.ROBOT),
        camera_names=list(P.CAMERAS.values()),
        camera_widths=size,
        camera_heights=size,
        has_renderer=False,
        has_offscreen_renderer=True,
        use_camera_obs=False,
        use_object_obs=True,
        translucent_robot=False,
        generative_textures=None,
        randomize_cameras=False,
        obj_instance_split="pretrain",
        **scene,
        ignore_done=True,
    )


@contextlib.contextmanager
def _seeded_fallbacks(seed: int):
    """While open, ``np.random.default_rng()`` without a seed draws from a stream of ``seed`` (parts of
    the reset ask for a fresh generator instead of using env.rng)."""
    original = np.random.default_rng
    stream = np.random.SeedSequence([int(seed), FALLBACK_STREAM])

    def default_rng(seed=None):
        return original(stream.spawn(1)[0] if seed is None else seed)

    np.random.default_rng = default_rng
    try:
        yield
    finally:
        np.random.default_rng = original


def _plain_json(value):
    """json.dumps default for RoboCasa's episode meta (numpy values, tuples of them)."""
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    return repr(value)


class Trajectory:
    """Every control step of an episode, for System1's training data: the three cameras at ``size`` (JPEG) and
    System1's raw state just before the step, the 12-d action stepped, the gripper's command level, and the
    subgoal the step served and who moved (``agent``: the robot calls, ``s1``: System1).  Written to
    ``folder`` in chunks (``steps_NNNNN.npz``: arrays per step; the JPEG bytes of all three cameras end to end
    in ``jpeg`` with their ``offsets``) and an index ``trajectory.json``.

    For replay (re-rendering at another size or camera, re-checking the task, other labels later) each
    step also keeps MuJoCo's full state before it (``sim_state``: robosuite's ``sim.get_state().flatten()``,
    time + qpos + qvel), and the episode's scene is kept once: ``model.xml.gz`` (the MJCF the scene was
    built from) and ``scene.json`` (RoboCasa's episode meta, as its datasets store them)."""

    def __init__(self, folder, size: int = 256, every: int = 100, quality: int = 95):
        from pathlib import Path

        self.folder = Path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)
        self.size, self.every, self.quality = int(size), int(every), int(quality)
        self.rows: list[dict] = []
        self.chunks: list[str] = []
        self.labels: list[list] = []  # [first step, subgoal, by]

    def write_scene(self, env) -> None:
        """The scene of the episode (once, after the reset): the model's MJCF and RoboCasa's episode meta."""
        import gzip
        import json

        try:
            xml = env.sim.model.get_xml()
            (self.folder / "model.xml.gz").write_bytes(gzip.compress(xml.encode() if isinstance(xml, str) else xml))
        except Exception as exc:  # noqa: BLE001 - the record is best effort; the episode goes on
            (self.folder / "model.xml.error").write_text(f"{type(exc).__name__}: {exc}")
        meta = env.get_ep_meta() if hasattr(env, "get_ep_meta") else {}
        (self.folder / "scene.json").write_text(json.dumps(meta, default=_plain_json))

    def add(self, step: int, images: dict, raw16, action, level: float, label, by: str, cams: dict | None = None,
            sim_state=None) -> None:
        import io

        from PIL import Image

        jpegs = []
        for cam in P.CAMERAS:
            buf = io.BytesIO()
            Image.fromarray(np.asarray(images[cam], np.uint8)).save(buf, format="JPEG", quality=self.quality)
            jpegs.append(buf.getvalue())
        if not self.labels or self.labels[-1][1:] != [label, by]:
            self.labels.append([int(step), label, by])
        poses = np.stack([np.asarray(cams[c]["pose"], np.float32) for c in P.CAMERAS]) if cams else np.zeros((3, 4, 4), np.float32)
        focal = np.array([float(cams[c]["focal"]) for c in P.CAMERAS], np.float32) if cams else np.zeros(3, np.float32)
        self.rows.append({"step": int(step), "jpegs": jpegs, "raw16": np.asarray(raw16, np.float32),
                          "action": np.asarray(action, np.float32), "level": float(level), "cam_pose": poses,
                          "cam_focal": focal,
                          "sim_state": None if sim_state is None else np.asarray(sim_state, np.float64)})
        if len(self.rows) >= self.every:
            self.flush()

    def flush(self, final: dict | None = None) -> None:
        import json

        if self.rows:
            blobs = [b for r in self.rows for b in r["jpegs"]]
            offsets = np.cumsum([0] + [len(b) for b in blobs]).astype(np.int64)
            name = f"steps_{self.rows[0]['step']:05d}.npz"
            extra = {}
            states = [r["sim_state"] for r in self.rows]
            if all(x is not None for x in states) and len({x.shape for x in states}) == 1:
                extra["sim_state"] = np.stack(states)
            np.savez(self.folder / name, step=np.array([r["step"] for r in self.rows], np.int32),
                     raw16=np.stack([r["raw16"] for r in self.rows]), action=np.stack([r["action"] for r in self.rows]),
                     level=np.array([r["level"] for r in self.rows], np.float32),
                     jpeg=np.frombuffer(b"".join(blobs), np.uint8), offsets=offsets,
                     cams=np.array(list(P.CAMERAS)), cam_pose=np.stack([r["cam_pose"] for r in self.rows]),
                     cam_focal=np.stack([r["cam_focal"] for r in self.rows]), **extra)
            self.chunks.append(name)
            self.rows = []
        index = {"size": self.size, "cams": list(P.CAMERAS), "chunks": self.chunks, "labels": self.labels,
                 "action_layout": "robosuite: [0:3] eef pos, [3:6] eef rot (OSC delta), [6] gripper, [7:10] base, "
                                  "[10] torso, [11] mode (-1 arm, +1 base)",
                 "state_layout": "raw16: " + ", ".join(S1_STATE_KEYS),
                 "cam_layout": ("cam_pose: per step and camera, the camera's pose in the start frame (MuJoCo axes: "
                                "it looks along -z, +y up the picture); cam_focal: its focal length in pixels at "
                                "this size; the picture is upright, (column, row) from the top-left"),
                 "sim_state_layout": ("sim_state: robosuite env.sim.get_state().flatten() before the step (time, "
                                      "qpos, qvel); with model.xml.gz and scene.json it replays the episode"),
                 "step_hz": round(1.0 / P.STEP_S, 3)}
        if final:
            index.update(final)
        (self.folder / "trajectory.json").write_text(json.dumps(index))


class Demos:
    """Split ``demo``: a task's recorded episodes (``$HEXASHELL_ROBOCASA_DEMOS/<Task>/index.json`` and one
    ``<id>.npz`` per episode: ``state`` = the recording's first MuJoCo state, ``model_xml_gz``, ``ep_meta``)."""

    def __init__(self, task: str, root: str | None = None):
        import json
        import os
        from pathlib import Path

        root = root or os.environ.get(P.DEMOS_ENV)
        if not root:
            raise ValueError(f"split demo needs ${P.DEMOS_ENV}: the folder of the recorded episodes' first states")
        self.folder = Path(root) / task
        index = self.folder / "index.json"
        if not index.exists():
            raise ValueError(f"no recorded episodes of {task} in {Path(root)} (no {task}/index.json)")
        self.episodes = json.loads(index.read_text())["episodes"]

    def __len__(self) -> int:
        return len(self.episodes)

    def load(self, n: int) -> dict:
        """Episode ``n``: its id, first state, scene XML and episode meta (JSON text)."""
        import gzip

        if not 0 <= int(n) < len(self.episodes):
            raise ValueError(f"split demo: seed {n} is not one of the {len(self.episodes)} recorded episodes "
                             f"(0-{len(self.episodes) - 1})")
        row = self.episodes[int(n)]
        with np.load(self.folder / f"{row['id']}.npz", allow_pickle=False) as z:
            return {"id": row["id"], "source": row.get("source"), "n_frames": int(z["n_frames"]),
                    "state": np.asarray(z["state"], np.float64),
                    "model": gzip.decompress(z["model_xml_gz"].tobytes()).decode(),
                    "ep_meta": z["ep_meta"].tobytes().decode()}


def reset_to_recorded(env, demo: dict) -> None:
    """RoboCasa's ``playback_dataset.reset_to`` (robosuite >= 1.4) without its lerobot import: the recorded
    episode's scene, then its first state."""
    import json

    env.set_ep_meta(json.loads(demo["ep_meta"]))
    env.reset()  # needed: reset_from_xml_string alone does not reload the model
    env.reset_from_xml_string(env.edit_model_xml(demo["model"]))
    env.sim.reset()
    env.sim.set_state_from_flattened(demo["state"])
    env.sim.forward()
    sync_placed_fixtures(env)
    restore_task_choices(env, json.loads(demo["ep_meta"]))
    if hasattr(env, "update_state"):
        env.update_state()


def restore_task_choices(env, ep_meta: dict) -> list[str]:
    """Task attributes RoboCasa sets only while drawing a fresh scene (in ``_get_obj_cfgs``), which a recorded scene
    (its object configs replayed from ``ep_meta``) never sets, taken from the recording: RecycleBottlesByType's
    ``choice`` (the mystery bottle's group, read by its success check). Returns the attributes set."""
    done = []
    cfgs = {str(c.get("name")): c for c in ep_meta.get("object_cfgs") or [] if isinstance(c, dict)}
    if type(env).__name__ == "RecycleBottlesByType" and not hasattr(env, "choice") and "mystery_middle" in cfgs:
        env.choice = cfgs["mystery_middle"].get("obj_groups")
        done.append("choice")
    return done


def sync_placed_fixtures(env) -> dict[str, float]:
    """After a recorded scene is loaded: the fixtures RoboCasa placed at random during ``env.reset()`` (its
    ``fxtr_placements``: the blender, toaster, coffee machine, kettle, stand mixer, accessories...) take the poses they
    have in the loaded scene.  ``reset_from_xml_string`` rebuilds the simulation but not RoboCasa's Python fixture
    objects, so without this their positions are a fresh random draw, not the scene the robot sees, and every success
    check or reference that uses them is off (CloseBlenderLid's closed-lid position from the blender's: 2/30 in
    si_sub50 round 0 with the lid seated).  Returns how far (m) each was moved."""
    from robosuite.utils import transform_utils as T

    m, d = env.sim.model._model, env.sim.data._data
    moved = {}
    for name, value in list((getattr(env, "fxtr_placements", None) or {}).items()):
        fx = value[2] if isinstance(value, (tuple, list)) and len(value) >= 3 else None
        body = getattr(fx, "root_body", None)
        if fx is None or not body:
            continue
        try:
            bid = m.body(body).id
        except KeyError:
            continue
        if int(m.body_parentid[bid]) != 0:  # placed fixtures are children of the world body: pos is in its frame
            continue
        new, old = np.array(d.xpos[bid], float), np.asarray(fx.pos, float)
        fx.set_pos(new)
        fx.set_euler(T.mat2euler(np.array(d.xmat[bid], float).reshape(3, 3)))
        if hasattr(fx, "lid_closed_pos"):  # the blender's, cached from its old position
            fx.lid_closed_pos = None
        moved[name] = round(float(np.linalg.norm(new[:2] - old[:2])), 4)
    return moved


class CasaSim:
    """One task's environment; ``reset(seed)`` starts an episode."""

    def __init__(self, task: str, size: int = P.IMAGE_SIZE, split: str = "pretrain50"):
        P.task_set(task)
        self.task = task
        self.size = int(size)
        self.split = P.split_of(split)
        self.horizon = P.HORIZON[task]
        self.env = make(task, self.size, self.split)
        self.demos = Demos(task) if self.split == "demo" else None
        self.steps = 0
        self.success = False
        self.drawn = False  # a picture rendered since the episode began
        self.facts: dict = {}
        #: the step-by-step record (None: not kept), and the subgoal the steps serve and who moves
        self.trajectory: Trajectory | None = None
        self.label: str | None = None
        self.label_by = "agent"

    # -- episode ---------------------------------------------------------------------------------
    def reset(self, seed: int, perturb: dict | None = None) -> dict:
        """Start episode ``seed``; ``perturb`` ({"shift": m, "turn": deg, "salt": int}): then move the base by a
        random offset from where the episode began (:meth:`perturb_start`), a data augmentation."""
        env, seed = self.env, int(seed)
        if self.split == "pretrain50":
            layout, style = P.kitchen(seed, env.EXCLUDE_LAYOUTS, env.EXCLUDE_STYLES, P.skipped(self.task, seed))
            env.layout_and_style_ids = [(layout, style)]
        env.seed = seed
        env.rng = np.random.default_rng(seed)
        np.random.seed(seed)
        saved = getattr(self, "_root_saved", None)
        if saved is not None:  # a perturbed start's root pose, should the reset keep the model
            m, root, pos0, quat0 = saved
            m.body_pos[root], m.body_quat[root] = pos0, quat0
            self._root_saved = None
        if env.sim is not None and env.hard_reset and not env.deterministic_reset:
            env._destroy_sim()  # robosuite frees the old sim only for its own viewer: it would leak
        demo = self.demos.load(seed) if self.demos is not None else None
        with _seeded_fallbacks(seed):
            if demo is None:
                env.reset()
            else:  # the recorded episode, exactly as recorded
                reset_to_recorded(env, demo)
        if self.split != "pretrain50":  # the kitchen the seed drew (demo: the recording's)
            layout, style = int(env.layout_id), int(env.style_id)
        self.model = env.sim.model._model
        self.data = env.sim.data._data
        self.steps = 0
        self.success = False
        self.drawn = False
        self._ids()
        moved = None
        if perturb and (float(perturb.get("shift") or 0) > 0 or float(perturb.get("turn") or 0) > 0):
            moved = self.perturb_start(float(perturb.get("shift") or 0), float(perturb.get("turn") or 0),
                                       seed, int(perturb.get("salt") or 0))
        base = self.body_world(BASE_BODY)  # the start frame: the base where the episode begins (after a perturbation)
        x, y, yaw = planar(base)
        self.to_start = np.linalg.inv(planar_pose(x, y, yaw, float(base[2, 3])))
        self._check_tool_axes()
        meta = env.get_ep_meta() if hasattr(env, "get_ep_meta") else {}
        self.facts = {
            "task": self.task, "seed": seed, "split": self.split, "task_set": P.task_set(self.task),
            "seed_set": P.seed_set(seed) if self.split == "pretrain50" else None,
            "layout_id": int(getattr(env, "layout_id", layout)), "style_id": int(getattr(env, "style_id", style)),
            "kitchen": [layout, style], "instruction": str(meta.get("lang", "")).strip(),
            # (demo: the recording's own instruction, below - RoboCasa rebuilds some from a fresh draw, e.g.
            # OpenDrawer's side before it restores the recorded drawer)
            "horizon": self.horizon, "step_s": P.STEP_S,
        }
        if demo is not None:
            self.facts["demo"] = {"id": demo["id"], "source": demo["source"], "n_frames": demo["n_frames"]}
            import json

            recorded = str(json.loads(demo["ep_meta"]).get("lang") or "").strip()
            if recorded:
                self.facts["instruction"] = recorded
        if moved is not None:
            self.facts["start_perturb"] = moved
        return self.facts

    # -- start perturbation --------------------------------------------------------------------------
    def _robot_clearance(self) -> float:
        """The smallest distance (m; negative: penetration) between the robot and anything but the floor, looked for
        up to PERTURB_MARGIN (larger: nothing that close)."""
        import mujoco

        m, d = self.model, self.data
        keep = m.geom_margin[self.robot_geoms].copy()
        m.geom_margin[self.robot_geoms] = PERTURB_MARGIN
        try:
            mujoco.mj_forward(m, d)
            robot = np.zeros(m.ngeom, bool)
            robot[self.robot_geoms] = True
            floor = np.array(["floor" in (mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_GEOM, g) or "") for g in range(m.ngeom)])
            n = int(d.ncon)
            if not n:
                return PERTURB_MARGIN
            g1 = np.array([int(d.contact[i].geom1) for i in range(n)])
            g2 = np.array([int(d.contact[i].geom2) for i in range(n)])
            dist = np.array([float(d.contact[i].dist) for i in range(n)])
            other = (robot[g1] != robot[g2]) & ~floor[g1] & ~floor[g2]  # the wheels stand on the floor
            return float(dist[other].min()) if other.any() else PERTURB_MARGIN
        finally:
            m.geom_margin[self.robot_geoms] = keep
            mujoco.mj_forward(m, d)

    def _reset_base_reference(self) -> None:
        """The base controller takes its commands in the frame of the pose it saved at its reset (robosuite's
        mobile-base controllers: init_pos / init_ori), which at a recorded start is that start - the frame of the
        demonstrations' base actions and of System1's base reference.  A moved start saves the new pose, as a reset
        there would."""
        for robot in self.env.robots:
            parts = getattr(getattr(robot, "composite_controller", None), "part_controllers", {}) or {}
            for name, ctrl in parts.items():
                if name == "base" and hasattr(ctrl, "get_base_pose"):
                    if hasattr(ctrl, "update"):
                        ctrl.update(force=True)
                    ctrl.reset_goal()

    def perturb_start(self, shift: float, turn_deg: float, seed: int, salt: int = 0) -> dict:
        """Move the robot from where the episode began: its base forward and sideways each by up to ``shift`` m and
        its heading by up to ``turn_deg`` degrees (uniform; drawn from the task, the seed and ``salt``, so a rerun
        repeats it).  The robot's root body (ROOT_BODY) is placed anew, its joints keep the recorded values: as if
        it had been put there, so the base's commands keep the frame of the start, as at a recorded start (they act
        along the root's axes; turning the heading joint instead would leave them in the old heading).  A draw that
        brings the robot closer to the kitchen than PERTURB_CLEARANCE (or than it was at the recorded start, if
        closer) is drawn again; the range is halved every 10 draws; after PERTURB_TRIES the recorded start stays.
        The base controller's saved pose is reset to the new start (:meth:`_reset_base_reference`)."""
        import math
        import zlib

        import mujoco

        m, d = self.model, self.data
        root = m.body(ROOT_BODY).id
        parent = int(m.body_parentid[root])
        pos0, quat0 = m.body_pos[root].copy(), m.body_quat[root].copy()
        self._root_saved = (m, root, pos0, quat0)  # put back at the next reset, should the model be kept
        to_parent = np.linalg.inv(self.body_world(mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_BODY, parent))) \
            if parent else np.eye(4)
        base0 = self.body_world(BASE_BODY)
        joints = np.linalg.inv(self.body_world(ROOT_BODY)) @ base0  # the base in the root's frame (its joints)
        need = min(PERTURB_CLEARANCE, self._robot_clearance()) - 1e-3
        rng = np.random.default_rng([int(seed), zlib.crc32(self.task.encode()), int(salt), 0x5717])
        scale = 1.0
        for k in range(PERTURB_TRIES):
            if k and k % 10 == 0:
                scale *= 0.5
            fwd, side = (float(v) for v in rng.uniform(-shift, shift, 2) * scale)
            turn = float(rng.uniform(-turn_deg, turn_deg)) * scale
            base = base0 @ planar_pose(fwd, side, math.radians(turn))  # in the recorded base's own frame
            pose = to_parent @ base @ np.linalg.inv(joints)
            quat = np.zeros(4)
            mujoco.mju_mat2Quat(quat, np.ascontiguousarray(pose[:3, :3]).reshape(-1))
            m.body_pos[root], m.body_quat[root] = pose[:3, 3], quat
            clear = self._robot_clearance()
            if clear >= need:
                self.env.sim.forward()
                if hasattr(self.env, "update_state"):
                    self.env.update_state()
                self._reset_base_reference()
                got = np.linalg.inv(base0) @ self.body_world(BASE_BODY)
                return {"forward_m": round(fwd, 4), "side_m": round(side, 4), "turn_deg": round(turn, 2),
                        "draws": k + 1, "clearance_m": round(clear, 4), "shift": shift, "turn": turn_deg,
                        "salt": int(salt), "root_pos": [round(float(v), 6) for v in pose[:3, 3]],
                        "root_quat": [round(float(v), 8) for v in quat],
                        "error_m": round(float(math.hypot(got[0, 3] - fwd, got[1, 3] - side)), 6)}
        m.body_pos[root], m.body_quat[root] = pos0, quat0
        self.env.sim.forward()
        return {"forward_m": 0.0, "side_m": 0.0, "turn_deg": 0.0, "draws": PERTURB_TRIES, "shift": shift,
                "turn": turn_deg, "salt": int(salt), "kept_recorded": True}

    def _ids(self) -> None:
        import mujoco

        m = self.model
        self.site_id = m.site(GRIP_SITE).id
        self.base_id = m.body(BASE_BODY).id
        self.link0_id = m.body(ARM_BASE_BODY).id
        self.shoulder_id = m.body(SHOULDER_BODY).id
        self.finger_qpos = [int(m.jnt_qposadr[m.joint(j).id]) for j in FINGER_JOINTS]
        self.finger_dof = [int(m.jnt_dofadr[m.joint(j).id]) for j in FINGER_JOINTS]
        self.cam_ids = {cam: m.camera(name).id for cam, name in P.CAMERAS.items()}
        robot = []
        for g in range(m.ngeom):
            body = mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_BODY, int(m.geom_bodyid[g])) or ""
            if body.startswith(ROBOT_PREFIXES):
                robot.append(g)
        self.robot_geoms = np.array(sorted(robot), dtype=np.int64)
        self.arm_qpos, self.arm_dof, self.arm_limits = A.arm_joints(m)

    def _check_tool_axes(self) -> None:
        A.check_tool_axes(self.model, self.data, self.site_id, SITE_TO_TOOL)

    @property
    def over(self) -> bool:
        return self.success or self.steps >= self.horizon

    def step(self, action: np.ndarray) -> bool:
        """One control step (20 Hz) with the official 12-dim action; then the official success check.
        Returns False once the episode is over."""
        if self.over:
            return False
        if self.trajectory is not None:
            n = self.trajectory.size
            images = {cam: np.ascontiguousarray(self.picture(cam, size=n)[::-1]) for cam in P.CAMERAS}
            level = float(np.asarray(self.env.robots[0].gripper["right"].current_action).reshape(-1)[-1])
            cams = {}
            for cam in P.CAMERAS:
                c = self.camera(cam)
                cams[cam] = {"pose": c["pose"], "focal": c["focal"] * n / self.size}
            try:
                sim_state = np.asarray(self.env.sim.get_state().flatten(), np.float64)
            except Exception:  # noqa: BLE001 - a record without states still trains System1
                sim_state = None
            self.trajectory.add(self.steps, images, self.raw16(), action, level, self.label, self.label_by, cams,
                                sim_state=sim_state)
        self.env.step(np.asarray(action, dtype=np.float64))
        self.steps += 1
        if bool(self.env._check_success()):
            self.success = True
        return not self.over

    def status(self) -> dict:
        return {"step": self.steps, "horizon": self.horizon, "success": self.success, "over": self.over}

    # -- poses (start frame) ---------------------------------------------------------------------
    def body_world(self, name: str) -> np.ndarray:
        m, d = self.env.sim.model._model, self.env.sim.data._data
        i = m.body(name).id
        pose = np.eye(4)
        pose[:3, :3] = d.xmat[i].reshape(3, 3)
        pose[:3, 3] = d.xpos[i]
        return pose

    def body(self, index: int) -> np.ndarray:
        pose = np.eye(4)
        pose[:3, :3] = self.data.xmat[index].reshape(3, 3)
        pose[:3, 3] = self.data.xpos[index]
        return self.to_start @ pose

    def site_pose(self) -> np.ndarray:
        """The grip site in the start frame (MuJoCo site axes)."""
        pose = np.eye(4)
        pose[:3, :3] = self.data.site_xmat[self.site_id].reshape(3, 3)
        pose[:3, 3] = self.data.site_xpos[self.site_id]
        return self.to_start @ pose

    def tcp(self) -> np.ndarray:
        """The grasp point with the tool axes, start frame."""
        pose = self.site_pose()
        pose[:3, :3] = pose[:3, :3] @ SITE_TO_TOOL
        return pose

    def base(self) -> np.ndarray:
        """(x, y, heading rad) of the base, start frame."""
        return np.array(planar(self.body(self.base_id)))

    def link0(self) -> np.ndarray:
        return self.body(self.link0_id)

    def shoulder(self) -> np.ndarray:
        return self.body(self.shoulder_id)[:3, 3]

    def finger_width(self) -> float:
        q = self.data.qpos[self.finger_qpos]
        return float(q[0] - q[1])

    def finger_speed(self) -> float:
        v = self.data.qvel[self.finger_dof]
        return float(abs(v[0] - v[1]))

    def arm_joints(self) -> np.ndarray:
        return self.data.qpos[self.arm_qpos].copy()

    def torso(self) -> float:
        m = self.model
        return float(self.data.qpos[m.jnt_qposadr[m.joint(TORSO_JOINT).id]])

    def proprio(self) -> dict:
        return {"tcp": self.tcp(), "base": self.base(), "width": self.finger_width(), "joints": self.arm_joints(),
                "torso": self.torso()}

    # -- pictures --------------------------------------------------------------------------------
    def camera(self, cam: str) -> dict:
        i = self.cam_ids[cam]
        pose = np.eye(4)
        pose[:3, :3] = self.data.cam_xmat[i].reshape(3, 3)  # MuJoCo: looks along -z, +y up the picture
        pose[:3, 3] = self.data.cam_xpos[i]
        fovy = np.radians(float(self.model.cam_fovy[i]))
        return {"pose": self.to_start @ pose, "focal": 0.5 * self.size / np.tan(0.5 * fovy),
                "width": self.size, "height": self.size}

    def picture(self, cam: str, size: int | None = None, **kw):
        """robosuite's picture of camera ``cam`` (``depth=True``: with depth; ``segmentation=True``: of the
        geoms), when the GPU drew it in time (gpucheck.check_time).  ``size``: another square size than the
        episode's (System1 takes 256; the renderer draws it in a corner of its larger buffer)."""
        t0 = time.time()
        n = self.size if size is None else int(size)
        out = self.env.sim.render(width=n, height=n, camera_name=P.CAMERAS[cam], **kw)
        check_time(time.time() - t0, cam, first=not self.drawn)
        self.drawn = True
        return out

    def observe(self, cams=None, robot_mask: bool = True) -> dict:
        """RGB, depth (m along the optical axis) and the robot's own pixels of each camera, with the
        camera models and the proprioception at this step."""
        from robosuite.utils.camera_utils import get_real_depth_map

        sim = self.env.sim
        out = {"step": self.steps, "images": {}, "depth": {}, "robot": {}, "cameras": {}}
        for cam in cams or list(P.CAMERAS):
            rgb, depth = self.picture(cam, depth=True)
            out["images"][cam] = np.ascontiguousarray(rgb[::-1])
            depth = check_depth(depth[::-1], cam)
            out["depth"][cam] = np.ascontiguousarray(
                get_real_depth_map(sim, np.clip(depth, 0.0, 1.0)).astype(np.float32))
            if robot_mask:
                seg = self.picture(cam, segmentation=True)[::-1]
                import mujoco

                geom = seg[..., 0] == int(mujoco.mjtObj.mjOBJ_GEOM)
                out["robot"][cam] = np.ascontiguousarray(geom & np.isin(seg[..., 1], self.robot_geoms))
            out["cameras"][cam] = self.camera(cam)
        out["proprio"] = self.proprio()
        return out

    # -- System1 ---------------------------------------------------------------------------------------
    def raw16(self) -> np.ndarray:
        """System1's raw state: robosuite's base position and quaternion, the hand relative to the base
        (position, quaternion) and the two finger joints (sys1_sys2 sim/subtask_env.py STATE_OBS_KEYS)."""
        obs = self.env._get_observations(force_update=True)
        return np.concatenate([np.asarray(obs[k], np.float32).reshape(-1) for k in S1_STATE_KEYS])

    def base_ref(self) -> tuple[list[float], float]:
        """The base's position and yaw (robosuite's world frame) now: System1's episode reference."""
        obs = self.env._get_observations(force_update=True)
        pos = np.asarray(obs["robot0_base_pos"], np.float64).reshape(-1)[:3]
        x, y, z, w = (float(v) for v in np.asarray(obs["robot0_base_quat"], np.float64).reshape(-1)[:4])
        return [float(v) for v in pos], float(np.arctan2(2.0 * (w * z + x * y), 1.0 - 2.0 * (y * y + z * z)))

    def s1_obs(self, size: int = 256) -> dict:
        """The three cameras at ``size`` (upright RGB) and the raw state, for System1."""
        images = {cam: np.ascontiguousarray(self.picture(cam, size=size)[::-1]) for cam in P.CAMERAS}
        return {"images": images, "raw16": self.raw16(), "step": self.steps}

    def close(self) -> None:
        try:
            self.env.close()
        except Exception:  # noqa: BLE001
            pass

