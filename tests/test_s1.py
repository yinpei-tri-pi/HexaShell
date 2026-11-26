"""System1 in RoboCasa (robot.s1, subgoal labels): the host against the fake kitchen and a fake System1.

Run from the checkout, in the policy environment: ``python -m pytest -q tests/test_s1.py``.
"""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

from hexashell.benches import results as R  # noqa: E402
from hexashell.benches.robocasa import s1 as S1  # noqa: E402
from hexashell.kernel.host import CallFailed  # noqa: E402
from hexashell.runtime import card  # noqa: E402
from hexashell.runtime.episode import Settings  # noqa: E402
from hexashell.runtime.records import Records  # noqa: E402


def _open(s1="first", labels=False, horizon=600, fake=None, **settings):
    import fakes_casa as F

    out = Path(tempfile.mkdtemp(prefix="hexashell-s1-"))
    session = F.FakeCasaSession(sam3=False, kitchen=F.FakeKitchen(horizon=horizon, size=256))
    rec = Records(out, session.info, name=session.record_name())
    session.open(Settings(s1=s1, s1_url="ws://fake", subgoal_labels=labels, **settings), rec, lambda *a: None)
    if fake is not None:
        session.host.s1_client = fake
    return session, rec, out


def _failed(call, kind):
    try:
        call()
    except CallFailed as exc:
        assert exc.kind == kind, (exc.kind, exc.text)
        return exc
    raise AssertionError(f"no {kind}")


def _states(rec) -> list[dict]:
    path = Path(rec.dir) / "states.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def test_s1_queries_spread_over_servers():
    class Fake:
        def __init__(self, name, fail=False):
            self.name, self.fail, self.n, self.metadata, self.url = name, fail, 0, {}, name

        def infer(self, obs):
            if self.fail:
                raise S1.S1Unavailable(f"{self.name} down")
            self.n += 1
            return {"by": self.name}

        def close(self):
            pass

    c = S1.S1Client("ws://a:1, ws://b:2")
    assert c.url == "ws://a:1,ws://b:2"
    c.servers = [Fake("a"), Fake("b")]
    for _ in range(10):
        c.infer({})
    assert [s.n for s in c.servers] == [5, 5]  # in turn
    c.servers[0].fail = True
    assert all(c.infer({})["by"] == "b" for _ in range(4))  # a server that fails is left out
    c.servers[1].fail = True
    try:
        c.infer({})
        raise AssertionError("no error")
    except S1.S1Unavailable:
        pass


def test_s1_off_needs_no_labels():
    session, rec, _ = _open(s1="off")
    try:
        host = session.host
        assert host.s1_mode == "" and not host.labels_required and session.prompt_variant() is None
        m = host.dispatch("goto", (), {"by": (0, 0, 0.02)})
        assert m.ok
        exc = _failed(lambda: host.dispatch("s1", ("pull the cabinet door open",), {}), "ValueError")
        assert "not part of this run" in exc.text
    finally:
        session.close()


def test_labels_required_and_sticky():
    session, rec, _ = _open(s1="off", labels=True)
    try:
        host = session.host
        assert session.prompt_variant() == "labels"
        labels = card.system_prompt("robocasa", "labels")
        assert "one turn per step" in labels and "robot.s1" not in labels
        exc = _failed(lambda: host.dispatch("goto", (), {"by": (0, 0, 0.02)}), "RobotError")
        assert "subgoal=" in exc.text and session.step == 0
        m = host.dispatch("goto", (), {"by": (0, 0, 0.02), "subgoal": "reach to the box"})
        assert m.ok and host.label == "reach to the box" and session.kitchen.label == ("reach to the box", "agent")
        host.dispatch("wait", (3,), {})  # no subgoal: the last one goes on
        g = host.dispatch("gripper", ("close",), {"subgoal": "Grasp The Box"})
        assert any("lowercase" in n for n in g.notes), g.notes
        sg = host.dispatch("subgoal", (), {})
        assert isinstance(sg, R.Subgoal) and sg.text == "Grasp The Box"
        rows = _states(rec)
        assert rows and all(r.get("subgoal") for r in rows), rows[:2]
        assert {r["subgoal"] for r in rows} == {"reach to the box", "Grasp The Box"}
    finally:
        session.close()


