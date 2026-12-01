"""System1: our subgoal-conditioned pi0.5 policy (openpi, progress-as-action) as one more way to move.

The agent gives only a short language subgoal (``robot.s1("pull the left cabinet door open")``); this
module supplies everything else System1 was trained with, exactly as the sys1_sys2 evaluation loop does
(``sim/s1_io.py:_obs_dict`` and ``sim/combined_eval.py:run_s1_segment``):

- ``task_goal``: the episode's instruction (System1's prompt lowercases it and drops the final period);
- the anchor: the three cameras and the raw 16-d state at the moment the call starts (a new call, a new
  anchor; ``executed_step`` starts at 0);
- the current three cameras rendered at 256 x 256 (upright), resized with padding to 224;
- the raw 16-d state (robosuite's ``robot0_base_pos/base_quat/base_to_eef_pos/base_to_eef_quat/
  gripper_qpos``) and the base reference taken once at the start of the episode;
- ``est_length``: what System1 saw with this subgoal in training (``s1_est.json``), else by its first
  word, else 50; the call's step budget is min(400, 2 x est_length);
- quality "Success", the gripper flag from the last gripper command, 16 of every 20 predicted actions
  executed before the next query, and the stop rule of ``sim/stop_criterion.py`` (progress at 0.95 with
  the arm quiescent and the fingers settled).

Runs on the episode side (the policy environment has websockets and msgpack; the simulator server only
steps the actions it is given).  The stop rule below is ``sim/stop_criterion.py`` of sys1_sys2, trimmed
to the progress-as-action case and otherwise unchanged.
"""

from __future__ import annotations

import functools
import json
import re
import time
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

#: System1's action chunk (pi05) and how much of it runs before the next query
HORIZON = 20
REPLAN_STEPS = 16
#: picture size rendered for System1, and the size its server takes them at
RENDER_SIZE = 256
RESIZE_SIZE = 224
DEFAULT_EST = 50
EST_MULT = 2.0
MAX_STEPS = 400
#: robosuite-native action layout: [0:3] eef pos, [3:6] eef rot, [6] gripper, [7:11] base, [11] mode
SIM_GRIP_IDX = 6
SIM_CTRL_IDX = 11
EST_TABLE = Path(__file__).with_name("s1_est.json")
CAMS = (("left", "scene_left"), ("right", "scene_right"), ("wrist", "wrist"))


# -- the wire: msgpack with numpy arrays, as openpi_client.msgpack_numpy ------------------------------------
def _pack_array(obj):
    if isinstance(obj, (np.ndarray, np.generic)) and obj.dtype.kind in ("V", "O", "c"):
        raise ValueError(f"Unsupported dtype: {obj.dtype}")
    if isinstance(obj, np.ndarray):
        return {b"__ndarray__": True, b"data": obj.tobytes(), b"dtype": obj.dtype.str, b"shape": obj.shape}
    if isinstance(obj, np.generic):
        return {b"__npgeneric__": True, b"data": obj.item(), b"dtype": obj.dtype.str}
    return obj


def _unpack_array(obj):
    if b"__ndarray__" in obj:
        return np.ndarray(buffer=obj[b"data"], dtype=np.dtype(obj[b"dtype"]), shape=obj[b"shape"])
    if b"__npgeneric__" in obj:
        return np.dtype(obj[b"dtype"]).type(obj[b"data"])
    return obj


class S1Unavailable(Exception):
    """System1's server cannot be reached or answered with an error."""


class _Server:
    """One connection to one System1 server (openpi's WebsocketClientPolicy, connecting once, no waiting loop)."""

    def __init__(self, url: str, timeout_s: float):
        self.url = url if url.startswith("ws") else f"ws://{url}"
        self.timeout_s = timeout_s
        self.ws = None
        self.metadata: dict = {}

    def connect(self) -> None:
        import msgpack
        import websockets.sync.client

        try:
            self.ws = websockets.sync.client.connect(self.url, compression=None, max_size=None,
                                                     open_timeout=10, close_timeout=5)
            self.metadata = msgpack.unpackb(self.ws.recv(timeout=self.timeout_s), object_hook=_unpack_array)
        except Exception as exc:  # noqa: BLE001 - whatever stops the connection, the agent hears it alike
            self.ws = None
            raise S1Unavailable(f"System1 at {self.url} is not reachable ({type(exc).__name__}: {exc})") from None

    def infer(self, obs: dict) -> dict:
        import msgpack

        if self.ws is None:
            self.connect()
        try:
            self.ws.send(msgpack.packb(obs, default=_pack_array))
            reply = self.ws.recv(timeout=self.timeout_s)
        except Exception as exc:  # noqa: BLE001
            self.close()
            raise S1Unavailable(f"System1 at {self.url} stopped answering ({type(exc).__name__}: {exc})") from None
        if isinstance(reply, str):
            raise S1Unavailable(f"System1's server failed: {reply.strip().splitlines()[-1][:300]}")
        return msgpack.unpackb(reply, object_hook=_unpack_array)

    def close(self) -> None:
        if self.ws is not None:
            try:
                self.ws.close()
            except Exception:  # noqa: BLE001
                pass
        self.ws = None


