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


#: a step's System1 tries in our own rounds replace the System2-era numbers once there are this many
ROUND_MIN = 3


def pattern(step: str) -> str:
    """The step with the thing it moves left open ('carry the ladle to the cabinet' -> 'carry X to the cabinet'):
    pick-and-place tasks change the thing from one episode to the next."""
    thing = S1._thing(step)
    return step.replace(thing, "X", 1) if thing != "it" else step


def read_rounds(paths) -> dict:
    """task -> base step -> [ok, fail, ok_after_retry] of System1's first tries in our rounds (rows of
    scripts/s1_steps.py --out): ok when the model moved on or the task finished; ok_after_retry when it did not, but
    the System1 retry right after it ('continue to' / 'again') did; fail otherwise.  Tries cut short by a model-set
    step cap are left out (they say nothing of System1)."""
    out = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0, 0]))
    for path in paths:
        rows = [json.loads(line) for line in Path(path).read_text().splitlines()]
        by_ep = collections.defaultdict(list)
        for r in rows:
            by_ep[r["episode"]].append(r)
        for ep_rows in by_ep.values():
            ep_rows.sort(key=lambda r: r["index"])
            for i, r in enumerate(ep_rows):
                if r.get("by") != "s1" or r.get("kind") != "first":
                    continue
                s1 = r.get("s1") or {}
                if s1.get("stop") == "budget" and s1.get("budget") and s1.get("est_length") \
                        and s1["budget"] < 2 * s1["est_length"]:
                    continue
                nxt = ep_rows[i + 1] if i + 1 < len(ep_rows) else None
                if r.get("next") in ("moved_on", "task_done"):
                    k = 0
                elif r.get("next") in ("continued", "retried") and nxt and nxt.get("by") == "s1" \
                        and nxt.get("base") == r["base"] and nxt.get("next") in ("moved_on", "task_done"):
                    k = 2
                else:
                    k = 1
                out[r["task"]][r["base"]][k] += 1
                out[r["task"]]["~" + pattern(r["base"])][k] += 1
    return out


def merged(stats, rounds) -> dict:
    """The step numbers to judge by, (ok, fail, ok_after_retry): our rounds' where they have ROUND_MIN tries, else
    the System2-era ones (no retry count)."""
    out = {k: (v[0], v[1], 0) for k, v in stats.items()}
    for step, (ok, fail, retry_ok) in rounds.items():
        if ok + fail + retry_ok >= ROUND_MIN:
            out[step] = (ok, fail, retry_ok)
    return out


def step_stats(step: str, stats) -> tuple[int, int, int]:
    """The numbers of a step: its own, else those of its pattern (the thing left open) from our rounds."""
    own = tuple(stats.get(step, (0, 0, 0))) + (0,)
    if sum(own[:3]) >= ROUND_MIN:
        return own[:3]
    pat = stats.get("~" + pattern(step))
    return tuple(pat)[:3] if pat and sum(pat) >= ROUND_MIN else own[:3]


def mark(step: str, stats) -> tuple[str, str]:
    if step.startswith(("wait", "hold still")):  # nothing to move: robot.wait does it, and can be checked between
        return "YOU", "a wait"
    ok, fail, retry_ok = step_stats(step, stats)
    n = ok + fail + retry_ok
    rate = ok / n if n else None
    if S1.is_control_step(step):  # which knob / button System1 cannot tell: one try at most, checked by eye
        if n >= MIN_N and rate < CONTROL_HOPELESS:
            return "YOU", f"System1 {ok} of {n}"
        return "S1-ONCE", (f"System1 {ok} of {n}" if n else "not seen in our runs")
    precise = bool(PRECISE.search(step)) and not step.startswith(("reach", "retract", "go ", "search", "move"))
    if n >= min(MIN_N, ROUND_MIN):
        if rate >= RELIABLE:
            return "S1", f"{ok} of {n}"
        if (ok + retry_ok) / n >= RELIABLE and retry_ok:
            return "S1-RETRY", f"{ok} of {n} at once, {ok + retry_ok} with one retry"
        if n >= MIN_N and rate >= MOSTLY and not precise:
            return "S1-CHECK", f"{ok} of {n}"
        if n >= MIN_N or n >= ROUND_MIN and (ok + retry_ok) / n < MOSTLY:
            return "YOU", f"System1 {ok} of {n}" + (f", {ok + retry_ok} with one retry" if retry_ok else "")
    return ("YOU", "precise contact") if precise else ("S1", "few tries seen" if n else "not seen in our runs")


WHO = {"S1": "System1", "S1-RETRY": "System1, often needs one `continue to`", "S1-CHECK": "System1, check closely",
       "S1-ONCE": "System1 once, then you", "YOU": "you"}


def _thing(step: str) -> str:
    return S1._thing(step)