def test_s1_runs_and_hands_back():
    import fakes_casa as F

    fake = F.FakeS1(up=0.5, grip=-1.0, rate=0.05)
    session, rec, _ = _open(s1="first", fake=fake)
    try:
        host = session.host
        assert host.labels_required and session.prompt_variant() == "s1"
        assert "robot.s1()" in card.system_prompt("robocasa", "s1") and "General hints" in card.system_prompt("robocasa", "s1")
        z0 = float(host._tcp()[2, 3])
        r = host.dispatch("s1", ("reach to the box",), {})
        assert isinstance(r, R.S1Run) and r.done and r.stop == "progress" and 5 < r.steps < 40, r
        assert float(host._tcp()[2, 3]) > z0 + 0.03, (z0, host._tcp()[2, 3])
        assert "System1 judged it done" in str(r) and "steps left" in str(r)
        assert any(n.startswith("the hand moved") for n in r.notes), r.notes
        # the request is System1's training contract
        q = fake.requests[0]
        assert q["prompt"] == "reach to the box" and q["task_goal"] == "pick up the red box from the counter"
        assert q["quality"] == "Success" and q["executed_step"] == 0 and q["gripper_flag"] == "Open"
        assert q["est_length"] == S1.est_length("reach to the box")[0]
        assert q["observation/wrist"].shape == (224, 224, 3) and q["observation/anchor_wrist"].shape == (224, 224, 3)
        assert q["observation/state"].shape == (16,) and q["observation/anchor_state"].shape == (16,)
        if len(fake.requests) > 1:  # later queries keep the anchor of the call's start
            assert np.array_equal(fake.requests[1]["observation/anchor_state"], q["observation/anchor_state"])
            assert fake.requests[1]["executed_step"] == S1.REPLAN_STEPS
        # rows of System1's steps carry its subgoal and who moved
        rows = _states(rec)
        assert rows and all(x["subgoal"] == "reach to the box" and x["by"] == "s1" for x in rows), rows[:2]
        # the next motion (no subgoal: the same one goes on, by the agent) starts where System1 left the hand
        at = host._tcp()[:3, 3].copy()
        m = host.dispatch("goto", (), {"by": (0, 0, 0.0)})
        assert m.ok and np.allclose(m.at, at, atol=0.003), (m.at, at)
        assert _states(rec)[-1]["by"] == "agent" and _states(rec)[-1]["subgoal"] == "reach to the box"
    finally:
        session.close()


def test_s1_budget_gripper_and_unavailable():
    import fakes_casa as F

    fake = F.FakeS1(up=0.2, grip=1.0, rate=0.0)  # never done; closes the fingers
    session, rec, _ = _open(s1="guide", fake=fake)
    try:
        host = session.host
        r = host.dispatch("s1", ("grasp the box",), {"steps": 30})
        assert r.stop == "budget" and not r.done and r.steps == 30 and r.budget == 30, r
        assert host.grip_goal == 0.0 and any("budget" in n for n in r.notes), (host.grip_goal, r.notes)
        assert any("robot.s1('continue to grasp the box')" in n for n in r.notes), r.notes
        assert any("grasp missed" in n and "'grasp the box again'" in n for n in r.notes), r.notes
        assert fake.requests[-1]["gripper_flag"] == "Close"  # the fingers were commanded closed
        fake.grip = -1.0
        host.dispatch("gripper", ("open",), {})
        exc = _failed(lambda: host.dispatch("s1", ("lift the box",), {}), "ValueError")  # empty fingers: refused
        assert "hold nothing" in exc.text and "grasp it again" in exc.text
        host.holding = None  # not known (a light hold, or mid-close): it runs, and says so when it ends empty
        r = host.dispatch("s1", ("lift the box",), {"steps": 10})
        assert any("hold nothing" in n for n in r.notes), r.notes
        _failed(lambda: host.dispatch("s1", ("grasp the box",), {"steps": 999}), "ValueError")
        _failed(lambda: host.dispatch("s1", ("",), {}), "ValueError")
        fake.fail = True
        exc = _failed(lambda: host.dispatch("s1", ("reach to the box",), {}), "RobotError")
        assert "not reachable" in exc.text and "other robot calls" in exc.text
    finally:
        session.close()