class S1Client:
    """System1 behind one or more servers of the same checkpoint (comma-separated urls).  A query needs nothing
    of the ones before it, so they go to the servers in turn, from a random first one: the load of many
    episodes evens out.  A server that fails is left out for the rest of the episode while another answers."""

    def __init__(self, url: str, timeout_s: float = 60.0):
        import random

        urls = [u.strip() for u in str(url or "").split(",") if u.strip()]
        self.servers = [_Server(u, timeout_s) for u in urls]
        self.url = ",".join(s.url for s in self.servers)
        self.next = random.randrange(len(self.servers)) if self.servers else 0
        self.dead: set[int] = set()

    @property
    def metadata(self) -> dict:
        return next((s.metadata for s in self.servers if s.metadata), {})

    def infer(self, obs: dict) -> dict:
        if not self.servers:
            raise S1Unavailable("no System1 server is configured (setting s1_url)")
        error = None
        for _ in range(len(self.servers)):
            i = self.next % len(self.servers)
            self.next = i + 1
            if i in self.dead and len(self.dead) < len(self.servers):
                continue
            try:
                return self.servers[i].infer(obs)
            except S1Unavailable as exc:
                self.dead.add(i)
                error = exc
        raise error or S1Unavailable(f"System1 at {self.url} is not reachable")

    def close(self) -> None:
        for s in self.servers:
            s.close()


# -- observation and action ------------------------------------------------------------------------------
def resize_with_pad(image: np.ndarray, size: int) -> np.ndarray:
    """openpi_client.image_tools.resize_with_pad for one uint8 image (PIL, bilinear)."""
    from PIL import Image

    h, w = image.shape[:2]
    if (h, w) == (size, size):
        return image
    ratio = max(w / size, h / size)
    rh, rw = int(h / ratio), int(w / ratio)
    resized = Image.fromarray(image).resize((rw, rh), resample=Image.BILINEAR)
    out = Image.new(resized.mode, (size, size), 0)
    out.paste(resized, (max(0, int((size - rw) / 2)), max(0, int((size - rh) / 2))))
    return np.asarray(out)


def lerobot_action_to_sim(a) -> np.ndarray:
    """System1's 12-d action (LeRobot column order) in robosuite's native order."""
    a = np.asarray(a, dtype=np.float64).reshape(-1)
    out = np.empty(12, dtype=np.float64)
    out[0:3] = a[5:8]
    out[3:6] = a[8:11]
    out[6] = a[11]
    out[7:11] = a[0:4]
    out[11] = a[4]
    return out


def to_s1_size(image: np.ndarray) -> np.ndarray:
    """A picture rendered larger than System1's (the harness's 512) brought to RENDER_SIZE by area averaging, the
    closest to a picture rendered at that size; one already that size is returned as is."""
    image = np.asarray(image, np.uint8)
    if image.shape[0] == RENDER_SIZE and image.shape[1] == RENDER_SIZE:
        return image
    from PIL import Image

    return np.asarray(Image.fromarray(image).resize((RENDER_SIZE, RENDER_SIZE), resample=Image.BOX))


