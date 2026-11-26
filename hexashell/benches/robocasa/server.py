"""The RoboCasa simulator server: ``python -m hexashell.benches.robocasa.server <fd>``.

Started by the episode side (:class:`hexashell.benches.session.BenchSession`) with one end of a
socket pair as file descriptor ``fd`` (or kept warm by :mod:`hexashell.benches.daemon`), in the RoboCasa Python environment.  It answers the requests
of :class:`hexashell.benches.armserver.ArmServer` (open, observe, state, reach, goto, arc,
push_arc, home, gripper, wait, close) and ``drive``.  The log rows of a motion end with the base's x, y and
heading.  Poses are 4x4 in the start frame (see :mod:`.sim`); the hand's are of the tool axes.
"""

from __future__ import annotations

import sys
import time

import numpy as np

from ..armserver import ArmServer, Refused, main as serve_main, prepare  # noqa: F401 - for the warm server
from .. import arm as A
from . import control, sim as S


class Server(ArmServer):
    floor_z = control.FLOOR_Z
    reach_where = "with the base where it is"

    def __init__(self):
        super().__init__()
        self.sim: S.CasaSim | None = None
        self.robot: control.Robot | None = None
        self.start_tcp_base: np.ndarray | None = None
        self.s1_base_ref: tuple[list[float], float] | None = None
        self.label: str | None = None
        self.label_by = "agent"

    def open(self, task: str, seed: int, size: int = 512, split: str = "pretrain50", record_dir: str | None = None,
             record_size: int = 256, perturb: dict | None = None) -> dict:
        t0 = time.time()
        self._end_trajectory()
        if self.sim is None or self.sim.task != task or self.sim.size != int(size) or self.sim.split != split:
            if self.sim is not None:
                self.sim.close()
            self.sim = S.CasaSim(task, size=int(size), split=split)
        facts = self.sim.reset(int(seed), perturb=perturb)
        self.robot = control.Robot(self.sim)
        tcp = self.sim.tcp()
        bx, by, byaw = self.sim.base()
        self.start_tcp_base = np.linalg.inv(S.planar_pose(bx, by, byaw)) @ tcp
        self.home_joints = self.sim.arm_joints()
        self.s1_base_ref = self.sim.base_ref()  # System1's reference: the base at the start of the episode
        self.label, self.label_by = None, "agent"
        self.sim.label, self.sim.label_by = None, "agent"
        if record_dir:
            from pathlib import Path

            self.sim.trajectory = S.Trajectory(Path(record_dir) / "trajectory",
                                               size=max(64, min(int(record_size), self.sim.size)))
            self.sim.trajectory.write_scene(self.sim.env)
        return {"facts": facts, "start": self.sim.proprio(), "seconds": round(time.time() - t0, 2),
                "base_controller": self.robot.base.kind, "level": self.robot.level()}

    def home_goal(self) -> np.ndarray:
        """The start pose relative to the base, where the base is now."""
        bx, by, byaw = self.sim.base()
        return S.planar_pose(bx, by, byaw) @ self.start_tcp_base

    def op_drive(self, target, about=None) -> dict:
        target = np.asarray(target, float).reshape(-1)
        if target.size != 3 or not np.all(np.isfinite(target)):
            raise Refused("drive: the target is (x, y, heading in radians)")
        if about is not None:
            about = np.asarray(about, float).reshape(-1)
            if about.size != 2 or not np.all(np.isfinite(about)):
                raise Refused("drive: about is a floor point (x, y)")
        return self._reply(self.robot.drive(target, about))

    def op_label(self, text: str, by: str = "agent") -> dict:
        """The subgoal the next steps serve and who makes them (for the trajectory record)."""
        self.label, self.label_by = str(text), str(by)
        self.sim.label, self.sim.label_by = self.label, self.label_by
        return {}

    def _end_trajectory(self) -> None:
        sim = getattr(self, "sim", None)
        if sim is not None and sim.trajectory is not None:
            sim.trajectory.flush(final={"steps": sim.steps, "success": sim.success, "task": sim.task,
                                        "facts": sim.facts})
            sim.trajectory = None

    def op_close(self) -> dict:
        self._end_trajectory()
        return super().op_close()

    # -- System1: the episode side runs the policy and sends its actions one step at a time ------------------
    def op_s1_obs(self, size: int = 256) -> dict:
        size = int(size)
        if not 64 <= size <= self.sim.size:
            raise Refused(f"s1_obs: size 64..{self.sim.size}")
        obs = self.sim.s1_obs(size)
        return {"obs": obs, "base_ref": self.s1_base_ref, "level": self.robot.level()}

    def op_s1_step(self, action, zero_arm_in_base: bool = True) -> dict:
        """One control step with System1's 12-d action (robosuite's order).  In base mode (action[11] > 0)
        the arm part is zeroed, as in System1's evaluation."""
        a = np.asarray(action, float).reshape(-1)
        if a.size != 12 or not np.all(np.isfinite(a)):
            raise Refused("s1_step: a finite 12-d action")
        if zero_arm_in_base and a[11] > 0.0:
            a = a.copy()
            a[0:6] = 0.0
        alive = self.sim.step(a)
        self.robot._record()
        self.s1_grip_sign = 1.0 if a[6] > 0.0 else -1.0
        return self._reply({"alive": bool(alive), "raw16": self.sim.raw16(), "success": self.sim.success,
                            "level": self.robot.level()})

    def op_s1_end(self) -> dict:
        """After System1's steps: the arm holds where they left it, the gripper keeps its last command - fully
        closed or open by the sign System1 last sent (the level moves 0.2 a step: a run stopped while it was on
        its way must not leave the fingers half closed)."""
        robot = self.robot
        robot.integral[:] = 0.0
        _, robot.hold = robot.site_now()
        robot.came_from = self.sim.arm_joints()
        sign = getattr(self, "s1_grip_sign", None)
        robot.grip_goal = sign if sign is not None else float(
            np.clip(round(robot.level() / A.GRIP_STEP) * A.GRIP_STEP, -1.0, 1.0))
        self.s1_grip_sign = None
        robot.count_anew()
        return self._reply({"level": robot.grip_goal, "width": self.sim.finger_width(), "at_limit": self.at_limit()})


if __name__ == "__main__":
    serve_main(sys.argv[1:], Server())
