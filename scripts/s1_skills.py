"""Draft skills/robocasa_s1/<Task>.md: how to give a RoboCasa task's steps to System1.

From three sources:
  --episodes  a System2+System1 evaluation (sys1_sys2 / openpi combine run: <dir>/<Task>__*/episode.json), for the
              steps that worked in order and how often System1 finished each (the next System2 judgement);
  --vocab     System1's training subgoals per task (task -> [{subgoal, count}]);
  --sequences its training sequences per task (task -> [{sequence, count}]).

Each step is marked S1 (System1 finished it reliably), S1-CHECK (mostly) or YOU (do it yourself); steps of small
precise contact (knobs, buttons, levers, switches, stirring, the spout) are YOU unless System1 did them reliably.
The drafts are meant to be read and edited before use.

  python3 scripts/s1_skills.py --episodes RUN_DIR --vocab subgoal_vocab.json --sequences subgoal_sequences.json \
      --out skills/robocasa_s1
"""

from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from hexashell.benches.robocasa import protocol as P  # noqa: E402
from hexashell.benches.robocasa import s1 as S1  # noqa: E402

RELIABLE, MOSTLY, MIN_N = 0.85, 0.6, 6
#: a control step System1 failed this often or more gets no System1 try at all
CONTROL_HOPELESS = 0.2
#: small precise motions System1 does badly that are not controls
PRECISE = re.compile(r"\b(stir|swivel)\b")


def base_form(s: str) -> str:
    s = re.sub(r"\s+", " ", s.lower().strip().rstrip("."))
    s = re.sub(r"\s+again$", "", s)
    return s


def is_continue(s: str) -> bool:
    return s.startswith("continue to ") or s.startswith("finish ") or s.startswith("keep ")


def read_episodes(root: Path):
    """task -> (episodes, successes, per-step [ok, fail], successful sequences)."""
    out = collections.defaultdict(lambda: {"n": 0, "ok": 0, "steps": collections.defaultdict(lambda: [0, 0]),
                                           "cont": collections.defaultdict(lambda: [0, 0]),
                                           "again": collections.defaultdict(lambda: [0, 0]),
                                           "seqs": collections.Counter(), "all_seqs": collections.Counter()})
    for d in sorted(root.iterdir()):
        p = d / "episode.json"
        if not p.exists():
            continue
        e = json.loads(p.read_text())
        t = out[e["task_name"]]
        t["n"] += 1
        t["ok"] += bool(e["episode_success"])
        turns = e["turns"]
        seq = []
        for k, turn in enumerate(turns):
            sg = turn.get("subgoal")
            if not sg:
                continue
            if turn.get("env_success_after"):
                ok = True
            elif k + 1 < len(turns):
                ok = turns[k + 1].get("judge") in ("subgoal_complete", "task_finish")
            else:
                ok = None
            s = base_form(sg)
            if re.search(r"\sagain\.?$", sg.strip().lower()) and ok is not None:
                t["again"][re.sub(r"^continue to ", "", s)][0 if ok else 1] += 1
            if is_continue(s):
                key = re.sub(r"^(continue to|finish|keep) ", "", s)
                if ok is not None:
                    t["cont"][key][0 if ok else 1] += 1
                continue
            if ok is not None:
                t["steps"][s][0 if ok else 1] += 1
            if not seq or seq[-1] != s:
                seq.append(s)
        (t["seqs"] if e["episode_success"] else t["all_seqs"])[tuple(seq)] += 1
    return out


def mark(step: str, stats) -> tuple[str, str]:
    ok, fail = stats.get(step, (0, 0))
    n = ok + fail
    rate = ok / n if n else None
    if S1.is_control_step(step):  # which knob / button System1 cannot tell: one try at most, checked by eye
        if n >= MIN_N and rate < CONTROL_HOPELESS:
            return "YOU", f"System1 {ok} of {n}"
        return "S1-ONCE", (f"System1 {ok} of {n}" if n else "not seen in our runs")
    precise = bool(PRECISE.search(step)) and not step.startswith(("reach", "retract", "go ", "search", "move"))
    if n >= MIN_N:
        if rate >= RELIABLE:
            return "S1", f"{ok} of {n}"
        if rate >= MOSTLY and not precise:
            return "S1-CHECK", f"{ok} of {n}"
        return "YOU", f"System1 {ok} of {n}"
    return ("YOU", "precise contact") if precise else ("S1", "few tries seen" if n else "not seen in our runs")