def test_one_s1_step_per_cell():
    import fakes_casa as F

    fake = F.FakeS1(up=0.5, grip=-1.0, rate=0.05)
    session, rec, _ = _open(s1="first", fake=fake)
    try:
        host = session.host
        session.cell_started(1)
        host.dispatch("goto", (), {"by": (0, 0, 0.01), "subgoal": "reach to the box"})  # before System1: fine
        host.dispatch("s1", ("reach to the box",), {})
        host.dispatch("state", (), {})  # looking and reading: fine
        for name, args, kw in (("s1", ("reach to the box",), {}), ("goto", (), {"by": (0, 0, 0.01)}),
                               ("gripper", ("open",), {})):
            exc = _failed(lambda: host.dispatch(name, args, kw), "RobotError")
            assert "already did a step in this cell" in exc.text and "'continue to <step>'" in exc.text
        session.cell_started(2)
        assert host.dispatch("s1", ("continue to reach to the box",), {}).steps >= 0
        session.cell_started(3)
        fake.fail = True
        _failed(lambda: host.dispatch("s1", ("reach to the box",), {}), "RobotError")
        assert host.dispatch("goto", (), {"by": (0, 0, 0.01)}).ok  # System1 never moved: the cell goes on
    finally:
        session.close()


def test_turns_thought_judge_subgoal():
    import fakes_casa as F
    from hexashell.runtime.episode import TURN_TOOLS

    fake = F.FakeS1(up=0.5, grip=-1.0, rate=0.05)
    session, rec, _ = _open(s1="first", fake=fake)
    try:
        host = session.host
        assert session.tools() is TURN_TOOLS
        props = TURN_TOOLS[0]["function"]["parameters"]["properties"]
        assert set(props) == {"thought", "judge", "subgoal", "milestone", "milestones", "planner_reasoning", "code"}

        def turn(n, judge, subgoal, thought="...", **planner):
            return session.cell_started(n, {"thought": thought, "judge": judge, "subgoal": subgoal, **planner})

        # turn 1: no judge needed (task_begin); robot.s1() executes the turn's subgoal
        assert turn(1, None, "reach to the box", "the box is ahead") is None
        r = host.dispatch("s1", (None,), {"est_len": 999})
        assert r.subgoal == "reach to the box" and fake.requests[-1]["prompt"] == "reach to the box"
        opts, _ = S1.est_options("reach to the box")
        assert fake.requests[-1]["est_length"] in [v for v, _ in opts]  # snapped to the nearest option
        assert any("not one of this step's options" in n for n in r.notes) and any(n.startswith("length ") for n in r.notes)
        head = session.cell_ended(1)
        assert head.startswith("Turn 1 · subgoal 'reach to the box' · executed by System1 · judge recorded: task_begin"), head
        # turn 2: the last turn moved, so a judge is needed; task_begin is for the first turn only
        assert "judge it first" in turn(2, None, "grasp the box") and "(System1)" in turn(2, None, "grasp the box")
        assert "first turn only" in turn(2, "task_begin", "grasp the box")
        assert "not one of" in turn(2, "maybe", "grasp the box")
        assert "needs a subgoal" in turn(2, "subgoal_complete", "")
        assert turn(2, "subgoal_complete", "grasp the box", "the hand is at the box", milestone="M1: pick up the box",
                    planner_reasoning="The open hand is at the box. Next, grasp it.") is None
        exc = _failed(lambda: host.dispatch("gripper", ("close",), {"subgoal": "lift the box"}), "RobotError")
        assert "one subgoal per turn" in exc.text
        _failed(lambda: host.dispatch("s1", ("lift the box",), {}), "ValueError")  # s1 runs the turn's subgoal only
        _failed(lambda: host.dispatch("subgoal", ("lift the box",), {}), "ValueError")
        host.dispatch("gripper", ("close",), {})
        assert session.cell_ended(2).startswith("Turn 2 · subgoal 'grasp the box' · executed by harness")
        # turn 3 looks only; turn 4 may then leave the judge out
        assert turn(3, "subgoal_complete", "lift the box") is None
        host.dispatch("state", (), {})
        assert "nothing moved" in session.cell_ended(3)
        assert turn(4, None, "lift the box", "it holds the box") is None
        session.cell_ended(4)
        # an incomplete judgement followed by another step: a note in the header
        assert turn(5, "subgoal_incomplete", "reach to the shelf") is None
        assert "an incomplete step goes on as 'continue to grasp the box'" in session.cell_ended(5)
        ev = [json.loads(x) for x in (Path(rec.dir) / "events.jsonl").read_text().splitlines()]
        judges = [(e["judge"], e["of"], e["of_by"]) for e in ev if e.get("kind") == "judge"]
        assert judges == [("task_begin", None, None), ("subgoal_complete", "reach to the box", "s1"),
                          ("subgoal_complete", "grasp the box", "agent"), ("subgoal_incomplete", "grasp the box", "agent")], judges
        second = [e for e in ev if e.get("kind") == "judge"][1]  # the planner model's text rides on the judge event
        assert second["milestone"] == "M1: pick up the box" and second["planner_reasoning"].startswith("The open hand")
        assert [e for e in ev if e.get("kind") == "judge"][0]["planner_reasoning"] == ""
        subs = [(e["text"], e["by"]) for e in ev if e.get("kind") == "subgoal"]
        assert subs[:2] == [("reach to the box", "s1"), ("grasp the box", "agent")], subs
    finally:
        session.close()


