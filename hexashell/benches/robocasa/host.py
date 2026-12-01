"""The host side of ``robot.*`` in RoboCasa: the arm, gripper and cameras of
:class:`~hexashell.benches.armhost.ArmHost`, and the base (``drive``).

Poses cross to the server as 4x4 tool poses in the start frame (see :mod:`.sim`).  ``home``
returns to the start pose relative to the base, where the base is now.
"""

from __future__ import annotations

import math

import numpy as np

from ...errors import Refused
from ...geometry import wrap_deg
from ...kernel.host import CallFailed
from ...robot import results as RR
from ...vision.rim import rim_of
from .. import results as R
from ..arm import planar_pose
from ..armhost import ARM_CALLS, GIVE_WAY_CM, HOLD_MIN_M, ArmHost, brief, camera_checker, describe, gave_way_how, no_roll, number, point_of  # noqa: F401  (describe: for the session)
from ..pose import shown_angles
from . import protocol as P
from . import s1 as S1

PUBLIC = ARM_CALLS + ("drive", "push_arc", "rim_pick", "s1", "subgoal", "handback")
#: robot.handback(outcome=...): how the handed-over step ended (the S2 pilot's takeovers)
HANDBACK_OUTCOMES = ("done", "partial", "failed")
#: the calls that move the robot: each takes subgoal= (the step it serves, in System1's words), kept until changed
MOTION_CALLS = ("goto", "arc", "push_arc", "gripper", "home", "wait", "drive", "rim_pick")
S1_MODES = ("", "first", "guide", "explore")
#: the model's judgement of the step its previous turn executed, as System2's <judge> (task_finish ends the episode
#: in the episode loop)
JUDGES = ("task_begin", "subgoal_complete", "subgoal_incomplete", "subgoal_failed")
CAMS = tuple(P.CAMERAS)
ALIASES = {"agentview_left": "left", "robot0_agentview_left": "left", "agentview_right": "right",
           "robot0_agentview_right": "right", "eye_in_hand": "wrist", "robot0_eye_in_hand": "wrist", "hand": "wrist"}
check_cam = camera_checker(CAMS, ALIASES)
#: the gap between the finger pads when fully open (m)
FINGER_STROKE_M = 0.08
#: farthest the base drives in one call (m)
DRIVE_MAX_M = 4.0
#: rim_pick: the hand comes down ABOVE_M from over the pinch point at DOWN_SPEED (m/s); a close under EMPTY_M
#: (m) holds nothing (replays on three bowls: pinches that held closed on 1.5-2.6 cm, empty ones on 0.2-0.4 cm),
#: and then it tries once more RETRY_OUT_M nearer the rim's edge (pinches 2.3-3.9 cm in from it closed empty);
#: the dish within FACE_DEG of the base's heading; the hint puts its middle STAND_M ahead of the base
RIM_ABOVE_M = 0.10
RIM_DOWN_SPEED = 0.05
RIM_EMPTY_M = 0.008
RIM_RETRY_OUT_M = 0.007
RIM_FACE_DEG = 50.0
RIM_STAND_M = 0.6
#: a dish held by its rim settles on in the fingers: in scripted carries the gap narrowed up to 8 mm after the lift
#: (in 6 of 22 that hit nothing 4 mm or more) and none fell; stop_on_slip for such a grasp
RIM_SLIP_M = 0.012
#: depth points this far across (m) from the dish's point go to rim_of
RIM_CLOUD_M = 0.45


