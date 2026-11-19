"""The previous System2 + System1 results (Qwen3-VL-4B System2 + progact270k System1, openpi's combine eval) per
task, for the turnview site's comparison table.

    python3 eval/s2s1_baseline.py --out sites/s2s1_baseline.json

The combine eval ran 30 RoboCasa target-split episodes per task (reset to the recorded episode's first state, the
official per-task horizon; a success after the horizon is demoted).  Per episode, only the run ``inst`` (49.2) is on
disk; ``inst-retry`` (53.7, the best) is a summary per task.  "first N" = the N lowest episode indices of a task.
These are other kitchens than HexaShell's pretrain50 seeds, so the comparison is not paired.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

EVAL = Path("/home/yinpeidai/openpi/eval_results")
RUN = "s1-progact270k_s2-qwen3vl-4b-full-ep3-17124-inst"
BEST = "s1-progact270k_s2-qwen3vl-4b-full-ep3-17124-inst-retry"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--first", type=int, default=10)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--reference", action="append", default=[], metavar="NAME=ATOMIC,COMP_SEEN,COMP_UNSEEN",
                    help="a reported result (percent per group) shown beside the others, e.g. the leaderboard's")
    a = ap.parse_args()
    ref = json.loads((EVAL / "combine_refined" / f"{RUN}.json").read_text())
    best = json.loads((EVAL / "combine_refined" / f"{BEST}.json").read_text())
    split = {t: v["split"] for t, v in json.loads((EVAL / "combine_results" / f"{RUN}.json").read_text())["per_task"].items()}
    demoted = {d["episode_id"] for d in ref.get("demoted") or []}
    per: dict[str, dict[int, dict]] = {}
    for f in sorted((EVAL / "combine" / RUN).glob("*/episode.json")):
        j = json.loads(f.read_text())
        task, _, ep = f.parent.name.split("__")
        per.setdefault(task, {})[int(ep.split("_")[1])] = {
            "success": bool(j.get("episode_success")) and j["episode_id"] not in demoted,
            "turns": j.get("n_turns"), "seconds": j.get("seconds")}
    tasks = {}
    for task, eps in sorted(per.items()):
        first = [eps[i] for i in sorted(eps)[: a.first]]
        r, b = ref["per_task"][task], best["per_task"][task]
        assert sum(e["success"] for e in eps.values()) == r["n_success_refined"], task
        tasks[task] = {"group": split[task],
                       "first": {"ok": sum(e["success"] for e in first), "n": len(first),
                                 "episodes": sorted(eps)[: a.first],
                                 "turns": round(sum(e["turns"] or 0 for e in first) / len(first), 1)},
                       "all": {"ok": r["n_success_refined"], "n": r["n"]},
                       "best_all": {"ok": b["n_success_refined"], "n": b["n"]}}
    out = {"run": RUN, "best": BEST, "first": a.first,
           "about": f"System2 (Qwen3-VL-4B) + System1 (progact270k), RoboCasa target-split episodes "
                    f"(not HexaShell's kitchens); first {a.first} = lowest episode indices of {RUN}",
           "overall": {"run": ref["overall"]["rate_refined"], "best": best["overall"]["rate_refined"]},
           "tasks": tasks, "references": []}
    for ref_ in a.reference:
        name, nums = ref_.rsplit("=", 1)
        g = dict(zip(("atomic_seen", "composite_seen", "composite_unseen"), map(float, nums.split(","))))
        out["references"].append({"name": name, "groups": g,
                                  "weighted": round((18 * g["atomic_seen"] + 16 * g["composite_seen"]
                                                     + 16 * g["composite_unseen"]) / 50, 1)})
    a.out.write_text(json.dumps(out, indent=1))
    print(a.out, len(tasks), "tasks")


if __name__ == "__main__":
    main()