def test_s1_ends_with_the_episode():
    import fakes_casa as F

    fake = F.FakeS1(up=0.3, grip=-1.0, rate=0.0)
    session, rec, _ = _open(s1="first", fake=fake, horizon=25)
    try:
        from hexashell.kernel.host import Stop

        try:
            session.host.dispatch("s1", ("reach to the box",), {})
            raise AssertionError("no Stop")
        except Stop:
            pass
        assert session.step == 25 and session.over
    finally:
        session.close()


def test_est_length_and_style():
    assert S1.est_length("pull the cabinet door open")[1] == "trained"
    opts, src = S1.est_options("reach to the cabinet door handle")
    assert src == "trained" and len(opts) == 3 and opts[0][1] >= opts[1][1] >= opts[2][1]
    assert S1.pick_length("reach to the cabinet door handle", opts[2][0])[0] == opts[2][0]
    assert S1.pick_length("reach to the cabinet door handle", None)[0] == opts[0][0]
    assert S1.est_length("continue to pull the cabinet door open")[0] in (50, 75, 100, 125, 150, 175, 200)
    assert S1.est_length("grasp the cabinet door handle again")[1] == "trained"
    assert S1.est_length("pull the zorblax open")[1] == "verb"
    assert S1.est_length("xyzzy")[1] == "default"
    assert S1.style_notes("reach to the stove front-left knob") == []
    notes = S1.style_notes("Open the door and then close it")
    assert any("lowercase" in n for n in notes) and any("one step" in n for n in notes), notes
    assert any("not a verb" in n for n in S1.style_notes("the knob please"))
    # fine-grained steps: reach, then grasp; lift, then carry; placing stays one step unless the lower step is known
    assert S1.fine_steps("reach and grasp the cabinet door handle") == ["reach to the cabinet door handle",
                                                                        "grasp the cabinet door handle"]
    assert S1.fine_steps("lift and carry the kettle to the front-left stove burner") == [
        "lift the kettle", "carry the kettle to the front-left stove burner"]
    assert S1.fine_steps("lower the bowl into the microwave and release") == ["lower the bowl into the microwave",
                                                                             "release the bowl"]
    assert S1.fine_steps("lower and release the tomato into the pot") == ["lower the tomato into the pot",
                                                                         "release the tomato"]
    assert S1.fine_steps("pull the drawer open and release") == ["pull the drawer open", "release the handle"]
    assert S1.fine_steps("grasp and lift the bowl") == ["grasp the bowl", "lift the bowl"]
    assert S1.fine_steps("move over the toaster and wait for the bread") == ["move over the toaster",
                                                                             "wait for the bread"]
    assert S1.fine_steps("pull the cabinet door open") == ["pull the cabinet door open"]
    assert any("one motion per subgoal" in n for n in S1.style_notes("reach and grasp the mug"))
    # retries: 'continue to X' (stopped partway) and 'X again' (failed, once more) keep their wording
    assert S1.base_step("continue to grasp the mug") == S1.base_step("grasp the mug again") == "grasp the mug"
    assert S1.continue_step("grasp the mug again") == "continue to grasp the mug"
    assert S1.again_step("continue to grasp the mug") == "grasp the mug again"
    assert S1.fine_steps("grasp the mug again") == ["grasp the mug again"]
    assert S1.fine_steps("continue to reach and grasp the bowl") == ["continue to reach to the bowl", "grasp the bowl"]
    assert S1.fine_steps("reach and grasp the bowl again") == ["reach to the bowl", "grasp the bowl again"]
    assert S1.style_notes("continue to pull the cabinet door open") == []
    assert S1.style_notes("grasp the cabinet door handle again") == []
    assert S1.est_length("grasp the cabinet door handle again")[1] == "trained"
    assert S1.is_control_step("reach to the stove front-left knob") and S1.is_control_step("press the start button")
    assert not S1.is_control_step("retract the arm from the toaster lever")
    assert not S1.is_control_step("go to the stove") and not S1.is_control_step("pull the cabinet door open")