def element(obs: dict, anchor: dict, *, base_ref, subgoal: str, task_goal: str, est_length: int,
            executed: int, gripper_flag: str, resize: int = RESIZE_SIZE) -> dict:
    """The request System1's served RobocasaInputs transform expects (s1_io._obs_dict)."""
    out = {}
    for cam, key in CAMS:
        out[f"observation/{key}"] = resize_with_pad(to_s1_size(obs["images"][cam]), resize)
    for cam, key in CAMS:
        out[f"observation/anchor_{key}"] = resize_with_pad(to_s1_size(anchor["images"][cam]), resize)
    out["observation/state"] = np.asarray(obs["raw16"], np.float32)
    out["observation/anchor_state"] = np.asarray(anchor["raw16"], np.float32)
    out["observation/base_pos_ref"] = np.asarray(base_ref[0], np.float32)
    out["observation/base_yaw_ref"] = np.float32(base_ref[1])
    out.update(prompt=subgoal, task_goal=task_goal, quality="Success", est_length=int(est_length),
               executed_step=int(executed), gripper_flag=gripper_flag)
    return out


# -- est_length and style --------------------------------------------------------------------------------
@functools.lru_cache(maxsize=1)
def _table() -> dict:
    try:
        return json.loads(EST_TABLE.read_text())
    except (OSError, ValueError):
        return {"subgoals": {}, "verbs": {}}


def normalize(subgoal: str) -> str:
    return re.sub(r"\s+", " ", str(subgoal)).strip().rstrip(".").strip()


def est_options(subgoal: str) -> tuple[list[tuple[int, float]], str]:
    """The three most probable est_length values System1 was trained with for this subgoal, with their
    probabilities, most probable first: of the subgoal as worded, else without 'continue to'/'again', else of its
    first word, else 50; and where they came from."""
    t = _table()
    opts = t.get("options") or {}
    s = normalize(subgoal).lower()
    base = re.sub(r"\s+again$", "", re.sub(r"^continue to\s+", "", s))
    for key, src in ((s, "trained"), (base, "trained")):
        if key in opts:
            return [(int(v), float(p)) for v, p in opts[key]], src
    verb = s.split(" ", 1)[0] if s else ""
    if verb in (t.get("verb_options") or {}):
        return [(int(v), float(p)) for v, p in t["verb_options"][verb]], "verb"
    return [(DEFAULT_EST, 1.0)], "default"


def pick_length(subgoal: str, wanted) -> tuple[int, list[tuple[int, float]], str]:
    """The est_length for a System1 step: ``wanted`` (the model's choice) when it is one of the step's options,
    else the nearest option (``wanted`` None: the most probable).  Returns (length, options, note)."""
    opts, _ = est_options(subgoal)
    values = [v for v, _ in opts]
    if wanted is None:
        return values[0], opts, ""
    try:
        w = int(round(float(wanted)))
    except (TypeError, ValueError):
        return values[0], opts, f"length {wanted!r} is not a number: the most probable option {values[0]} was used"
    if w in values:
        return w, opts, ""
    near = min(values, key=lambda v: abs(v - w))
    return near, opts, f"length {w} is not one of this step's options; the nearest, {near}, was used"


def options_text(opts) -> str:
    """The step's three length choices, shortest first."""
    return " / ".join(str(v) for v in sorted(v for v, _ in opts))


def est_length(subgoal: str) -> tuple[int, str]:
    """(est_length, where it came from): the most probable of the subgoal's options (est_options)."""
    opts, src = est_options(subgoal)
    return opts[0][0], src


def known_verbs() -> set[str]:
    return set(_table()["verbs"])


def style_notes(subgoal: str) -> list[str]:
    """Where a subgoal strays from the style System1 was trained on (empty: it fits)."""
    s = normalize(subgoal)
    notes = []
    if not s:
        return ["the subgoal is empty"]
    words = s.split()
    if s != s.lower():
        notes.append("System1's subgoals are lowercase")
    verbs = known_verbs()
    if verbs and words[0].lower() not in verbs:
        notes.append(f"'{words[0]}' is not a verb System1 was trained with: start with one such as reach, grasp, "
                     "pull, push, lift, carry, lower, release, retract, turn, press, go, search")
    if len(words) > 16:
        notes.append(f"{len(words)} words: System1's subgoals are one step, about 4-10 words")
    if any(c in s for c in ";\n") or re.search(r"\b(then|and then|after that)\b", s.lower()):
        notes.append("one step per subgoal: give the next step in its own call")
    split = fine_steps(s.lower())
    if len(split) > 1:
        notes.append("one motion per subgoal: " + ", then ".join(f"'{x}'" for x in split))
    return notes