WHAT = {"S1": "give it to System1",
        "S1-ONCE": ("a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and "
                    "that it took; if not, do it yourself (no continue / again)"),
        "S1-CHECK": "System1 mostly does it: look closely after, finish or redo it yourself if needed",
        "YOU": "do it yourself with the other calls (still name it with subgoal=)"}


def draft(task: str, ep, vocab, seqs) -> str:
    stats = ep["steps"] if ep else {}
    if ep and ep["seqs"]:
        seq = list(ep["seqs"].most_common(1)[0][0])
        source = f"the order that worked most often in our runs ({ep['seqs'].most_common(1)[0][1]} episodes)"
    elif seqs.get(task):
        seq = [base_form(s) for s in seqs[task][0]["sequence"] if not is_continue(base_form(s))]
        source = "the most common order in System1's training"
    elif ep and ep["all_seqs"]:
        seq = list(ep["all_seqs"].most_common(1)[0][0])
        source = "the steps our runs tried most often (no run of this task succeeded)"
    else:
        seq = []
        source = ""
    fine, came_from = [], {}
    for step in seq:
        parts = S1.fine_steps(step)
        for part in parts:
            if fine and fine[-1] == part:
                continue
            fine.append(part)
            if len(parts) > 1:
                came_from.setdefault(part, step)
    seq = fine
    lines = [f"<!-- draft from scripts/s1_skills.py: review before use -->"]
    if ep:
        lines.append(f"With a small planner choosing System1's steps, this task succeeded in {ep['ok']} of {ep['n']} "
                     "of our episodes.")
    trained = bool(vocab.get(task))
    if not trained:
        lines.append("System1 was not trained on this task: its steps here are ones it learned on other tasks.")
    if seq:
        lines += ["", f"Steps in System1's words, in {source}. S1: {WHAT['S1']}; S1-CHECK: {WHAT['S1-CHECK']}; "
                      f"S1-ONCE: {WHAT['S1-ONCE']}; YOU: {WHAT['YOU']}.", ""]
        marks = []
        for i, step in enumerate(seq, 1):
            m, why = mark(step, stats)
            ok, fail = stats.get(step, (0, 0))
            if step in came_from and ok + fail < MIN_N:  # judged as part of the compound step our runs gave
                m, why = mark(came_from[step], stats)
                why = f"as part of '{came_from[step]}': {why}"
            marks.append(m)
            extra = ""
            c_ok, c_fail = (ep["cont"].get(step, (0, 0)) if ep and not S1.is_control_step(step) else (0, 0))
            if c_ok + c_fail >= 3:
                c_rate = c_ok / (c_ok + c_fail)
                extra += (f"; stopped partway, `{S1.continue_step(step)}` finished it {c_ok} of {c_ok + c_fail} times"
                          + (" - finish it yourself instead" if c_rate < 0.3 else ""))
            a_ok, a_fail = (ep["again"].get(step, (0, 0)) if ep and not S1.is_control_step(step) else (0, 0))
            if a_ok + a_fail >= 3:
                extra += f"; failed, `{S1.again_step(step)}` did it {a_ok} of {a_ok + a_fail} times"
            lines.append(f"{i}. `{step}` - {m} ({why}){extra}")
        # the example: one System1 step per cell, then look; the first step marked for System1
        first = next((j for j, m in enumerate(marks) if m != "YOU"), None)
        if first is not None:
            step = seq[first]
            lines += ["", "One System1 step per cell, then look and decide (for example, step "
                      f"{first + 1}):", "", "```python", f"r = robot.s1('{step}')", "print(r)",
                      "print(robot.state())", "robot.look()", "```", "",
                      f"Next reply: done - step {first + 2 if first + 1 < len(seq) else 'none: check the task'}; "
                      f"partway - `{S1.continue_step(step)}`; failed - `{S1.again_step(step)}` "
                      "(after putting things right); no better after that - do it yourself."]
            controls = [j + 1 for j, m in enumerate(marks) if m == "S1-ONCE"]
            if controls:
                lines += ["", f"Step{'s' if len(controls) > 1 else ''} {', '.join(map(str, controls))} "
                          f"{'are' if len(controls) > 1 else 'is'} on a control: no continue or again there - after "
                          "System1's one try, check it chose the one the task names and that it took, else do it "
                          "yourself."]
    lines += wordings(task, seq, vocab, stats)
    return "\n".join(lines) + "\n"