def test_stop_tracker_matches_the_rule():
    t = S1.StopTracker()
    still = np.zeros(12)
    still[6] = -1.0
    for i in range(4):
        t.update(still, np.full(20, 0.96) if i == 0 else None, raw16=np.r_[np.zeros(14), 0.04, -0.04])
        assert not t.should_stop()  # not yet `window` quiet steps
    t.update(still, None, raw16=np.r_[np.zeros(14), 0.04, -0.04])
    assert t.should_stop()
    moving = still.copy()
    moving[0] = 0.5
    t.update(moving, None)
    assert not t.should_stop() and not t.should_stop_lookahead(np.tile(moving, (20, 1)))
    assert t.should_stop_lookahead(np.tile(still, (20, 1)))


def test_stop_tracker_waits_for_the_fingers_after_a_flip():
    """SimmeringSauce l26 (debug round): System1's grasp stopped 10 steps after it closed the gripper, the command
    still at 0.8 and the fingers closing; the next turn judged the grasp done from pictures of fingers on their
    way.  A run stops only once the command is fully closed and the gap has kept still."""
    t = S1.StopTracker()
    still_open, closing = np.zeros(12), np.zeros(12)
    still_open[6], closing[6] = -1.0, 1.0
    gap = lambda w: np.r_[np.zeros(14), w / 2, -w / 2]  # noqa: E731
    for i in range(6):
        t.update(still_open, np.full(20, 0.96) if i == 0 else None, raw16=gap(0.08), level=-1.0)
    assert t.should_stop()
    level, width = -1.0, 0.08
    for k in range(10):  # the command climbs 0.2 a step, the fingers follow and stop on the handle at 3 cm
        level, width = min(1.0, level + 0.2), max(0.03, width - 0.008)
        t.update(closing, np.full(20, 0.99) if k == 0 else None, raw16=gap(width), level=level)
        if level < 1.0 - 1e-6:
            assert not t.should_stop() and not t.should_stop_lookahead(np.tile(closing, (20, 1)))
    stops = []
    for k in range(6):  # fully closed: still fingers for `window` steps
        t.update(closing, None, raw16=gap(0.03), level=1.0)
        stops.append(t.should_stop())
    assert stops[-1] and not stops[0]
    # a run whose first action already closes (no flip within the run): the level shows the fingers on their way
    t = S1.StopTracker()
    level = -1.0
    for k in range(10):
        level = min(1.0, level + 0.2)
        t.update(closing, np.full(20, 0.99) if k == 0 else None, raw16=gap(0.05), level=level)
        if level < 1.0 - 1e-6:
            assert not t.should_stop()
    # an older server without the level: at least the command's whole flip (10 steps) before it may stop
    t = S1.StopTracker()
    for i in range(6):
        t.update(still_open, np.full(20, 0.96) if i == 0 else None, raw16=gap(0.08))
    t.update(closing, None, raw16=gap(0.03))
    waited = 1
    while not t.should_stop():
        t.update(closing, None, raw16=gap(0.03))
        waited += 1
    assert waited == S1.StopConfig().grip_ramp_steps + 1


