"""Frontier cost of HexaShell alone vs HexaShell + System1, on the episodes both runs finished (paired).

    python3 eval/paper_costs.py results/hexa6_alone results/hexa6_s1 [--price 8,0.4,40] [--json out.json]

Per arm, means per episode over the common (task, seed) pairs (episodes whose simulator failed are left out of both):
success (overall and per target set, sets weighted by tasks as HexaShell's score is), frontier API calls (model
replies), prompt / cached / output / reasoning tokens, the API cost at ``--price`` ($ per 1M uncached input, cached
input, output tokens; output includes reasoning), the episode's wall time and the frontier inference time (the replies'
own seconds), and System1's share of the control steps (scripts/s1_steps.py, as for the paper's 71.4%).
"""

from __future__ import annotations

import argparse
import collections
import json
import statistics as S
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from hexashell.benches.robocasa import protocol as P  # noqa: E402

SETS = {t: s for s, ts in P.TASKS.items() for t, _ in ts}


def episode(rec: Path) -> dict | None:
    r = json.loads((rec / "result.json").read_text())
    if r.get("errors"):
        return None
    replies, model_s = 0, 0.0
    for line in open(rec / "events.jsonl"):
        e = json.loads(line)
        if e.get("kind") == "reply":
            replies += 1
            model_s += float(e.get("seconds") or 0)
    t = r.get("tokens") or {}
    out = {"task": r["task"], "seed": int(r["seed"]), "success": float(bool(r.get("success"))), "calls": replies,
           "prompt": int(t.get("prompt") or 0), "cached": int(t.get("cached") or 0), "output": int(t.get("completion") or 0),
           "reasoning": int(t.get("reasoning") or 0), "wall_s": float(r.get("seconds") or 0), "model_s": model_s,
           "steps": int(r.get("step") or 0), "s1_calls": int((r.get("robot_calls") or {}).get("s1") or 0), "s1_share": 0.0}
    if (r.get("settings") or {}).get("s1") not in (None, "off"):
        import s1_steps

        summary, _ = s1_steps.episode_steps(rec)
        out["s1_share"] = summary["s1_steps"] / max(1, summary["labelled_steps"])
        out["s1_steps"], out["labelled_steps"] = summary["s1_steps"], summary["labelled_steps"]
    return out


def load(run: Path) -> dict:
    """{(task, seed): episode} - the last finished record of each pair (a retried episode keeps its good try)."""
    eps = {}
    for rec in sorted(p.parent for p in run.glob("*/result.json")):
        try:
            e = episode(rec)
        except (OSError, ValueError, KeyError):
            continue
        if e is not None:
            eps[(e["task"], e["seed"])] = e
    return eps


def summarize(eps: list[dict], price: tuple[float, float, float]) -> dict:
    by_task = collections.defaultdict(list)
    for e in eps:
        by_task[e["task"]].append(e)
    keys = ("success", "calls", "prompt", "cached", "output", "reasoning", "wall_s", "model_s", "steps", "s1_calls")
    out = {k: S.mean(e[k] for e in eps) for k in keys}
    groups = collections.defaultdict(list)
    for t, v in by_task.items():
        groups[SETS[t]].append(S.mean(e["success"] for e in v))
    out["success_by_set"] = {g: S.mean(v) for g, v in sorted(groups.items())}
    out["success_score"] = S.mean(S.mean(e["success"] for e in v) for v in by_task.values())  # task-weighted
    s1 = [e for e in eps if "labelled_steps" in e]
    out["s1_step_share"] = (sum(e["s1_steps"] for e in s1) / max(1, sum(e["labelled_steps"] for e in s1))) if s1 else 0.0
    out["wall_s_median"] = S.median(e["wall_s"] for e in eps)
    pin, pcached, pout = price
    out["usd"] = ((out["prompt"] - out["cached"]) * pin + out["cached"] * pcached + out["output"] * pout) / 1e6
    out["episodes"], out["tasks"] = len(eps), len(by_task)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("alone", type=Path)
    ap.add_argument("with_s1", type=Path)
    ap.add_argument("--price", default="8,0.4,40", help="$ per 1M: uncached input, cached input, output")
    ap.add_argument("--json", type=Path)
    args = ap.parse_args()
    price = tuple(float(x) for x in args.price.split(","))
    a, b = load(args.alone), load(args.with_s1)
    common = sorted(set(a) & set(b))
    res = {"common_episodes": len(common), "price_per_1M": price,
           "alone": summarize([a[k] for k in common], price), "with_s1": summarize([b[k] for k in common], price)}
    A, B = res["alone"], res["with_s1"]
    rows = [("success (task-weighted)", "success_score", "{:.1%}"), ("frontier API calls / ep", "calls", "{:.1f}"),
            ("prompt tokens / ep", "prompt", "{:,.0f}"), ("output tokens / ep", "output", "{:,.0f}"),
            ("reasoning tokens / ep", "reasoning", "{:,.0f}"), ("API cost / ep ($)", "usd", "{:.3f}"),
            ("frontier inference s / ep", "model_s", "{:.0f}"), ("wall time s / ep", "wall_s", "{:.0f}"),
            ("control steps / ep", "steps", "{:.0f}"), ("S1 share of control steps", "s1_step_share", "{:.1%}")]
    print(f"{len(common)} episodes finished by both ({A['tasks']} tasks); price {price} $/1M")
    print(f"{'':28s}{'HexaShell':>14s}{'HexaShell + S1':>16s}{'change':>10s}")
    for name, k, fmt in rows:
        ch = "" if not A[k] else f"{B[k] / A[k] - 1:+.0%}"
        print(f"{name:28s}{fmt.format(A[k]):>14s}{fmt.format(B[k]):>16s}{ch:>10s}")
    for g in A["success_by_set"]:
        print(f"  success {g:20s}{A['success_by_set'][g]:>12.1%}{B['success_by_set'].get(g, 0):>16.1%}")
    if args.json:
        args.json.write_text(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
