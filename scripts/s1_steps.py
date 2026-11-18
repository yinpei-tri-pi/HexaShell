"""Per-step outcomes of RoboCasa episodes run with subgoal labels (s1 on, or subgoal_labels on).

    python3 scripts/s1_steps.py results/RUN [results/OTHER ...] [--out steps.jsonl] [--task T]

One row per step of each episode: a step is the span between two label changes (subgoal events), with who
moved (``s1`` = one robot.s1 call, ``agent`` = the model's own calls), its subgoal and that subgoal without its
retry wording (``base``), the control steps it took, the model's replies and tokens spent in it, and what came
next:

- ``next``: 'moved_on' (a different step followed: the model took it as done), 'continued' ('continue to'
  the same step), 'retried' ('... again'), 'taken_over' (the same step by the other mover), 'task_done' (the
  episode succeeded during it), 'ended' (the episode ended in it without success).

Printed: per episode (arm, success, steps, replies, tokens, the share of steps System1 moved) and per task and
step (by mover: tries, how they ended, mean steps and replies), the input of the analysis of when to use
System1.  The arm is read from the record: 's1=first', 's1=guide' or 'harness' (labels only).
"""

from __future__ import annotations

import argparse
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from hexashell.benches.robocasa import s1 as S1  # noqa: E402


def _jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    out = []
    for line in path.read_text().splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            pass
    return out


def arm_of(result: dict) -> str:
    s = (result.get("settings") or {})
    mode = str(s.get("s1") or (result.get("card") or {}).get("s1") or "off").lower()
    if mode not in ("", "off"):
        return f"s1={mode}"
    return "harness" if s.get("subgoal_labels") else "plain"


def episode_steps(folder: Path) -> tuple[dict, list[dict]]:
    result = json.loads((folder / "result.json").read_text())
    events = _jsonl(folder / "events.jsonl")
    labels = [e for e in events if e.get("kind") == "subgoal"]
    replies = [e for e in events if e.get("kind") == "reply"]
    s1_runs = [e for e in events if e.get("kind") == "s1"]
    end_step = int(result.get("step") or 0)
    success = bool(result.get("success"))
    ep = {"episode": folder.name, "task": result.get("task"), "seed": result.get("seed"), "arm": arm_of(result),
          "success": success, "steps": end_step, "step_limit": result.get("step_limit"),
          "replies": len(replies), "tokens": result.get("tokens") or {}, "end": result.get("end")}
    rows = []
    s1_iter = iter(s1_runs)
    for i, ev in enumerate(labels):
        nxt = labels[i + 1] if i + 1 < len(labels) else None
        start = int(ev.get("step") or 0)
        stop = int(nxt.get("step") or 0) if nxt else end_step
        t0, t1 = float(ev.get("t", 0.0)), float(nxt.get("t", 1e18)) if nxt else 1e18
        spent = [r for r in replies if t0 <= float(r.get("t", 0.0)) < t1]
        text = str(ev.get("text") or "")
        base = S1.base_step(text)
        kind = "continue" if text.startswith("continue to ") else ("again" if text.endswith(" again") else "first")
        row = {"episode": folder.name, "task": ep["task"], "seed": ep["seed"], "arm": ep["arm"], "index": i,
               "subgoal": text, "base": base, "kind": kind, "by": ev.get("by") or "agent", "start": start,
               "steps": max(0, stop - start), "replies": len(spent),
               "prompt_tokens": sum(int((r.get("usage") or {}).get("prompt") or 0) for r in spent),
               "control": S1.is_control_step(base)}
        if row["by"] == "s1":
            run = next(s1_iter, None)
            if run is not None:
                row["s1"] = {k: run.get(k) for k in ("stop", "steps", "progress", "est_length", "budget", "holding",
                                                     "error")}
        if nxt is None:
            row["next"] = "task_done" if success else "ended"
        else:
            nbase = S1.base_step(str(nxt.get("text") or ""))
            ntext = str(nxt.get("text") or "")
            if nbase != base:
                row["next"] = "moved_on"
            elif ntext.startswith("continue to "):
                row["next"] = "continued"
            elif ntext.endswith(" again"):
                row["next"] = "retried"
            elif (nxt.get("by") or "agent") != row["by"]:
                row["next"] = "taken_over"
            else:
                row["next"] = "moved_on"  # the same words again by the same mover: a new try of it
        if success and nxt is not None and start <= end_step <= stop:
            row["next"] = "task_done"
        rows.append(row)
    ep["s1_steps"] = sum(r["steps"] for r in rows if r["by"] == "s1")
    ep["labelled_steps"] = sum(r["steps"] for r in rows)
    return ep, rows


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("dirs", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, default=None, help="write the rows (jsonl)")
    ap.add_argument("--task", default=None)
    a = ap.parse_args()
    episodes, rows = [], []
    for d in a.dirs:
        for folder in sorted(p for p in d.iterdir() if (p / "result.json").exists()):
            ep, rs = episode_steps(folder)
            if a.task and ep["task"] != a.task:
                continue
            episodes.append(ep)
            rows += rs
    if a.out:
        a.out.write_text("".join(json.dumps(r) + "\n" for r in rows))
    print("episodes (arm, success, steps, replies, prompt tokens, System1's share of the steps):")
    by_task = collections.defaultdict(list)
    for ep in episodes:
        by_task[(ep["task"], ep["arm"])].append(ep)
    for (task, arm), eps in sorted(by_task.items()):
        ok = sum(e["success"] for e in eps)
        steps = sum(e["steps"] for e in eps) / len(eps)
        replies = sum(e["replies"] for e in eps) / len(eps)
        tokens = sum(int(e["tokens"].get("prompt") or 0) for e in eps) / len(eps)
        share = sum(e["s1_steps"] for e in eps) / max(1, sum(e["labelled_steps"] for e in eps))
        print(f"  {task:28s} {arm:10s} {ok}/{len(eps)}  steps {steps:6.0f}  replies {replies:5.1f}  "
              f"prompt {tokens / 1000:6.0f}k  s1 {share:4.0%}")
    print("\nsteps (task / step / mover: tries; moved_on continued retried taken_over task_done ended; mean steps, "
          "replies):")
    groups = collections.defaultdict(list)
    for r in rows:
        groups[(r["task"], r["base"], r["by"])].append(r)
    for (task, base, by), rs in sorted(groups.items(), key=lambda kv: (kv[0][0], -len(kv[1]))):
        c = collections.Counter(r["next"] for r in rs)
        print(f"  {task:24s} {by:5s} {len(rs):3d}  {c['moved_on']:2d} {c['continued']:2d} {c['retried']:2d} "
              f"{c['taken_over']:2d} {c['task_done']:2d} {c['ended']:2d}  "
              f"{sum(r['steps'] for r in rs) / len(rs):5.0f} {sum(r['replies'] for r in rs) / len(rs):4.1f}  {base}")


if __name__ == "__main__":
    main()