def test_planner_fields_off_is_the_turn_of_2026_11_19():
    """planner_fields=no (an A/B arm): the turn without milestone / planner_reasoning and the prompt part of then."""
    from hexashell.runtime import card as cards
    from hexashell.runtime.episode import TURN_TOOLS_V0

    on, off = cards.system_prompt("robocasa", variant="s1"), cards.system_prompt("robocasa", variant="s1v0")
    assert "planner_reasoning" in on and "planner_reasoning" not in off and "milestone" not in off
    assert "robot.s1()" in off and off.count("# 7. System1") == 1 and on.count("# 7. System1") == 1
    props = TURN_TOOLS_V0[0]["function"]["parameters"]
    assert set(props["properties"]) == {"thought", "judge", "subgoal", "code"}
    assert props["required"] == ["thought", "judge", "subgoal", "code"]
    session, rec, _ = _open(s1="first", planner_fields=False)
    try:
        assert session.prompt_variant() == "s1v0" and session.tools() is TURN_TOOLS_V0
    finally:
        session.close()
    session, rec, _ = _open(s1="first")
    try:
        assert session.prompt_variant() == "s1" and "planner_reasoning" in json.dumps(session.tools())
    finally:
        session.close()


def test_card_has_the_s1_notes():
    session, rec, _ = _open(s1="first")
    try:
        text, used = session.card(Settings(skills=True, s1="first"))
        assert "## System1 on this task" in text and "who" in text and used.get("s1") == "first"
        if used.get("skill"):  # the System1 plan comes before the notes on doing steps by hand
            assert text.index("## System1 on this task") < text.index("## Notes for this task: what counts as done")
        if (ROOT / "skills" / "robocasa_s1" / f"{session.task}.md").exists():
            assert used.get("s1_skill") and "robot.s1()" in text and "est_len" not in text and "<!--" not in text
    finally:
        session.close()
    session, rec, _ = _open(s1="explore")
    try:
        text, used = session.card(Settings(skills=True, s1="explore"))
        assert "EVERY step to robot.s1" in text and used.get("s1") == "explore"
    finally:
        session.close()
    session, rec, _ = _open(s1="off")
    try:
        text, used = session.card(Settings(skills=True))
        assert "System1" not in text and "s1" not in used
    finally:
        session.close()


def test_card_has_task_hints():
    import fakes_casa as F

    session = F.FakeCasaSession(task="HeatKebabSandwich", sam3=False, kitchen=F.FakeKitchen(horizon=2700, size=256))
    rec = Records(Path(tempfile.mkdtemp()), session.info, name=session.record_name())
    st = Settings(s1="first", s1_url="ws://fake", skills=True)
    session.open(st, rec, lambda *a: None)
    try:
        text, used = session.card(st)
        assert used.get("s1_hints") and "Hints for this task" in text and "pull the toaster" in text
        assert text.index("## System1 on this task") < text.index("Hints for this task")
    finally:
        session.close()


def test_s1_prompt_part_only_with_s1():
    plain = card.system_prompt("robocasa")
    with_s1 = card.system_prompt("robocasa", variant="s1")
    assert "robot.s1" not in plain
    assert "robot.s1" in with_s1 and with_s1.startswith(plain.split("\n", 1)[0])


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"ok    {name}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            import traceback

            print(f"FAIL  {name}: {type(exc).__name__}: {exc}")
            traceback.print_exc()
    sys.exit(1 if failed else 0)
