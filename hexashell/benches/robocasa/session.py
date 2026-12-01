"""A RoboCasa episode: the simulator server, the robot calls, the task card and the verdict.

The server (:mod:`.server`) runs in the RoboCasa Python environment; :class:`CasaSession` starts it,
opens the episode (task, seed -> a kitchen of the split) and answers the cells' robot calls
through :class:`.host.CasaHost`.  Records: ``server.log`` (the server's output) next to the usual
files; ``states.jsonl`` has one line per control step.
"""

from __future__ import annotations

import math
import re
from pathlib import Path
from typing import Any

import numpy as np

from ..pose import shown_angles
from ..session import ArmSession
from . import protocol as P
from .host import FINGER_STROKE_M, CasaHost

ROOT = Path(__file__).resolve().parents[3]
SKILLS = ROOT / "skills" / "robocasa"
S1_SKILLS = ROOT / "skills" / "robocasa_s1"
S1_MODE_TEXT = {
    "first": ("Follow the \"who\" column below. \"System1\" and \"System1, check closely\": give the step to robot.s1, "
              "one step per turn, and look at what it did; if it stopped partway or failed, one retry ('continue to "
              "<step>' or '<step> again'), then do it yourself if it is still wrong. \"System1 once, then you\": one "
              "System1 try, checked by eye, else do it yourself. \"you\": do it yourself from the start."),
    "explore": ("This is a learning run, to find out what System1 can do here: give EVERY step to robot.s1 first, "
                "also the steps the \"who\" column gives to you - one System1 try each, one step per turn, looked at "
                "closely. If it did the step, go on; if not, do that step yourself (a retry with 'continue to' or "
                "'again' is fine where it came close), then give System1 the next step."),
    "guide": ("The \"who\" column below says who has done each step well. Choose for each step whichever way you expect "
              "to work best; a System1 step is one per turn, looked at before the next."),
}
CAMERA_WORDS = {"left": "high up behind the base on its left, looking ahead and down",
                "right": "high up behind the base on its right, looking ahead and down",
                "wrist": "on the hand, looking where the fingers point"}


def skill(task: str, folder: Path = SKILLS) -> str | None:
    path = folder / f"{task}.md"
    return path.read_text(encoding="utf-8").strip() if path.exists() else None