def _dest(step: str) -> tuple[str, str] | None:
    """(preposition, place) at the end of a step: ('under', 'the coffee machine dispenser')."""
    m = re.search(r"\b(to|into|onto|on|under|inside|in|over|beside|next to) (the [a-z\- ]+)$", step)
    return (m.group(1), m.group(2)) if m else None


def _where(dest, held: bool) -> str:
    prep, place = dest
    if prep in ("into", "in", "inside"):
        return f"inside {place}"
    if prep == "under":
        return f"under {place}"
    if prep in ("beside", "next to"):
        return f"beside {place}"
    return f"above {place}" if held else f"on {place}"


def check_of(step: str) -> str:
    """What to see after the step, from its motion."""
    verb = step.split()[0]
    thing, dest = _thing(step), _dest(step)
    if verb in ("wait", "hold"):
        return "what you wait for happened (look between `robot.wait(n)` calls of 50-100 steps)"
    if S1.is_control_step(step):
        if verb == "reach":
            return f"the hand is at {thing}, the one the task names - not a neighbouring one"
        if verb == "grasp":
            return f"the fingers are on {thing}, the one the task names"
        return "the one the task names changed: the pointer turned, the light or display changed, or water runs"
    if verb in ("reach", "move"):
        return f"the open hand is just at {thing}, not touching or pushing it"
    if verb == "grasp":
        return f"the fingers are closed around {thing} (`state().holding`, the wrist picture)"
    if verb in ("pull", "open", "slide"):
        return f"{thing} is open wide" if re.search(r"\bopen\b", step) else f"{thing} came out"
    if verb in ("push", "close", "shut"):
        return f"{thing} is fully shut, no gap" if re.search(r"\b(closed|shut)\b", step) else f"{thing} moved in"
    if verb == "lift":
        return f"{thing} is clear of what it stood on, still in the fingers"
    if verb in ("carry", "bring"):
        # System1 carries to near the place; its next step (lower ...) does the last bit of lining up
        place = f" and near {dest[1]}" if dest else ""
        return f"{thing} is still held{place} - not yet in place: the next step puts it there"
    if verb == "lower":
        return f"{thing} is down {_where(dest, False)}, still in the fingers" if dest else f"{thing} is down"
    if verb in ("release", "drop"):
        return f"the fingers are open and {thing} stayed where it was set"
    if verb in ("retract", "back"):
        return "the hand is clear of the fixture, nothing came with it"
    if verb in ("go", "search", "navigate"):
        return f"{thing} is ahead of the base, in view of the cameras"
    return "it did what the words say"