#: how a step's first word groups it, in the order the groups are listed
GROUPS = (("reach", ("reach",)), ("grasp", ("grasp", "pick", "hook")), ("pull", ("pull", "open", "slide")),
          ("push", ("push", "close", "shut")), ("lift", ("lift", "raise")), ("carry", ("carry", "move", "bring")),
          ("lower / release", ("lower", "place", "put", "set", "release", "drop")), ("turn", ("turn", "rotate", "twist")),
          ("press", ("press",)), ("retract", ("retract", "back")), ("navigate", ("go", "search", "navigate", "drive")))


def group_of(s: str) -> str | None:
    """The motion group of a fine-grained step (None: leave it out)."""
    if s.startswith(("close the gripper", "open the gripper")):
        return "grasp" if s.startswith("close") else "lower / release"
    if s.startswith(("turn the base", "rotate the base", "reposition the base", "back up the base", "move the base")):
        return "navigate"
    if s.startswith(("carry on ", "reposition ")):
        return None
    if s.startswith("press") and re.search(r"\b(door|closed|shut)\b", s):
        return "push"
    verb = s.split()[0]
    return next((g for g, verbs in GROUPS if verb in verbs), None)


def one_motion(s: str) -> bool:
    """A single motion in System1's words: no joined motions ('grasp X and pull Y', 'lower X and release')."""
    return len(S1.fine_steps(s)) == 1 and " and " not in s


PER_GROUP = 8
OBJECT = re.compile(r"\bthe ((?:[a-z]+[- ]){0,4}?[a-z]+?)(?= (?:to|into|onto|on|in|under|inside|over|from|out|open|"
                    r"closed|shut|clockwise|counterclockwise|down|up|off|toward|towards|with|by)\b|$)")


def _global(vocab) -> collections.Counter:
    g = collections.Counter()
    for rows in vocab.values():
        for r in rows:
            g[r["subgoal"]] += int(r["count"])
    return g


_GLOBAL: collections.Counter | None = None


def wordings(task: str, seq, vocab, stats) -> list[str]:
    """System1's fine-grained wordings for this task's things, grouped by motion, most trained first: the task's
    own training subgoals and the steps our runs gave, and for a task System1 was not trained on, the subgoals
    of other tasks about the same things."""
    global _GLOBAL
    if _GLOBAL is None:
        _GLOBAL = _global(vocab)
    pool = collections.Counter({r["subgoal"]: int(r["count"]) for r in (vocab.get(task) or [])})
    things = {m.group(1) for step in seq for m in OBJECT.finditer(step)}
    if not vocab.get(task) or len(pool) < 40:
        for sg, n in _GLOBAL.items():
            if any(f"the {t}" in sg for t in things if len(t) > 3):
                pool[sg] = max(pool[sg], n)
    for sg in stats:
        pool.setdefault(sg, 0)
    keep = collections.defaultdict(list)
    for sg, n in pool.most_common():
        s = base_form(sg)
        if is_continue(sg) or sg.endswith(" again") or not one_motion(s) or len(s.split()) > 14:
            continue
        group = group_of(s)
        if group is None or s in keep[group] or len(keep[group]) >= PER_GROUP:
            continue
        keep[group].append(s)
    if not keep:
        return []
    out = ["", "More of System1's own wordings for this task's things, by motion (most trained first; pick the one "
           "that says what you see):", ""]
    for group, _ in GROUPS:
        if keep.get(group):
            out.append(f"- {group}: " + ", ".join(f"`{x}`" for x in keep[group]))
    out.append("- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)")
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--episodes", required=True, type=Path)
    ap.add_argument("--vocab", required=True, type=Path)
    ap.add_argument("--sequences", required=True, type=Path)
    ap.add_argument("--out", default=ROOT / "skills" / "robocasa_s1", type=Path)
    a = ap.parse_args()
    eps = read_episodes(a.episodes)
    vocab = json.loads(a.vocab.read_text())
    seqs = {t: v for t, v in json.loads(a.sequences.read_text()).items()}
    a.out.mkdir(parents=True, exist_ok=True)
    for task in P.HORIZON:
        (a.out / f"{task}.md").write_text(draft(task, eps.get(task), vocab, seqs))
    print(f"{len(P.HORIZON)} drafts in {a.out}")


if __name__ == "__main__":
    main()