#: steps on a small control of a fixture (knobs, buttons, faucet handles, switches, levers, timers): System1 cannot
#: tell which one the task means, and its judgement that it is done is close to a guess there - one try at most,
#: checked by eye, then the agent does it (no 'continue to' / 'again')
CONTROL = re.compile(r"\b(knob|knobs|button|buttons|switch|lever|dial|timer|faucet|tap|spout)\b")


def is_control_step(subgoal: str) -> bool:
    """A step that acts on a small control (reaching to it, grasping, turning, pressing it); backing away from one,
    or driving to the fixture it is on, is not."""
    s = base_step(subgoal)
    if s.split(" ", 1)[0] in ("retract", "back", "go", "search", "navigate", "reposition", "move"):
        return False
    return bool(CONTROL.search(s))


def base_step(subgoal: str) -> str:
    """The step without its retry wording: 'continue to X' (X stopped partway) and 'X again' (X failed and is
    done once more) are both X."""
    s = normalize(subgoal).lower()
    s = re.sub(r"^continue to\s+", "", s)
    return re.sub(r"\s+again$", "", s)


def continue_step(subgoal: str) -> str:
    """System1's wording for finishing a step that stopped partway (training: incomplete -> 'continue to X')."""
    return f"continue to {base_step(subgoal)}"


def again_step(subgoal: str) -> str:
    """System1's wording for doing a failed step once more (training: recovery -> 'X again'; mostly grasps)."""
    return f"{base_step(subgoal)} again"


def _thing(clause: str) -> str:
    """The thing a clause acts on: its first 'the ...' up to a preposition or the end."""
    m = re.search(r"\bthe ((?:[a-z]+[- ]){0,4}?[a-z]+?)(?= (?:to|into|onto|on|in|under|inside|over|from|out|open|"
                  r"closed|shut|down|up|off|toward|towards|with|by|and)\b|$)", clause)
    return f"the {m.group(1)}" if m else "it"


def fine_steps(subgoal: str, known=None) -> list[str]:
    """A step of several motions as System1's single-motion steps: 'reach and grasp X' -> 'reach to X', 'grasp X';
    'lift and carry X to Y' -> 'lift X', 'carry X to Y'; 'lower X onto Y and release' -> 'lower X onto Y',
    'release X'; '<a> and <b> X' (two motion verbs) -> '<a> X', '<b> X'.  ``known``: the subgoals System1 was
    trained with (default: the est_length table), to choose between 'reach to' and 'reach for'."""
    s = normalize(subgoal).lower()
    known = _table()["subgoals"] if known is None else known
    if s.startswith("continue to ") or s.endswith(" again"):
        # the retry of a compound step: the retry wording goes with its first part (continue) or last (again)
        parts = fine_steps(base_step(s), known)
        if len(parts) == 1:
            return [s]
        if s.startswith("continue to "):
            return [continue_step(parts[0])] + parts[1:]
        return parts[:-1] + [again_step(parts[-1])]
    m = re.match(r"^reach and grasp (.+)$", s)
    if m:
        x = m.group(1)
        reach = next((r for r in (f"reach to {x}", f"reach for {x}") if r in known), f"reach to {x}")
        return [reach, f"grasp {x}"]
    m = re.match(r"^lift and carry (.+?) (to|into|onto|over|under|toward|towards) (.+)$", s)
    if m:
        return [f"lift {m.group(1)}", f"carry {m.group(1)} {m.group(2)} {m.group(3)}"]
    m = re.match(r"^lower and release (.+?) (onto|into|on|in|under|inside|over|to) (.+)$", s)
    if m:
        return [f"lower {m.group(1)} {m.group(2)} {m.group(3)}", f"release {m.group(1)}"]
    m = re.match(r"^(.+?),? and release(?: (the .+|it))?$", s)
    if m and " " in m.group(1):
        first = m.group(1)
        what = m.group(2) if m.group(2) and m.group(2) != "it" else _thing(first)
        if first.startswith(("pull", "push")) and m.group(2) is None:
            what = "the handle"
        return fine_steps(first, known) + [f"release {what}"]
    m = re.match(r"^([a-z]+) and ([a-z]+) (.+)$", s)
    verbs = known_verbs() | {"wait"}
    if m and m.group(1) in verbs and m.group(2) in verbs:
        return [f"{m.group(1)} {m.group(3)}", f"{m.group(2)} {m.group(3)}"]
    parts = [p.strip(" ,") for p in re.split(r",? and (?:then )?", s)]
    if len(parts) > 1 and all(p.split(" ", 1)[0] in verbs and " " in p for p in parts):
        return [x for p in parts for x in fine_steps(p, known)]
    return [s]