def draft(task: str, ep, vocab, seqs, rounds=None) -> tuple[str, dict]:
    """(the task's System1 notes for the model, the numbers behind them for us)."""
    rounds = rounds or {}
    stats = merged(ep["steps"] if ep else {}, rounds)
    if ep and ep["seqs"]:
        seq, source = list(ep["seqs"].most_common(1)[0][0]), "our runs: the order that worked most often"
    elif seqs.get(task):
        seq = [base_form(s) for s in seqs[task][0]["sequence"] if not is_continue(base_form(s))]
        source = "System1's training: the most common order"
    elif ep and ep["all_seqs"]:
        seq, source = list(ep["all_seqs"].most_common(1)[0][0]), "our runs: the steps tried most often (none succeeded)"
    else:
        seq, source = [], ""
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
    record = {"task": task, "order_from": source, "trained_on_task": bool(vocab.get(task)),
              "episodes": None if not ep else {"n": ep["n"], "success": ep["ok"]}, "steps": []}
    lines = []
    if not vocab.get(task):
        lines += ["System1 has not done this task as a whole; it knows each of its steps from other tasks.", ""]
    marks = []
    rows = []
    for step in seq:
        m, why = mark(step, stats)
        if step in came_from and sum(step_stats(step, stats)) < ROUND_MIN:
            m, why = mark(came_from[step], stats)
            why = f"as part of '{came_from[step]}': {why}"
        cont = ep["cont"].get(step, (0, 0)) if ep else (0, 0)
        again = ep["again"].get(step, (0, 0)) if ep else (0, 0)
        marks.append(m)
        rows.append((step, m))
        record["steps"].append({"step": step, "who": m, "why": why, "continue": list(cont), "again": list(again),
                                "rounds": list(rounds.get(step, (0, 0, 0))),
                                "rounds_pattern": list(rounds.get("~" + pattern(step), (0, 0, 0)))})
    if rows:
        lines += ["Steps, in System1's words. Do them in this order, adapting the words to what you see (which",
                  "door, which side); \"you\" means with your own calls. `est_len` options: how long System1 took",
                  "for the step in its training, the three most probable lengths (control steps) with how often - pass",
                  "one as `robot.s1(est_len=...)`, a larger one when the hand or base has far to go, a smaller one when",
                  "the thing is close.", "",
                  "| # | step | who | est_len options | check after it |", "|---|---|---|---|---|"]
        for i, (step, m) in enumerate(rows, 1):
            opts = S1.options_text(S1.est_options(step)[0]) if m != "YOU" else ""
            lines.append(f"| {i} | `{step}` | {WHO[m]} | {opts} | {check_of(step)} |")
        # what to do when a step goes wrong, per kind of step this task has
        wrong = []
        for (step, m), rec in zip(rows, record["steps"]):
            if m == "YOU":
                continue
            verb = step.split()[0]
            c_ok, c_fail = rec["continue"]
            if verb == "push" and re.search(r"\b(closed|shut)$", step):
                # System1 learned a finishing press for a door it left ajar; one try of it, then by hand
                wrong.append(f"`{step}` left a gap (the door not latched): one System1 try with "
                             f"`press {_thing(step)} firmly closed`, then finish it yourself")
                continue
            if m == "S1-ONCE":
                wrong.append(f"`{step}` went to the wrong one or did not take: do it yourself, no retry with System1")
            elif verb == "grasp":
                wrong.append(f"`{step}` missed or slipped: open the fingers, then `{S1.again_step(step)}`")
            elif c_ok + c_fail >= MIN_N and c_ok / (c_ok + c_fail) < 0.3:
                wrong.append(f"`{step}` stopped partway: finish it yourself (System1 seldom finishes it from there)")
            elif verb in ("reach", "pull", "push", "carry", "lower", "go", "search", "lift"):
                wrong.append(f"`{step}` stopped partway: `{S1.continue_step(step)}`")
        seen, uniq = set(), []
        for w in wrong:
            key = w.split("`")[1].split()[0] + w.split(":")[1][:12]
            if key not in seen:
                seen.add(key)
                uniq.append(w)
        if uniq:
            lines += ["", "If a step goes wrong:", ""] + [f"- {w}" for w in uniq[:8]]
        lines += ["- a step still wrong after one retry: do it yourself, then give System1 the next step"]
        first = next((j for j, m in enumerate(marks) if m != "YOU"), None)
        if first is not None:
            prev = seq[first - 1] if first > 0 else None
            judge = "subgoal_complete" if prev else "task_begin"
            lines += ["", f"A System1 turn (step {first + 1}):", "", "```json",
                      json.dumps({"thought": ("<what the last step did>; " if prev else "") +
                                  f"next, {seq[first]}, by System1: <why System1; how far it has to go>",
                                  "judge": judge, "subgoal": seq[first],
                                  "code": f"print(robot.s1(est_len={S1.est_options(seq[first])[0][0][0]}))"
                                          "\nprint(robot.state())\nrobot.look()"}), "```"]
    lines += wordings(task, seq, vocab, stats)
    return "\n".join(lines) + "\n", record


#: how a step's first word groups it, in the order the groups are listed
GROUPS = (("reach", ("reach", "move")), ("grasp", ("grasp", "pick", "hook")), ("pull", ("pull", "open", "slide")),
          ("push", ("push", "close", "shut")), ("lift", ("lift", "raise")), ("carry", ("carry", "bring")),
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


PER_GROUP = 5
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
    out = ["", "Other wordings System1 knows for this task's things (pick the one that says what you see; in brackets "
           "its est_len options, most probable first):", ""]
    for group, _ in GROUPS:
        if keep.get(group):
            out.append(f"- {group}: " + ", ".join(
                f"`{x}` ({'/'.join(str(v) for v, _ in S1.est_options(x)[0])})" for x in keep[group]))
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--episodes", required=True, type=Path)
    ap.add_argument("--vocab", required=True, type=Path)
    ap.add_argument("--sequences", required=True, type=Path)
    ap.add_argument("--out", default=ROOT / "skills" / "robocasa_s1", type=Path)
    ap.add_argument("--rounds", nargs="*", default=[], type=Path,
                    help="per-step rows of our own rounds (scripts/s1_steps.py --out): they override the System2-era "
                         "numbers for steps with enough System1 tries")
    a = ap.parse_args()
    eps = read_episodes(a.episodes)
    rounds = read_rounds(a.rounds)
    vocab = json.loads(a.vocab.read_text())
    seqs = {t: v for t, v in json.loads(a.sequences.read_text()).items()}
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "stats").mkdir(exist_ok=True)
    for task in P.HORIZON:
        text, record = draft(task, eps.get(task), vocab, seqs, rounds.get(task))
        (a.out / f"{task}.md").write_text(text)
        (a.out / "stats" / f"{task}.json").write_text(json.dumps(record, indent=1) + "\n")
    print(f"{len(P.HORIZON)} drafts in {a.out}")


if __name__ == "__main__":
    main()