class CasaHost(ArmHost):
    public = PUBLIC
    cams = CAMS
    aliases = ALIASES
    finger_stroke_m = FINGER_STROKE_M
    step_s = P.STEP_S
    unreachable_note = ("from here the arm cannot get there: drive the base closer (robot.drive), or ask for another "
                        "pitch or height")
    stalled_advice = "drive the base closer or ask for another pitch"
    stretched_advice = "drive the base closer"
    jammed_advice = ("if it touched something on the way (a shelf above, a tap, a door), come from another side "
                     "or at another angle; if nothing was in the way, it reached too far: drive the base closer "
                     "first, so that the arm reaches with the elbow well bent")
    #: a drop on the way stops the cell: carrying on with an empty hand wastes the steps that bind here
    stop_on_drop = True
    #: casa_dev4: of 44 things that fell while the base drove or the arm went home, 21 had slipped 4 mm or
    #: more since the first move of the grasp (4 more fell later in arm motions); of the ~690 grasps that did
    #: not fall, 17 would have stopped too.  Measured from the close, 31 and 56: things settle in the fingers
    #: on the first move (a straw turns, a bowl hangs from its rim) and mostly hold after that
    stop_on_slip = 0.004
    #: casa_val1-4 and a smoke batch, 1219 closes matched to the thing measured under them: of 209 on things under
    #: 6 cm high with the grasp point less than 5 mm under their top (or over it), 51% slipped out within 15 steps
    #: (before the hand had risen); of 462 closed 1-3 cm under it, 8%.  Things under 4 cm held through the carry
    #: after 91% of 153 closes within 3 mm of the height they stand on, 56% of 128 closes 1-1.5 cm over it
    top_grasp_note = True
    #: casa_dev4, casa_val1-6 and doorsmoke1, moves down pointing down with the fingers open that stopped short of
    #: a target under the hand: of 145 closes right after one with the grasp point at the top of a thing measured
    #: under it (0.5 cm under to 3 cm over its top, 1.2 cm or more over what it stands on), 17% held; of 66 after
    #: one 1 cm or more under the top, 35%; after moves that reached 1 cm or more under the top, 79% of 575.
    #: Replayed, 37 of those stops whose close slipped out at once held 1 or 2 times with the hand pressed 0.5 or
    #: 1 cm lower, or 0.5 cm higher, before closing: where the fingers are, not how hard they press.  Of 61 later
    #: grasps that held after such a close slipped out, the median was 2.5 cm across and 1.9 cm lower
    top_stop_note = True
    #: replays of casa_val1-5 holds, the fingers eased at once as gripper('light') does: of carries that fell while
    #: squeezed, small soft food (vegetables, meat, strawberries, sausages, buns, kebab, ice) held through 43 of 66,
    #: and of 77 that held squeezed 4 fell; mugs, plates, blender jars, knives, lemon wedges and baguettes held
    #: through 7 of 74 and lost 30 of 105 (they turn and slide out on the lift); door handles: 59 of 125 pulls lost
    light_hold = 0.05
    #: casa_val1, casa_val9 and casa_val12, arcs holding something, nearly all at the arm's speed: of 701 with the
    #: hand 0.25 m or more from the line (doors' handles, mostly 0.33-0.6 m), 23% slipped out; of 234 nearer (taps,
    #: knobs), 6%.  Replayed, 11 door arcs that had slipped held 7 times at 0.06-0.12 m/s and 4 times at 0.15; 4 that
    #: had held still held at 0.06.  The door's panel rubs its cabinet as it opens; at speed the squeeze does not keep
    #: the bar in.  In the same hours (casa_arcA at the arm's speed, casa_arcB at 0.1; OpenCabinet, ArrangeBreadBasket,
    #: WaffleReheat x seeds 10-19), the first arcs of a swing slipped 27 of 61 times against 15 of 54, and arcs after
    #: the door had turned 30 degrees or more with the hand on it 4 of 59 against 6 of 77, at twice the steps.
    #: Replayed, the arm's speed from 22 degrees on lost 3 of 11 doors that a slow arc kept; in casa_val1/9/12, at the
    #: arm's speed, arcs from 15-29 degrees slipped 7 of 45 times, from 29-35 degrees 4 of 109
    held_arc = (0.25, 0.1, 30.0)

    def __init__(self, session, opened: dict, **kwargs):
        super().__init__(session, opened, **kwargs)
        self.start_base = np.asarray(opened["start"]["base"], float)
        self.start_tcp_base = np.linalg.inv(planar_pose(*self.start_base)) @ self.start_tcp
        #: System1 (configure): '' off, 'first' or 'guide' (how the prompt asks for it), its server
        self.s1_mode = ""
        self.s1_url = ""
        self.s1_client: S1.S1Client | None = None
        #: the subgoal the robot's motions serve now, and who moves it ('agent' or 's1'); with labels_required a
        #: motion is refused until one is set
        self.label: str | None = None
        self.label_by = "agent"
        self.labels_required = False
        #: the cell running now (the episode sets it; None: not counted) and the cell System1 last moved in: after a
        #: System1 step the cell moves nothing more - the model looks at what it did and decides in its next reply
        self.cell: int | None = None
        self.s1_cell: int | None = None
        #: the turn running now (turn format: thought, judge, subgoal): its subgoal, whether it starts a new step,
        #: the step it began at, who moved in it, and notes for its header
        self.turn: dict | None = None
        self.turn_step0: int | None = None
        #: the S2 pilot: every subgoal label set, (step, text, by), in order; the takeover's handback (None: running)
        self.label_log: list[tuple[int, str, str]] = []
        self.handed_back: dict | None = None
        self.takeover = False

    def configure(self, *, s1: str = "", s1_url: str = "", labels: bool = False, s1_render: int = 256) -> None:
        mode = str(s1 or "").strip().lower()
        if mode in ("off", "no", "false", "0", "none"):
            mode = ""
        if mode in ("on", "yes", "true", "1"):
            mode = "first"
        if mode not in S1_MODES:
            raise ValueError(f"setting s1: one of off, first, guide, explore (not {s1!r})")
        # several System1 servers (comma-separated, the same checkpoint): the queries go to them in turn
        urls = [u.strip() for u in str(s1_url or "").split(",") if u.strip()]
        self.s1_mode, self.s1_url = mode, ",".join(urls)
        #: the size System1's pictures are rendered at: 256, its own; 512 renders them as the harness does and
        #: brings them to 256 by area averaging (the harness's own pictures stay at 512 either way)
        self.s1_render = int(s1_render) if int(s1_render) in (256, 512) else 256
        self.labels_required = bool(mode) or bool(labels)
        if mode and not self.s1_url:
            raise ValueError("setting s1 is on but s1_url is empty")

    # -- turns: {thought, judge, subgoal, code} ------------------------------------------------------
    def begin_turn(self, number: int, meta: dict) -> str | None:
        """Check a turn before its code runs; a text refuses it (nothing runs).  Records the judgement of the step
        the previous turn executed (a 'judge' event) and makes the turn's subgoal the one its motions serve."""
        step = self.session.step or 0
        prev_moved = self.turn_step0 is not None and step != self.turn_step0
        first = self.label is None and self.turn is None
        subgoal = S1.normalize(meta.get("subgoal") or "")
        judge = meta.get("judge")
        judge = None if judge in (None, "", "null", "none") else str(judge).strip().lower()
        thought = str(meta.get("thought") or "").strip()
        if not subgoal:
            return ("Not run: the turn needs a subgoal - the one step it serves, in System1's words (one fine-grained "
                    "motion), e.g. 'grasp the kettle'.")
        if judge is None and prev_moved:
            prev = f"'{self.label}' ({'System1' if self.label_by == 's1' else 'your own calls'})"
            return (f"Not run: your previous turn executed {prev}; judge it first - judge 'subgoal_complete', "
                    "'subgoal_incomplete' (partway: this turn is 'continue to <that step>') or 'subgoal_failed' "
                    "('<that step> again' or another recovery). Nothing moved.")
        if judge is None and first:
            judge = "task_begin"
        if judge == "task_begin" and not first:
            return ("Not run: judge 'task_begin' is for the first turn only; judge the step your previous turn "
                    "executed (subgoal_complete, subgoal_incomplete or subgoal_failed), or null if it moved nothing.")
        if judge is not None and judge not in JUDGES:
            return (f"Not run: judge {judge!r} is not one of task_begin, subgoal_complete, subgoal_incomplete, "
                    "subgoal_failed, task_finish, null.")
        notes = []
        prev = self.label
        if judge is not None and prev is not None:
            same = S1.base_step(subgoal) == S1.base_step(prev)
            if judge == "subgoal_incomplete" and not same:
                notes.append(f"judged subgoal_incomplete, but this turn is another step: an incomplete step goes on "
                             f"as '{S1.continue_step(prev)}'")
            if judge == "subgoal_failed" and same and subgoal.startswith("continue to "):
                notes.append(f"judged subgoal_failed, but this turn continues it: a failed step is done again "
                             f"('{S1.again_step(prev)}') or recovered another way")
            if judge == "subgoal_complete" and same:
                notes.append("judged subgoal_complete, but this turn is the same step again")
        if judge is not None or subgoal != prev:
            notes += [f"subgoal style: {n}" for n in S1.style_notes(subgoal)]
        planner = {k: str(meta.get(k) or "").strip()[:2000] for k in ("milestone", "milestones", "planner_reasoning")}
        if judge is not None:
            self.log({"kind": "judge", "turn": number, "judge": judge, "thought": thought[:1000], "of": prev,
                      "of_by": self.label_by if prev is not None else None, "next": subgoal, "step": step, **planner})
        elif any(planner.values()):  # a turn after one that moved nothing: its planner text still counts
            self.log({"kind": "planner", "turn": number, "next": subgoal, "step": step, **planner})
        self.turn = {"number": number, "subgoal": subgoal, "judge": judge, "new": judge is not None or subgoal != prev,
                     "movers": [], "notes": notes}
        self.turn_step0 = step
        return None

    def end_turn(self) -> str | None:
        """The header of the turn's output: its subgoal, who executed it, the judgement recorded, notes."""
        t = self.turn
        if t is None:
            return None
        movers = {"agent": "harness", "s1": "System1"}
        who = ", then ".join(movers[m] for m in t["movers"]) if t["movers"] else None
        moved = (self.session.step or 0) != (self.turn_step0 or 0)
        head = (f"Turn {t['number']} · subgoal '{t['subgoal']}' · "
                + (f"executed by {who}" if who and moved else "nothing moved (looked only)")
                + (f" · judge recorded: {t['judge']}" if t["judge"] else ""))
        return "\n".join([head] + [f"  note: {n}" for n in t["notes"]])

    def _turn_mover(self, by: str) -> None:
        """Before a motion of the turn: its subgoal, labelled with who moves (a new step's first motion starts a
        segment of its own)."""
        t = self.turn
        self._set_label(t["subgoal"], by, force=t["new"])
        t["new"] = False
        if not t["movers"] or t["movers"][-1] != by:
            t["movers"].append(by)

    # -- subgoal labels ----------------------------------------------------------------------------
    def dispatch(self, name: str, args: tuple, kwargs: dict):
        if self.takeover and self.handed_back is not None:
            raise CallFailed("RobotError", f"robot.{name} did not run: you handed control back to System2 - your "
                             "takeover is over; stop here")
        if (name in MOTION_CALLS or name == "s1") and self.cell is not None and self.s1_cell == self.cell \
                and not self.session.over:
            raise CallFailed("RobotError", f"robot.{name} did not run: System1 already did a step in this cell. Look "
                             "at what it did (robot.look, robot.state) and decide in your next reply: the next "
                             "step, 'continue to <step>' if it stopped partway, '<step> again' if it failed, or "
                             "do it yourself")
        if name in MOTION_CALLS and self.turn is not None:
            kwargs = dict(kwargs)
            text = kwargs.pop("subgoal", None)
            if text is not None and S1.normalize(text) != self.turn["subgoal"]:
                raise CallFailed("RobotError", f"robot.{name} did not run: one subgoal per turn - this turn serves "
                                 f"'{self.turn['subgoal']}'; give the next step its own turn")
            if not self.session.over:
                self._turn_mover("agent")
            return super().dispatch(name, args, kwargs)
        if name in MOTION_CALLS:
            kwargs = dict(kwargs)
            text = kwargs.pop("subgoal", None)
            notes = []
            if text is not None:
                text = S1.normalize(text)
                if not text:
                    raise CallFailed("ValueError", f"robot.{name}(subgoal=...): a short instruction in System1's "
                                     "words, e.g. 'grasp the cabinet door handle'")
                if text != self.label:
                    notes = S1.style_notes(text)
                self._set_label(text, "agent")
            elif self.labels_required and self.label is None and not self.session.over:
                raise CallFailed("RobotError", f"robot.{name}: say which step this motion serves first - "
                                 f"robot.{name}(..., subgoal='reach to the cabinet door handle') or "
                                 "robot.subgoal('...'); it stays in force for the motions after it until you change it")
            else:
                self.label_by = "agent"
            out = super().dispatch(name, args, kwargs)
            if notes and hasattr(out, "notes"):
                out.notes = list(out.notes) + [f"subgoal style: {n}" for n in notes]
            return out
        return super().dispatch(name, args, kwargs)

    def _set_label(self, text: str, by: str, force: bool = False) -> None:
        changed = force or text != self.label or by != self.label_by
        self.label, self.label_by = text, by
        if changed:
            self.label_log.append((int(self.session.step or 0), text, by))
        if changed and not self.session.over:
            self.log({"kind": "subgoal", "text": text, "by": by, "step": self.session.step})
            self._call("label", text=text, by=by)

    def _subgoal(self, text=None):
        if text is None:
            return R.Subgoal(self.label, self.session.step)
        if self.turn is not None:
            raise Refused(f"the turn's subgoal is set in the reply ('{self.turn['subgoal']}'); a new step is a new turn")
        t = S1.normalize(text)
        if not t:
            raise Refused("subgoal(text): a short instruction in System1's words, e.g. 'grasp the cabinet door handle'")
        notes = S1.style_notes(t) if t != self.label else []
        self._set_label(t, "agent")
        return R.Subgoal(t, self.session.step, notes)

    # -- the S2 pilot's takeovers --------------------------------------------------------------------
    def begin_takeover(self) -> None:
        """A takeover starts: the expert's turns begin afresh (its first turn is its task_begin), System2's last step
        stays recorded; no handback yet."""
        self.turn = None
        self.turn_step0 = None
        self.cell = None
        self.s1_cell = None
        self.label = None
        self.handed_back = None
        self.takeover = True

    def _handback(self, done=None, outcome=None, next_subgoal=None, milestone=None):
        if not self.takeover:
            raise Refused("robot.handback() is only for a takeover from System2; this episode is yours to the end")
        text = S1.normalize(done or "") if isinstance(done, str) else ""
        if not text:
            raise Refused("handback(done=...): what you did for the handed-over step, in a few words, e.g. 'pushed "
                          "the toaster lever down'")
        out = str(outcome or "").strip().lower()
        if out not in HANDBACK_OUTCOMES:
            raise Refused(f"handback(outcome=...): one of {', '.join(HANDBACK_OUTCOMES)} - how the handed-over step "
                          "ended")
        nxt = S1.normalize(next_subgoal) if isinstance(next_subgoal, str) and next_subgoal.strip() else None
        ms = str(milestone).strip() if isinstance(milestone, str) and milestone.strip() else None
        self.handed_back = {"done": text, "outcome": out, "next_subgoal": nxt, "milestone": ms,
                            "step": int(self.session.step or 0)}
        self.log({"kind": "handback", **self.handed_back})
        return R.Handback(done=text, outcome=out, next_subgoal=nxt, milestone=ms)

    # -- System1 -----------------------------------------------------------------------------------
    def _s1(self, subgoal=None, *, steps=None, est_len=None, budget=None):
        if not self.s1_mode:
            raise Refused("System1 is not part of this run: do this step with goto, arc, gripper and the other calls")
        if self.turn is not None:  # it executes the turn's subgoal
            if subgoal is not None and S1.normalize(subgoal) != self.turn["subgoal"]:
                raise Refused(f"robot.s1() executes this turn's subgoal ('{self.turn['subgoal']}'): call it without "
                              "text, and give another step its own turn")
            subgoal = self.turn["subgoal"]
        text = S1.normalize(subgoal) if isinstance(subgoal, str) else ""
        if not text:
            raise Refused("s1(subgoal): one short step in System1's words, e.g. 'pull the left cabinet door open'")
        cap = None
        if steps is not None:
            try:
                cap = int(steps)
            except (TypeError, ValueError):
                raise Refused(f"s1(steps=...): a whole number 1..{S1.MAX_STEPS}") from None
            if not 0 < cap <= S1.MAX_STEPS:
                raise Refused(f"s1(steps=...): a whole number 1..{S1.MAX_STEPS}")
        verb = S1.base_step(text).split(" ", 1)[0]
        if verb in ("lift", "carry", "bring") and self.holding is False:
            # in learn4 System1 'carried' and 'lowered' an empty hand after a grasp that had not held, 15 times
            raise Refused(f"robot.s1('{text}') did not run: the fingers hold nothing (robot.state().holding is False), "
                          "so there is nothing to lift or carry. Look where the thing is (it may have slipped out or "
                          "never been grasped), then reach to it and grasp it again")
        notes = [] if self.turn is not None else S1.style_notes(text)  # a turn's header has them
        self.s1_cell = self.cell
        if self.turn is not None:
            self._turn_mover("s1")
        else:
            self._set_label(text, "s1", force=True)
        if self.s1_client is None:
            self.s1_client = S1.S1Client(self.s1_url)
        seg, error, step0 = None, None, self.session.step or 0
        tcp0, width0, holding0 = self._tcp().copy(), self._width(), self.holding
        try:
            if budget is not None and est_len is not None:  # the S2 pilot: its own estimate and budget, as given
                est, opts, est_note = int(est_len), [], None
            else:
                est, opts, est_note = S1.pick_length(text, est_len)
            if est_note:
                notes.append(est_note)
            seg = S1.run_segment(client=self.s1_client, call=self._call, subgoal=text,
                                 task_goal=str(self.facts.get("instruction") or ""), steps_cap=cap, log=self.log,
                                 render=self.s1_render, est=est, budget_override=budget)
            seg.options = opts
        except S1.S1Unavailable as exc:
            error = str(exc)
        finally:
            # the label stays System1's until the model moves (its own motions set 'agent' as they start)
            end = self._call("s1_end")["result"]
            self._after_s1(float(end["level"]))
            at_limit = end.get("at_limit") or []
        ran = (self.session.step or 0) - step0
        if error is not None:
            if ran == 0:
                self.s1_cell = None  # nothing moved: the cell may go on with the other calls
            self.log({"kind": "s1", "subgoal": text, "error": error, "steps": ran})
            raise CallFailed("RobotError", f"{error}; {ran} steps ran. Do this step with the other robot calls")
        stop = "progress" if seg.stop.startswith("progress") else seg.stop
        base = S1.base_step(text)
        if S1.is_control_step(base):
            notes.append("a knob, button, faucet or switch: System1 cannot tell which one the task means, and its 'done' "
                         "here is close to a guess. Check by eye that it went to the right one and that it took (the "
                         "pointer turned, the light or display changed, water runs); if not, do this step yourself - "
                         "no 'continue to' or 'again' with System1 for it")
        elif stop == "budget":
            notes.append(f"System1 used its whole budget ({seg.budget} steps) without judging the step done. Look: if "
                         f"it got partway, robot.s1('{S1.continue_step(base)}') goes on from here; if you finish it "
                         f"yourself, name those motions subgoal='{S1.continue_step(base)}'")
        if base.startswith("grasp") and not S1.is_control_step(base) and not self.holding and self.grip_goal <= 0.05 \
                and seg.stop != "over":
            notes.append(f"the fingers closed on nothing: the grasp missed. Open them, and robot.s1('{S1.again_step(base)}') "
                         "tries it once more (reach again first if the hand is far off); if you grasp it yourself, "
                         f"name those motions subgoal='{S1.again_step(base)}'")
        tcp = self._tcp()
        width = self._width()
        notes += self._s1_changes(base, tcp0, width0, holding0, tcp, width, at_limit)
        res = R.S1Run(subgoal=text, stop=stop, steps=seg.steps,
                      progress=None if seg.progress is None else round(float(seg.progress), 3),
                      est_length=seg.est_length, budget=seg.budget, at=tuple(round(float(v), 3) for v in tcp[:3, 3]),
                      gripper=round(min(1.0, max(0.0, width / self.finger_stroke_m)), 2), holding=self.holding,
                      steps_left=self._left(), notes=notes)
        self.log({"kind": "s1", "subgoal": text, "stop": seg.stop, "steps": seg.steps, "queries": seg.queries,
                  "progress": res.progress, "est_length": seg.est_length, "est_from": seg.est_from,
                  "est_options": [list(o) for o in getattr(seg, "options", [])],
                  "budget": seg.budget, "infer_s": round(seg.infer_s, 2), "prompts": seg.prompts[:3],
                  "holding": self.holding})
        return res

    def _s1_changes(self, base, tcp0, width0, holding0, tcp, width, at_limit) -> list[str]:
        """What System1's step changed, read from the arm itself, and where that contradicts the step's words."""
        stroke = self.finger_stroke_m
        moved = 100.0 * float(np.linalg.norm(tcp[:3, 3] - tcp0[:3, 3]))
        g0, g1 = min(1.0, width0 / stroke), min(1.0, width / stroke)
        what = f"the hand moved {moved:.0f} cm; the gripper went from {g0:.2f} to {g1:.2f} open"
        if holding0 and not self.holding:
            what += "; it let go of what it held"
        elif self.holding and not holding0:
            what += "; it now holds something"
        out = [what]
        verb = base.split(" ", 1)[0]
        if verb in ("lift", "carry", "lower") and not self.holding:
            out.append(f"'{base}' should end with the thing still in the fingers, but they hold nothing: look where it "
                       "went (it may have dropped)")
        if verb == "release" and self.holding:
            out.append(f"'{base}' should end with the fingers open, but they still hold something")
        if verb in ("reach", "go", "search") and moved < 1.0:
            out.append("the hand hardly moved: System1 may not have found the thing - look")
        if at_limit:
            out.append("System1 left the arm with a joint at the end of its travel: if your own next move is refused, "
                       "robot.home() first (or give System1 the next step)")
        return out

    def _after_s1(self, level: float) -> None:
        """The host's view of the arm after System1 moved it: the angles it holds, the gripper's command, and
        whether the fingers hold something (closed and stopped apart)."""
        tcp = self._tcp()
        width = self._width()
        self.asked = no_roll(shown_angles(tcp[:3, :3]))
        self.grip_goal = round((1.0 - level) / 2.0, 2)
        holding = level > 0.0 and width > HOLD_MIN_M
        self.holding = holding
        self.hold_gap = None
        self.held_width = self.grasp_width = width if holding else None
        self.carry_width = self.slip_limit = None
        self.slip_stopped = False
        self.swung = []  # doors System1 turned are not counted
        if self.scene is not None:
            if holding:
                self.scene.grasped(tcp)
            else:
                self.scene.released(tcp)

    def _base(self) -> tuple[float, float, float]:
        x, y, yaw = (float(v) for v in self.proprio["base"])
        return x, y, yaw

    def home_pose(self) -> np.ndarray:
        return planar_pose(*self._base()) @ self.start_tcp_base

    def status_extra(self) -> dict:
        x, y, yaw = self._base()
        return {"base": (round(x, 4), round(y, 4)), "heading": round(wrap_deg(math.degrees(yaw)), 1)}

    # -- the base ----------------------------------------------------------------------------------
    def _drive(self, forward=0.0, left=0.0, turn=0.0, *, to=None, heading=None, about=None, dry_run=False):
        bx, by, byaw = self._base()
        relative = [number(v, name) or 0.0 for v, name in ((forward, "forward"), (left, "left"), (turn, "turn"))]
        if about is not None:
            if to is not None or heading is not None or relative[0] or relative[1]:
                raise Refused("drive(about=...): give only turn= with it (degrees, + to the left)")
            if not 0.0 < abs(relative[2]) < 180.0:
                raise Refused("drive(about=...): turn= between -180 and 180 degrees, not 0")
            ax, ay = xy_of(about, "about")
            t = math.radians(relative[2])
            c, s = math.cos(t), math.sin(t)
            tx, ty = ax + c * (bx - ax) - s * (by - ay), ay + s * (bx - ax) + c * (by - ay)
            th = byaw + t
        elif to is not None or heading is not None:
            if any(relative):
                raise Refused("drive: give forward/left/turn (from where the base is) or to=/heading= (start "
                              "frame), not both")
            tx, ty = (bx, by) if to is None else xy_of(to, "to")
            th = byaw if heading is None else math.radians(number(heading, "heading"))
        else:
            f, lft, t = relative
            tx = bx + f * math.cos(byaw) - lft * math.sin(byaw)
            ty = by + f * math.sin(byaw) + lft * math.cos(byaw)
            th = byaw + math.radians(t)
        if math.hypot(tx - bx, ty - by) > DRIVE_MAX_M:
            raise Refused(f"drive: at most {DRIVE_MAX_M:.0f} m in one call")
        way, shuts = ("", False) if about is None else self._hand_way((ax, ay), relative[2])
        if dry_run:
            hand = planar_pose(tx, ty, th) @ np.linalg.inv(planar_pose(bx, by, byaw)) @ self._tcp()
            self.log({"kind": "drive", "target": [tx, ty, th], **({} if about is None else {"about": [ax, ay]}),
                      "dry_run": True})
            return R.Drive(reached=True, blocked=False, at=(round(bx, 4), round(by, 4)),
                           heading=round(wrap_deg(math.degrees(byaw)), 1), target=(round(tx, 4), round(ty, 4)),
                           target_heading=round(wrap_deg(math.degrees(th)), 1), steps_left=self._left(),
                           notes=[way] if way else [], dry_run=True,
                           hand=tuple(round(float(v), 3) for v in hand[:3, 3]))
        self._check_slip("robot.drive()")
        res = self._call("drive", target=[tx, ty, th], **({} if about is None else {"about": [ax, ay]}))["result"]
        pose = [float(v) for v in res["pose"]]
        turned = math.degrees(pose[2] - byaw)
        self.asked = (self.asked[0], round(wrap_deg(self.asked[1] + turned), 2), self.asked[2])
        notes = self._slipped()
        if res.get("jammed") and res.get("stretched"):
            notes.append("the base stopped: the arm, held far out, was straightening its elbow (a straight arm gets "
                         f"stuck), so it {gave_way_how(res)}. Look whether the hand or what it holds catches on "
                         "something; home() before driving on")
        elif res.get("jammed"):
            notes.append("the base stopped: the arm, held out with the elbow open wider than a right angle, pressed on "
                         "something at full force, and driving on would have snapped it straight; it pulled the hand "
                         f"{GIVE_WAY_CM} cm back toward the shoulder. Look what it touched (the hand, the wrist or the "
                         "forearm) and move it clear, or home(), before driving on")
        elif res.get("off"):
            notes.append(f"the base was held off its path and stopped ({off_words(res['off'])} of where it should "
                         "have been): it touches something (a counter, an open door) - look before going on")
        elif res.get("blocked"):
            notes.append("the base stopped short: it is pushing against something (a counter, an open door) - "
                         "look before going on")
        if shuts and (res.get("blocked") or not res.get("reached")):
            notes.append(f"the hand went forward (away from the base) as the base turned: on a door's handle with "
                         f"`about` at its hinge that pushes the door shut. A door opens toward the base: "
                         f"turn={-relative[2]:g}")
        self.log({"kind": "drive", "target": [tx, ty, th], **({} if about is None else {"about": [ax, ay]}),
                  "result": brief(res)})
        return R.Drive(reached=bool(res.get("reached")), blocked=bool(res.get("blocked")),
                       at=(round(pose[0], 4), round(pose[1], 4)), heading=round(wrap_deg(math.degrees(pose[2])), 1),
                       target=(round(tx, 4), round(ty, 4)), target_heading=round(wrap_deg(math.degrees(th)), 1),
                       err_mm=round(1000.0 * float(res["err_m"]), 1), err_deg=round(float(res["err_deg"]), 1),
                       steps=int(res["steps"]), steps_left=self._left(), notes=notes)

    def _hand_way(self, about, turn: float) -> tuple[str, bool]:
        """Which way the grasp point first goes as the base turns ``turn`` degrees about the floor point
        ``about``, and whether that is mostly forward, away from the base, with something held (on a
        door's handle, about its hinge: pushing the door shut)."""
        _, _, byaw = self._base()
        dx, dy = (float(v) for v in self._tcp()[:2, 3] - np.asarray(about, float))
        c, s = math.cos(byaw), math.sin(byaw)
        ahead, aside = dx * c + dy * s, dy * c - dx * s  # the hand from the point, in the base's frame
        sign = 1.0 if turn > 0 else -1.0
        fwd, lft = -sign * aside, sign * ahead  # its first direction
        r = math.hypot(fwd, lft)
        if r < 0.02:
            return f"the hand stays within {100 * r:.0f} cm of the point: it turns in place", False
        parts = []
        if abs(fwd) >= 0.3 * r:
            parts.append("forward (away from the base)" if fwd > 0 else "back (toward the base)")
        if abs(lft) >= 0.3 * r:
            parts.append("to the left" if lft > 0 else "to the right")
        shuts = bool(self.holding) and fwd > 0.7 * r
        way = f"the hand goes round the point {r:.2f} m from it, first {' and '.join(parts)}"
        if shuts:
            way += (f". On a door's handle with the point at its hinge, that pushes the door shut; a door opens "
                    f"toward the base: turn={-turn:g}")
        return way, shuts

    # -- a dish by its rim -------------------------------------------------------------------------
    def _rim_pick(self, target, *, pitch=45.0, inset=0.012, under=0.015, lift=0.10, outer=False, dry_run=False):
        tilt, ins, down, up = (number(v, n) for v, n in ((pitch, "pitch"), (inset, "inset"), (under, "under"),
                                                         (lift, "lift")))
        if tilt is None or not 30.0 <= tilt <= 60.0:
            raise Refused("rim_pick: pitch is 30 to 60 degrees (the hand keeps it while it holds the dish)")
        if ins is None or not 0.004 <= ins <= 0.03:
            raise Refused("rim_pick: inset is how far in from the rim's outer edge the grasp point goes, 0.004 to "
                          "0.03 (m)")
        if down is None or not 0.005 <= down <= 0.03:
            raise Refused("rim_pick: under is how far under the rim's top the grasp point goes, 0.005 to 0.03 (m)")
        if up is None or not 0.0 <= up <= 0.25:
            raise Refused("rim_pick: lift is 0 to 0.25 (m)")
        if self.holding and not dry_run:
            raise Refused("rim_pick: the hand holds something: set it down and open first")
        p = self._dish_point(target)
        bx, by, byaw = self._base()
        for toward in (p[:2] - (bx, by), None):
            if toward is None:
                rim, why = rim_of(self._cloud(p), p, (bx, by), outer=bool(outer))
                if rim is None:
                    raise Refused(f"rim_pick: {why}")
                toward = rim.toward
            rel = wrap_deg(math.degrees(math.atan2(toward[1], toward[0]) - byaw))
            if abs(rel) > RIM_FACE_DEG:
                raise Refused(f"rim_pick: the dish is {abs(rel):.0f} degrees to the {'left' if rel > 0 else 'right'} "
                              f"of the base's heading: turn the base toward it first (robot.drive(turn={rel:.0f}))")
        u = np.array(rim.toward)
        angles = (tilt, round(math.degrees(math.atan2(u[1], u[0])), 1), 90.0)

        def pinch_at(i: float) -> np.ndarray:
            return np.array([rim.edge[0] + u[0] * i, rim.edge[1] + u[1] * i, rim.top - down])

        def result(**kw) -> R.RimPick:
            tcp = self._tcp()
            base = dict(center=tuple(round(v, 4) for v in rim.center), radius=round(rim.radius, 4),
                        top=round(rim.top, 4), on_z=round(rim.on_z, 4), angles=angles,
                        at=tuple(round(float(v), 4) for v in tcp[:3, 3]), steps_left=self._left())
            return R.RimPick(**{**base, **kw})

        g = pinch_at(ins)
        plan = [g + (0.0, 0.0, RIM_ABOVE_M), g, g + (0.0, 0.0, up)]
        checks = [self._goto(q, pitch=angles[0], yaw=angles[1], roll=angles[2], dry_run=True) for q in plan]
        bad = next((m for m in checks if not m.reached), None)
        self.log({"kind": "rim_pick", "rim": {"center": rim.center, "radius": rim.radius, "top": rim.top,
                                              "on_z": rim.on_z, "edge": rim.edge, "points": rim.points},
                  "angles": angles, "pinch": g, "outer": bool(outer), "reachable": bad is None,
                  "dry_run": bool(dry_run)})
        pinch = tuple(round(float(v), 4) for v in g)
        if bad is not None:
            d = np.asarray(rim.center) - np.array([bx, by])
            ahead = float(d @ np.array([math.cos(byaw), math.sin(byaw)]))
            aside = float(d @ np.array([-math.sin(byaw), math.cos(byaw)]))
            hint = (f"its middle is {ahead:.2f} m ahead of the base and {abs(aside):.2f} m to the "
                    f"{'left' if aside > 0 else 'right'}: robot.drive(forward={ahead - RIM_STAND_M:.2f}, "
                    f"left={aside:.2f}) puts it {RIM_STAND_M:g} m straight ahead")
            out = result(holding=False, pinch=pinch, dry_run=bool(dry_run), executed=False,
                         why=f"{bad.why or 'out of reach'} at {tuple(round(v, 3) for v in bad.target)}", notes=[hint])
            if dry_run:
                return out
            raise CallFailed("NotExecuted", str(out))
        if dry_run:
            return result(holding=False, pinch=pinch, dry_run=True)
        steps, notes, tries, width = 0, [], 0, None
        insets = [ins] + ([ins - RIM_RETRY_OUT_M] if ins - RIM_RETRY_OUT_M >= 0.004 else [])
        why = ""
        for i in insets:
            g = pinch_at(i)
            pinch = tuple(round(float(v), 4) for v in g)
            tries += 1
            m = self._goto(g + (0.0, 0.0, RIM_ABOVE_M), pitch=angles[0], yaw=angles[1], roll=angles[2], grip="open")
            steps += m.steps
            if self._width() < 0.9 * self.finger_stroke_m:
                steps += self._gripper("open").steps
            m = self._goto(g, speed=RIM_DOWN_SPEED)
            steps += m.steps
            if m.blocked and m.err_mm > 15.0:
                steps += self._goto(None, by=(0.0, 0.0, RIM_ABOVE_M)).steps
                why = (f"the fingers met something {m.err_mm / 10.0:.1f} cm short of the pinch point on the way "
                       "down (the rim's top, the contents or a neighbour): look, then try another inset")
                break
            grip = self._gripper("close")
            steps += grip.steps
            if grip.holding and grip.width_m >= RIM_EMPTY_M:
                width = grip.width_m
                why = ""
                break
            why = (f"the fingers closed on {100.0 * grip.width_m:.1f} cm, nothing between them, at "
                   f"{100.0 * i:.1f} cm in from the rim's edge")
            steps += self._gripper("open").steps
            steps += self._goto(None, by=(0.0, 0.0, RIM_ABOVE_M)).steps
        if width is None:
            if tries > 1 and not why.startswith("the fingers met"):
                why += f" (and {100.0 * insets[0]:.1f} cm in before)"
            return result(holding=False, pinch=pinch, tries=tries, steps=steps, why=why)
        self.slip_limit = RIM_SLIP_M
        if tries > 1:
            notes.append(f"the first pinch, {100.0 * insets[0]:.1f} cm in from the rim's edge, closed on nothing; "
                         f"this one is {100.0 * insets[tries - 1]:.1f} cm in")
        if width > 0.045:
            notes.append(f"the fingers closed on {100.0 * width:.1f} cm, more than a dish's wall: they may hold "
                         "what is in it or the wall and its contents - look")
        if up > 0:
            m = self._goto(None, by=(0.0, 0.0, up))
            steps += m.steps
            notes += m.notes
        holding = bool(self.holding)
        return result(holding=holding, width_m=round(self._width(), 4) if holding else None, pinch=pinch,
                      tries=tries, steps=steps, notes=notes,
                      why="" if holding else "it slipped out on the lift - look where it is")

    def _dish_point(self, target) -> np.ndarray:
        """A point on the dish (x, y, z): a measured centre at its top, or the point given."""
        if isinstance(target, (RR.Thing, RR.Mask, str)) or (
                isinstance(target, (tuple, list)) and target and isinstance(target[0], (str, RR.Mask))):
            thing = self._measure(target)
            c = thing.center
            return np.array([c[0], c[1], thing.top if thing.top is not None else c[2]], float)
        return point_of(target)

    def _cloud(self, p) -> np.ndarray:
        """Every camera's depth points (the robot left out) within RIM_CLOUD_M across of ``p``."""
        out = []
        for v in self.views().values():
            ys, xs = np.nonzero(v.valid() & ~v.robot)
            q = v.back_project(xs.astype(float), ys.astype(float), v.depth[ys, xs].astype(float))
            out.append(q[np.hypot(q[:, 0] - p[0], q[:, 1] - p[1]) < RIM_CLOUD_M])
        return np.concatenate(out) if out else np.zeros((0, 3))


def off_words(off) -> str:
    """'4 cm behind and 2 cm to the right, turned 3 degrees left' from (ahead, left, turn degrees)."""
    ahead, left, turn = (float(v) for v in off)
    parts = []
    if abs(ahead) >= 0.005:
        parts.append(f"{100 * abs(ahead):.0f} cm {'ahead' if ahead > 0 else 'behind'}")
    if abs(left) >= 0.005:
        parts.append(f"{100 * abs(left):.0f} cm to the {'left' if left > 0 else 'right'}")
    words = " and ".join(parts) or "at the place"
    if abs(turn) >= 0.5:
        words += f", turned {abs(turn):.0f} degrees {'left' if turn > 0 else 'right'}"
    return words


def xy_of(value, name: str) -> tuple[float, float]:
    try:
        v = np.asarray(value, float).reshape(-1)
    except (TypeError, ValueError):
        raise Refused(f"drive({name}=...): a floor point (x, y) in metres") from None
    if v.size not in (2, 3) or not np.all(np.isfinite(v)):
        raise Refused(f"drive({name}=...): a floor point (x, y) in metres")
    return float(v[0]), float(v[1])