# -- the stop rule (sys1_sys2 sim/stop_criterion.py, progress-as-action) -----------------------------------
def motion_norm(a) -> float:
    """Arm + base motion of a robosuite-native action (the gripper and the mode left out)."""
    a = np.asarray(a, dtype=np.float64).reshape(-1)
    return float(np.linalg.norm(np.concatenate([a[0:6], a[7:11]])))


def gripper_width(raw16) -> float | None:
    q = np.asarray(raw16, dtype=np.float64).reshape(-1)
    return float(abs(q[14] - q[15])) if q.size >= 16 else None


@dataclass
class StopConfig:
    progress_thresh: float = 0.95
    eps: float = 0.03
    window: int = 5
    grip_eps: float = 0.001  # m a step: the fingers still (FINGERS_STILL, 0.02 m/s at 20 Hz)
    #: the fingers are settling while the gripper's command level is not fully at the side System1 commands (it moves
    #: 0.2 a step: a full flip takes 10 steps), and until the gap has kept still for ``window`` steps after it got
    #: there - at most ``grip_settle_max`` steps (fingers that never keep still: a slipping hold)
    grip_ramp_steps: int = 10  # without the level (an older server): the steps after a flip of the sign
    grip_settle_max: int = 30


@dataclass
class StopTracker:
    cfg: StopConfig = field(default_factory=StopConfig)
    _norms: deque = field(init=False)
    _chunk: list | None = field(default=None, init=False)
    _off: int = field(default=0, init=False)
    _grip_sign: int | None = field(default=None, init=False)
    _since_flip: int = field(default=10 ** 6, init=False)
    _settling: bool = field(default=False, init=False)
    _at_side: int = field(default=0, init=False)  # steps the command level has been fully at the commanded side
    _widths: deque = field(init=False)

    def __post_init__(self):
        self._norms = deque(maxlen=max(1, self.cfg.window))
        self._widths = deque(maxlen=max(2, self.cfg.window + 1))

    def update(self, action, progress_chunk=None, raw16=None, level=None) -> None:
        """One executed step: its action, the chunk's progress when the step began a chunk, the state after it
        (raw16: the finger joints) and the gripper's command level after it (+1 closed .. -1 open)."""
        a = np.asarray(action, dtype=np.float64).reshape(-1)
        self._norms.append(motion_norm(a))
        sign = 1 if float(a[SIM_GRIP_IDX]) > 0 else -1
        flipped = self._grip_sign is not None and sign != self._grip_sign
        self._since_flip = 0 if flipped else self._since_flip + 1
        self._grip_sign = sign
        if level is not None:
            if abs(float(level) - sign) > 1e-3:  # the command on its way (from a flip, or from where the run began)
                self._settling, self._at_side = True, 0
                self._widths.clear()
            else:
                self._at_side += 1
        elif flipped:
            self._settling = True
            self._widths.clear()
        w = None if raw16 is None else gripper_width(raw16)
        if w is not None:
            self._widths.append(w)
        if self._settling and self._fingers_settled(level):
            self._settling = False
        if progress_chunk is not None:
            self._chunk, self._off = list(progress_chunk), 0
        else:
            self._off += 1

    def progress_now(self) -> float | None:
        if not self._chunk:
            return None
        return float(self._chunk[min(self._off, len(self._chunk) - 1)])

    def progress_done(self) -> bool:
        p = self.progress_now()
        return p is not None and p >= self.cfg.progress_thresh

    def quiescent(self) -> bool:
        return len(self._norms) >= self.cfg.window and all(n < self.cfg.eps for n in self._norms)

    def _fingers_settled(self, level) -> bool:
        if level is not None:
            if self._at_side == 0:
                return False
            if self._at_side >= self.cfg.grip_settle_max:
                return True
        else:
            if self._since_flip < self.cfg.grip_ramp_steps:
                return False
            if self._since_flip >= self.cfg.grip_settle_max:
                return True
        if len(self._widths) < self.cfg.window + 1:
            return False
        w = list(self._widths)
        return all(abs(w[i] - w[i - 1]) < self.cfg.grip_eps for i in range(len(w) - self.cfg.window, len(w)))

    def _gripper_ok(self) -> bool:
        """The fingers are not on their way (no flip of the gripper command, or it finished: see StopConfig)."""
        return not self._settling

    def should_stop(self) -> bool:
        return self.progress_done() and self.quiescent() and self._gripper_ok()

    def should_stop_lookahead(self, chunk_sim) -> bool:
        """Before stepping a fresh chunk: progress at the threshold for the step just executed (the previous
        chunk's), the new chunk's next ``window`` actions quiescent, the fingers settled if they flipped."""
        arr = np.asarray(chunk_sim, dtype=np.float64)
        if not self.progress_done() or arr.ndim != 2 or arr.shape[0] < self.cfg.window:
            return False
        return all(motion_norm(arr[i]) < self.cfg.eps for i in range(self.cfg.window)) and self._gripper_ok()