class CasaSession(ArmSession):
    bench = "robocasa"
    proxy = "hexashell.benches.robocasa.proxy"
    server_module = "hexashell.benches.robocasa.server"
    host_class = CasaHost

    def __init__(self, info: dict[str, Any], *, python: str, env_file: str | None = None,
                 egl_device: str | None = None, size: int = P.IMAGE_SIZE):
        super().__init__(info, python=python, env_file=env_file, egl_device=egl_device, size=size)
        self.task = str(info["task_name"])
        self.seed = int(info["eval_seed"])
        self.split = P.split_of(info.get("split"))
        P.task_set(self.task)
        self.record_trajectory = False
        self.perturb: dict | None = None
        self.planner_fields = True
        #: the S2 pilot: the briefing of the takeover running now (None: no takeover - an ordinary episode)
        self.takeover_brief: str | None = None

    def open_args(self) -> dict[str, Any]:
        args = {"task": self.task, "seed": self.seed, "split": self.split}
        if self.perturb:
            args["perturb"] = self.perturb
        if self.record_trajectory and self.rec is not None:
            args["record_dir"] = str(Path(self.rec.dir).resolve())
            args["record_size"] = int(self.record_size)
        return args

    def open(self, settings, rec, attach) -> None:
        mode = str(settings.s1 or "").strip().lower()
        self.record_size = int(settings.trajectory_size)
        self.planner_fields = bool(settings.planner_fields)
        shift, turn = float(settings.start_shift or 0.0), float(settings.start_turn or 0.0)
        if shift < 0 or turn < 0:
            raise ValueError("start_shift and start_turn are ranges: 0 or more (m, degrees)")
        self.perturb = ({"shift": shift, "turn": turn, "salt": int(settings.start_salt or 0)}
                        if shift > 0 or turn > 0 else None)
        self.record_trajectory = bool(settings.trajectory or settings.subgoal_labels
                                      or mode not in ("", "off", "no", "false", "0", "none"))
        super().open(settings, rec, attach)
        self.host.configure(s1=settings.s1, s1_url=settings.s1_url, labels=settings.subgoal_labels,
                            s1_render=settings.s1_render)

    def cell_started(self, number: int, meta: dict | None = None) -> str | None:
        if self.host is None:
            return None
        self.host.cell = number
        if meta is not None and self.host.labels_required:
            return self.host.begin_turn(number, meta)
        return None

    def cell_ended(self, number: int) -> str | None:
        return self.host.end_turn() if self.host is not None else None

    def tools(self) -> list[dict]:
        """With System1 or the subgoal labels on, every reply is a turn: thought, judge, subgoal, code."""
        from ...runtime.episode import TOOLS, TURN_TOOLS, TURN_TOOLS_V0

        if self.host is None or not self.host.labels_required:
            return TOOLS
        tools = TURN_TOOLS if self.planner_fields or not self.host.s1_mode else TURN_TOOLS_V0
        if self.takeover_brief is not None:  # a takeover ends with robot.handback, not finish
            tools = [t for t in tools if (t.get("function") or {}).get("name") != "finish"]
        return tools

    def prompt_folder(self) -> str:
        """A takeover of the S2 pilot has its own prompt set (prompts/robocasa_takeover/)."""
        return "robocasa_takeover" if self.takeover_brief is not None else super().prompt_folder()

    def prompt_variant(self) -> str | None:
        """With System1 on, the system prompt has its part on robot.s1 (``*.s1.md``); with only the subgoal labels,
        the part on naming the steps (``*.labels.md``)."""
        if self.host is None:
            return None
        if self.host.s1_mode:
            return "s1" if self.planner_fields else "s1v0"  # s1v0: the part of 2026-11-19 (planner_fields=no)
        return "labels" if self.host.labels_required else None

    # -- names -----------------------------------------------------------------------------------
    def record_name(self) -> str | None:
        return f"{self.task}_s{self.seed}"

    def labels(self) -> dict[str, Any]:
        return {"task": self.task, "seed": self.seed, "layout": self.facts.get("layout_id")}

    def card(self, settings) -> tuple[str, dict]:
        f, host = self.facts, self.host
        horizon = int(f.get("horizon") or P.HORIZON[self.task])
        tcp = host.start_tcp
        p, y, r = (round(v) + 0 for v in shown_angles(tcp[:3, :3]))  # + 0: no "-0"
        xyz = ", ".join(f"{v:.3f}" for v in tcp[:3, 3])
        opening = max(0.0, min(1.0, float(host.proprio["width"]) / FINGER_STROKE_M))
        lines = ["# Task card", "",
                 f"Instruction (from the benchmark; it is authoritative): {f.get('instruction')!r}",
                 f"Task: {self.task} (RoboCasa)",
                 f"Step budget: {horizon} steps ({horizon * P.STEP_S:.0f} s of simulated time) for the whole episode "
                 f"(used so far: {self.step or 0}). The episode ends by itself the moment the task is done.",
                 f"Start pose of the hand (robot.home() returns to it): grasp point ({xyz}), pitch {p} yaw {y} "
                 f"roll {r}, gripper opening {opening:.2f}.",
                 "The base starts at (0, 0) heading 0: the start frame has its origin on the floor under the base, "
                 "x forward, y to the left, z up."]
        shown = [c for c in self.cams if c in self.first]
        words = "; ".join(f"{c} ({CAMERA_WORDS[c]})" for c in shown)
        lines.append(f"Pictures 1-{len(shown)} below: {words}, at the start; they stay in the conversation.")
        used = {"task": self.task, "skill": False}
        notes = skill(self.task) if settings.skills else None
        if host.s1_mode:
            # System1's plan of the task first: which steps it does; then the notes on doing a step by hand
            used["s1"] = host.s1_mode
            lines += ["", "## System1 on this task", "", S1_MODE_TEXT[host.s1_mode]]
            text = skill(self.task, S1_SKILLS) if settings.s1_skills else None
            if text:
                # notes for us in the files (<!-- ... -->) are not for the model
                text = re.sub(r"<!--.*?-->\s*", "", text, flags=re.S).strip()
            if text:
                lines += ["", text]
                used["s1_skill"] = True
            hints = skill(self.task, S1_SKILLS / "hints") if settings.s1_skills else None  # hand-written, from earlier episodes' failures
            if hints:
                lines += ["", "Hints for this task (from earlier episodes):", "", hints]
                used["s1_hints"] = True
            if notes:
                lines += ["", "## Notes for this task: what counts as done, and doing a step yourself", "",
                          "Who does each step is in the System1 table above. Use these notes for what the task needs "
                          "to count as done, and for how to do the steps that fall to you; their own order of steps "
                          "is for doing the whole task by hand.", "", notes]
                used["skill"] = True
        elif notes:
            lines += ["", "## Notes for this task", "", notes]
            used["skill"] = True
        if self.takeover_brief is not None:  # the S2 pilot's takeover: where the episode stands, the handed-over step
            lines += ["", self.takeover_brief]
        return "\n".join(lines) + "\n", used

    def result_fields(self, verdict: dict) -> dict[str, Any]:
        f = self.facts
        seed_set = P.seed_set(self.seed) if self.split == "pretrain50" else None
        return {"task": self.task, "seed": self.seed, "split": self.split, "task_set": P.task_set(self.task),
                "seed_set": seed_set, "layout_id": f.get("layout_id"), "style_id": f.get("style_id"),
                "instruction": self.instruction, **({"demo": f["demo"]} if f.get("demo") else {}),
                **({"start_perturb": f["start_perturb"]} if f.get("start_perturb") else {})}

    # -- records ---------------------------------------------------------------------------------
    def row_extra(self, rest: np.ndarray) -> dict[str, Any]:
        out = {"base": [round(float(rest[0]), 5), round(float(rest[1]), 5), round(math.degrees(float(rest[2])), 3)]}
        if self.host is not None and self.host.label is not None:
            out["subgoal"], out["by"] = self.host.label, self.host.label_by
        return out