# -- one call ----------------------------------------------------------------------------------------------
@dataclass
class Segment:
    subgoal: str
    est_length: int
    est_from: str
    budget: int
    steps: int = 0
    queries: int = 0
    stop: str = "budget"  # 'progress' | 'progress_lookahead' | 'budget' | 'over' | 'error'
    progress: float | None = None
    error: str = ""
    prompts: list[str] = field(default_factory=list)
    infer_s: float = 0.0


def run_segment(*, client: S1Client, call, subgoal: str, task_goal: str, steps_cap: int | None = None,
                cfg: StopConfig | None = None, log=None, render: int = RENDER_SIZE, est: int | None = None, budget_override: int | None = None) -> Segment:
    """Run System1 on one subgoal.  ``call(op, **args)`` reaches the simulator server (``s1_obs``, ``s1_step``)
    and returns its reply.  The first ``s1_obs`` gives the anchor, the episode's base reference and the
    gripper's command level (+1 closed .. -1 open), whose sign is the first gripper flag."""
    est, src = (int(est), "chosen") if est is not None else est_length(subgoal)
    budget = int(min(MAX_STEPS, max(1, round(est * EST_MULT))))
    if budget_override is not None:  # the S2 pilot: its step table's budget for this subgoal
        budget = int(min(MAX_STEPS, max(1, int(budget_override))))
    if steps_cap is not None:
        budget = max(1, min(budget, int(steps_cap)))
    seg = Segment(subgoal=subgoal, est_length=est, est_from=src, budget=budget)
    tracker = StopTracker(cfg or StopConfig())
    first = call("s1_obs", size=render)
    anchor = obs = first["obs"]
    base_ref = first["base_ref"]
    last_grip = float(first["level"])
    plan: deque = deque()
    while seg.steps < budget:
        chunk_prog = None
        if not plan:
            if seg.steps > 0:
                obs = call("s1_obs", size=render)["obs"]
            req = element(obs, anchor, base_ref=base_ref, subgoal=subgoal, task_goal=task_goal, est_length=est,
                          executed=seg.steps, gripper_flag="Close" if last_grip > 0 else "Open")
            t0 = time.perf_counter()
            result = client.infer(req)
            seg.infer_s += time.perf_counter() - t0
            seg.queries += 1
            chunk = np.stack([lerobot_action_to_sim(a) for a in np.asarray(result["actions"])], axis=0)
            chunk_prog = np.asarray(result.get("progress", []), dtype=np.float64).reshape(-1)
            text = result.get("prompt_text") if isinstance(result, dict) else None
            if text and (not seg.prompts or seg.prompts[-1] != text):
                seg.prompts.append(str(text))
            if log is not None:
                log({"kind": "s1_query", "subgoal": subgoal, "executed": seg.steps,
                     "progress": [round(float(p), 3) for p in chunk_prog],
                     "chunk": np.round(chunk, 4).tolist()})
            if tracker.should_stop_lookahead(chunk):
                seg.stop, seg.progress = "progress_lookahead", tracker.progress_now()
                break
            plan.extend(chunk[:REPLAN_STEPS])
        a = plan.popleft()
        last_grip = float(a[SIM_GRIP_IDX])
        reply = call("s1_step", action=np.asarray(a, np.float64))
        seg.steps += 1
        res = reply["result"]
        if not res.get("alive", True):
            seg.stop = "over"
            break
        tracker.update(a, chunk_prog if chunk_prog is not None and chunk_prog.size else None, raw16=res.get("raw16"),
                       level=res.get("level"))
        seg.progress = tracker.progress_now()
        if tracker.should_stop():
            seg.stop = "progress"
            break
    return seg
