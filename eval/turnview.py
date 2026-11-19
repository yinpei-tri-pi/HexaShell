"""A website of HexaShell + System1 episodes in the turn format: for every turn, what Astra received (the previous
turn's result and the pictures it was shown; the task card on turn 1) and what it output (the JSON of its python
call: thought, judge, subgoal, code), who executed the step (System1 or the harness), and the video of it.

    .venvs/policy/bin/python eval/turnview.py --results /home/yinpeidai/HexaShell-s1/results [--port 8097]
    # then open http://127.0.0.1:8097/  (over SSH: ssh -L 8097:127.0.0.1:8097 <host>)

Only episodes recorded in the turn format are listed.  Input and output come from transcript.json, so they are
what the model saw and sent.  The video and the overlay (the harness's targets and measured things, projected
with the recorded camera poses) are made as in eval/s1view.py.
"""

from __future__ import annotations

import argparse
import glob
import json
import re
import sys
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "eval"))

import numpy as np  # noqa: E402

import s1view as V  # noqa: E402  (video, overlay, executors)

NAME = re.compile(r"^[A-Za-z0-9_.\-]+$")
PIC = re.compile(r"\[picture (\d+): ([^\]]*)\]")


def is_turn_format(ep: Path) -> bool:
    return any("judge" in c for c in V._jsonl(ep / "cells.jsonl"))


#: Astra's API prices in dollars per 1M tokens (OpenAI standard tier, read 2026-11-19 from
#: developers.openai.com/api/docs/pricing): input, cached input, output; requests over LONG prompt tokens pay the
#: long-context row.  Output includes the reasoning tokens.  No cache-write charge (no extended cache retention set).
PRICES = {"gpt-6.2-astra": {"short": (8.00, 0.40, 40.00), "long": (16.00, 0.80, 60.00)}}
LONG = 272_000
_api_cache: dict[str, tuple[float, dict]] = {}


def _price(model: str, u: dict) -> float | None:
    p = PRICES.get(model)
    if p is None:
        return None
    prompt, cached, out = int(u.get("prompt") or 0), int(u.get("cached") or 0), int(u.get("completion") or 0)
    inp, cin, o = p["long" if prompt > LONG else "short"]
    return ((prompt - cached) * inp + cached * cin + out * o) / 1e6


def api_use(ep: Path, r: dict) -> dict:
    """Astra's cost (dollars, priced per request) and API latency (seconds per successful request, and the time
    to the first streamed token), and System1's latency (seconds per query, one action chunk, the round trip from
    the client) from events.jsonl; the cost from result.json's tokens if there are no events."""
    f = ep / "events.jsonl"
    key, mt = str(f), (f.stat().st_mtime if f.exists() else 0.0)
    if key in _api_cache and _api_cache[key][0] == mt:
        return _api_cache[key][1]
    model = (r.get("settings") or {}).get("model", "")
    cost, calls, secs, first, nfirst, fails = 0.0, 0, 0.0, 0.0, 0, 0
    s1q, s1s = 0, 0.0
    for e in V._jsonl(f) if f.exists() else []:
        if e.get("kind") == "s1":  # one System1 step: its queries (one action chunk each) and their round trips
            s1q += int(e.get("queries") or 0)
            s1s += float(e.get("infer_s") or 0)
            continue
        if e.get("kind") != "request":
            continue
        if e.get("status") != 200:
            fails += 1
            continue
        calls += 1
        secs += float(e.get("seconds") or 0)
        if e.get("first_s") is not None:
            first += float(e["first_s"])
            nfirst += 1
        c = _price(e.get("model") or model, e.get("usage") or {})
        cost = cost + c if c is not None and cost is not None else None
    if not calls:
        cost = _price(model, r.get("tokens") or {})
    out = {"cost": round(cost, 4) if cost is not None else None, "api_calls": calls, "api_seconds": round(secs, 2),
           "api_first_s": round(first, 2), "api_first_n": nfirst, "api_failed": fails,
           "s1_queries": s1q, "s1_infer_s": round(s1s, 3)}
    _api_cache[key] = (mt, out)
    return out


def episodes(results: Path) -> list[dict]:
    out = []
    for run in sorted(p for p in results.iterdir() if p.is_dir()):
        for ep in sorted(p for p in run.iterdir() if (p / "result.json").exists() and (p / "transcript.json").exists()):
            if not is_turn_format(ep):
                continue
            r = json.loads((ep / "result.json").read_text())
            cells = V._jsonl(ep / "cells.jsonl")
            s1 = sum(1 for c in cells if "s1" in [k.get("name") for k in c.get("calls") or []])
            moving = [c for c in cells if c.get("step_after") is not None and c.get("step_before") is not None
                      and c["step_after"] != c["step_before"]]
            s1_moving = [c for c in moving if "s1" in [k.get("name") for k in c.get("calls") or []]]
            out.append({"run": run.name, "episode": ep.name, "task": r.get("task"), "seed": r.get("seed"),
                        "group": r.get("task_set"), "end": r.get("end"), "t": ep.name.rsplit("-", 1)[-1],
                        "success": bool(r.get("success")), "steps": r.get("step"), "step_limit": r.get("step_limit"),
                        "turns": r.get("turns"), "prompt_tokens": int((r.get("tokens") or {}).get("prompt") or 0),
                        "s1_turns": s1, "all_turns": len(cells), "moving_turns": len(moving),
                        "s1_moving_turns": len(s1_moving),
                        "moved_steps": sum(c["step_after"] - c["step_before"] for c in moving),
                        "s1_steps": sum(c["step_after"] - c["step_before"] for c in s1_moving),
                        **api_use(ep, r)})
    return out


def _text_and_pictures(content) -> tuple[str, list[dict]]:
    """A message's text and the pictures it named ([picture N: caption]); removed pictures are left out."""
    if isinstance(content, str):
        parts = [content]
    else:
        parts = [p.get("text", "") for p in content or [] if isinstance(p, dict) and p.get("type") == "text"]
    text, pics = [], []
    for t in parts:
        if "removed to keep the conversation small" in t:
            continue
        m = PIC.fullmatch(t.strip())
        if m:
            pics.append({"n": int(m.group(1)), "caption": m.group(2)})
        else:
            text.append(t)
    return "\n".join(text).strip(), pics


def episode(results: Path, run: str, name: str) -> dict:
    ep = results / run / name
    r = json.loads((ep / "result.json").read_text())
    msgs = json.loads((ep / "transcript.json").read_text())
    cells = V.turns_of(ep)
    # the task card: the first user message
    card_text, card_pics = _text_and_pictures(msgs[1]["content"]) if len(msgs) > 1 else ("", [])
    turns = []
    pending_input = {"text": card_text, "pictures": card_pics, "kind": "task card"}
    python_i = 0
    i = 2
    while i < len(msgs):
        m = msgs[i]
        if m["role"] != "assistant" or not m.get("tool_calls"):
            i += 1
            continue
        # the replies to this assistant message: its tool results, then the pictures message(s)
        results_by_id = {}
        j = i + 1
        pics, extra = [], []
        while j < len(msgs) and msgs[j]["role"] != "assistant":
            if msgs[j]["role"] == "tool":
                results_by_id[msgs[j].get("tool_call_id")] = msgs[j].get("content") or ""
            elif msgs[j]["role"] == "user":
                t, p = _text_and_pictures(msgs[j]["content"])
                pics += p
                if t:
                    extra.append(t)
            j += 1
        for call in m["tool_calls"]:
            fn = call.get("function") or {}
            try:
                args = json.loads(fn.get("arguments") or "{}")
            except ValueError:
                args = {"raw": fn.get("arguments")}
            cell = None
            if fn.get("name") == "python" and python_i < len(cells):
                cell = cells[python_i]
                python_i += 1
            result = results_by_id.get(call.get("id"), "")
            turns.append({"n": len(turns) + 1, "tool": fn.get("name"), "input": pending_input, "output": args,
                          "result": result,
                          "executed_by": (cell or {}).get("executed_by") or [], "moved": bool((cell or {}).get("moved")),
                          "refused": bool((cell or {}).get("refused")),
                          "step_before": (cell or {}).get("step_before"), "step_after": (cell or {}).get("step_after"),
                          "prompt_tokens": (cell or {}).get("prompt_tokens")})
            pending_input = {"text": result, "pictures": [], "kind": "result of the previous turn"}
        if turns:
            turns[-1]["pictures_after"] = pics
            pending_input = {"text": turns[-1]["result"] + ("\n" + "\n".join(extra) if extra else ""),
                             "pictures": pics, "kind": "result of the previous turn"}
        i = j
    # each turn's input pictures are the ones its previous turn asked for
    for k in range(1, len(turns)):
        turns[k]["input"]["pictures"] = turns[k - 1].get("pictures_after", [])
    curve, execs = execution(ep, cells)
    for t in turns:
        if t["tool"] == "python":
            k = sum(1 for u in turns[:t["n"]] if u["tool"] == "python") - 1
            t["exec"] = execs[k] if 0 <= k < len(execs) else {}
            t["exec"]["notes"] = s1_notes(t["result"]) if t["exec"].get("s1") else []
    tok = r.get("tokens") or {}
    return {"curve": curve, "task": r.get("task"), "seed": r.get("seed"), "run": run, "success": bool(r.get("success")),
            "steps": r.get("step"), "step_limit": r.get("step_limit"), "instruction": r.get("instruction"),
            "end": r.get("end"), "finish": r.get("finish"), "tokens": tok,
            "model": (r.get("settings") or {}).get("model"), "turns": turns}


def s1_notes(result: str) -> list[str]:
    """The notes under the S1Run line of a turn's result."""
    out, on = [], False
    for line in (result or "").splitlines():
        if line.startswith("S1 '"):
            on = True
            continue
        if on and line.startswith("  note:"):
            out.append(line[len("  note:"):].strip())
        elif on:
            on = False
    return out


def _motion(e: dict) -> str | None:
    """One line on a harness motion event: what it was asked and how it went."""
    kind, res = e.get("kind"), e.get("result") or {}
    xyz = lambda v: "(" + ", ".join(f"{float(x):.2f}" for x in v) + ")" if v is not None else ""  # noqa: E731
    how = ("BLOCKED" if res.get("blocked") else ("reached" if res.get("reached") else
           ("short of target" if res.get("moved") else "not executed")))
    st = f", {res.get('steps')} steps" if res.get("steps") is not None else ""
    if kind == "goto":
        if e.get("dry_run"):
            return f"goto {xyz(e.get('target'))} dry run: {'reachable' if (res.get('reach') or {}).get('ok') else 'not reachable'}"
        return f"goto {xyz(e.get('target'))}" + (f" grip {e['grip']}" if e.get("grip") is not None else "") + f" → {how}{st}"
    if kind in ("arc", "push_arc"):
        return f"{kind} {e.get('angle')}° about {xyz(e.get('center'))} → {res.get('stop') or how}{st}"
    if kind == "drive":
        t = e.get("target") or [0, 0, 0]
        return f"drive to ({float(t[0]):.2f}, {float(t[1]):.2f}) heading {np.degrees(float(t[2])):.0f}° → {how}{st}"
    if kind == "gripper":
        w = res.get("width")
        return f"gripper {e.get('opening')} → fingers {100 * float(w):.1f} cm apart{st}" if w is not None else f"gripper {e.get('opening')}"
    if kind in ("home", "wait", "rim_pick"):
        return f"{kind}{st}"
    return None


def execution(ep: Path, cells: list[dict]) -> tuple[list, list[dict]]:
    """System1's predicted progress at every step it executed ([[step, progress, segment], ...]) and, per cell,
    what executed it: System1 (its run: stop, steps, progress, budget, and its curve) and the harness's motions."""
    events = V._jsonl(ep / "events.jsonl")
    curve, segs, cur = [], [], None
    for e in events:
        k = e.get("kind")
        if k == "subgoal" and e.get("by") == "s1":
            cur = {"start": int(e.get("step") or 0), "queries": [], "t": float(e.get("t", 0.0))}
        elif k == "s1_query" and cur is not None:
            cur["queries"].append(e)
        elif k == "s1" and cur is not None:
            n = int(e.get("steps") or 0)
            pts = []
            qs = cur["queries"]
            for qi, q in enumerate(qs):
                off = int(q.get("executed") or 0)
                upto = int(qs[qi + 1].get("executed") or 0) if qi + 1 < len(qs) else n
                for i, p in enumerate(q.get("progress") or []):
                    if off + i >= upto:
                        break
                    pts.append([cur["start"] + off + i, float(p)])
            seg = {"t0": cur["t"], "t1": float(e.get("t", 0.0)), "subgoal": e.get("subgoal"), "stop": e.get("stop"),
                   "steps": n, "progress": e.get("progress"), "est_length": e.get("est_length"),
                   "budget": e.get("budget"), "holding": e.get("holding"), "error": e.get("error"), "curve": pts,
                   "options": e.get("est_options") or []}
            segs.append(seg)
            curve += [[s_, p_, len(segs) - 1] for s_, p_ in pts]
            cur = None
    execs = []
    for c in cells:
        t0, t1 = c["t0"], c["t1"]
        s1 = next((g for g in segs if t0 <= g["t1"] <= t1), None)
        motions = [m for m in (_motion(e) for e in events if t0 <= float(e.get("t", 0.0)) <= t1
                               and e.get("kind") in ("goto", "arc", "push_arc", "drive", "gripper", "home", "wait",
                                                     "rim_pick")) if m]
        execs.append({"s1": s1, "motions": motions})
    return curve, execs


def compare(results: Path, a: list[str], b: list[str]) -> dict:
    """Per task, two groups of runs side by side: each seed's result and episode, mean replies, prompt tokens,
    System1's share of the turns; and the totals per task group."""
    eps = [e for e in episodes(results) if e["run"] in set(a) | set(b)]
    from hexashell.benches.robocasa import protocol as P

    rows = {}
    for e in eps:
        side = "a" if e["run"] in a else "b"
        rows.setdefault(e["task"], {"a": {}, "b": {}})[side][int(e["seed"])] = e
    out = []
    for task in sorted(rows, key=lambda t: (list(P.TASKS).index(P.task_set(t)), t)):
        row = {"task": task, "group": P.task_set(task)}
        for side in ("a", "b"):
            es = rows[task][side]
            n = len(es)
            row[side] = {"seeds": {s: {"success": e["success"], "run": e["run"], "episode": e["episode"]} for s, e in es.items()},
                         "ok": sum(e["success"] for e in es.values()), "n": n,
                         "replies": round(sum(e["turns"] for e in es.values()) / n, 1) if n else None,
                         "tokens": round(sum(e["prompt_tokens"] for e in es.values()) / n) if n else None,
                         "cost": round(sum(e.get("cost") or 0 for e in es.values()) / n, 2) if n else None,
                         "s1": round(sum(e["s1_turns"] / max(1, e["all_turns"]) for e in es.values()) / n, 2) if n else None}
        out.append(row)
    groups = {}
    for r in out:
        g = groups.setdefault(r["group"], {"a": [0, 0], "b": [0, 0]})
        for side in ("a", "b"):
            g[side][0] += r[side]["ok"]
            g[side][1] += r[side]["n"]
    # how much System1 is involved, per group and overall: of all turns, of the turns that moved, of the env steps
    keys = ("s1_turns", "all_turns", "s1_moving_turns", "moving_turns", "s1_steps", "moved_steps")
    usage = {}
    for e in eps:
        side = "a" if e["run"] in a else "b"
        for grp in (e.get("group") or "?", "all"):
            u = usage.setdefault(grp, {"a": dict.fromkeys(keys, 0), "b": dict.fromkeys(keys, 0)})[side]
            for k in keys:
                u[k] += int(e.get(k) or 0)
            u["n"] = u.get("n", 0) + 1
            u["cost"] = u.get("cost", 0.0) + (e.get("cost") or 0.0)
            u["api_calls"] = u.get("api_calls", 0) + e.get("api_calls", 0)
            u["api_seconds"] = u.get("api_seconds", 0.0) + e.get("api_seconds", 0.0)
            u["s1_queries"] = u.get("s1_queries", 0) + e.get("s1_queries", 0)
            u["s1_infer_s"] = u.get("s1_infer_s", 0.0) + e.get("s1_infer_s", 0.0)
    return {"a": a, "b": b, "rows": out, "groups": groups, "usage": usage}


class Handler(BaseHTTPRequestHandler):
    results: Path = Path(".")
    title: str = ""
    compare: str | None = None
    baseline: dict | None = None

    def log_message(self, fmt, *args):
        pass

    def _send(self, body: bytes, ctype: str, status=HTTPStatus.OK, extra=None):
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def _json(self, obj):
        self._send(json.dumps(obj).encode(), "application/json")

    def _ep(self, q):
        run, name = (q.get("run") or [""])[0], (q.get("ep") or [""])[0]
        if not (NAME.match(run) and NAME.match(name)) or not (self.results / run / name / "result.json").exists():
            raise FileNotFoundError("no such episode")
        return run, name

    def do_GET(self):
        url = urlparse(self.path)
        q = parse_qs(url.query)
        try:
            if url.path == "/":
                return self._send(PAGE.encode(), "text/html; charset=utf-8")
            if url.path == "/api/episodes":
                return self._json(episodes(self.results))
            if url.path == "/api/config":
                from hexashell.benches.robocasa import protocol as P
                groups = ("atomic_seen", "composite_seen", "composite_unseen")
                return self._json({"title": self.title, "compare": self.compare, "baseline": self.baseline,
                                   "tasks": {g: len(P.TASKS[g]) for g in groups}})
            if url.path == "/api/compare":
                a = [x for x in (q.get("a") or [""])[0].split(",") if NAME.match(x)]
                b = [x for x in (q.get("b") or [""])[0].split(",") if NAME.match(x)]
                return self._json(compare(self.results, a, b))
            if url.path == "/api/episode":
                return self._json(episode(self.results, *self._ep(q)))
            if url.path == "/api/video_steps":
                run, name = self._ep(q)
                return self._json(V.build_video(self.results / run / name)[1])
            if url.path == "/api/annotations":
                return self._json(V.annotations(self.results, *self._ep(q)))
            if url.path == "/video.mp4":
                run, name = self._ep(q)
                return self._file(V.build_video(self.results / run / name)[0], "video/mp4")
            if url.path == "/pic.jpg":
                run, name = self._ep(q)
                n = int((q.get("n") or ["0"])[0])
                hits = sorted(glob.glob(str(self.results / run / name / "pictures" / f"{n:03d}_*.jpg")))
                if not hits:
                    raise FileNotFoundError("no such picture")
                return self._send(Path(hits[0]).read_bytes(), "image/jpeg")
        except FileNotFoundError as exc:
            return self._send(str(exc).encode(), "text/plain", HTTPStatus.NOT_FOUND)
        except Exception as exc:  # noqa: BLE001
            return self._send(f"{type(exc).__name__}: {exc}".encode(), "text/plain", HTTPStatus.INTERNAL_SERVER_ERROR)
        self._send(b"not found", "text/plain", HTTPStatus.NOT_FOUND)

    def _file(self, path: Path, ctype: str):
        size = path.stat().st_size
        m = re.match(r"bytes=(\d*)-(\d*)", self.headers.get("Range") or "")
        if m:
            start = int(m.group(1)) if m.group(1) else 0
            end = min(int(m.group(2)) if m.group(2) else size - 1, size - 1)
            with open(path, "rb") as f:
                f.seek(start)
                body = f.read(end - start + 1)
            return self._send(body, ctype, HTTPStatus.PARTIAL_CONTENT,
                              {"Content-Range": f"bytes {start}-{end}/{size}", "Accept-Ranges": "bytes"})
        self._send(path.read_bytes(), ctype, extra={"Accept-Ranges": "bytes"})


PAGE = r"""<!doctype html><html><head><meta charset="utf-8"><title>Astra + System1: turns</title>
<style>
:root{--s1:#2f6fdb;--ag:#e07b12;--ok:#1a8a3a;--bad:#c62828;--amb:#b8860b;--mut:#666;--bd:#ddd;--lk:#9e9e9e}
*{box-sizing:border-box} body{font:14px/1.45 system-ui,sans-serif;margin:0;color:#222;background:#f6f7f9}
header{padding:10px 18px;background:#fff;border-bottom:1px solid var(--bd);display:flex;gap:16px;align-items:center}
h1{font-size:17px;margin:0} .mut{color:var(--mut);font-size:12px}
.ok{color:var(--ok);font-weight:700} .bad{color:var(--bad);font-weight:700}
.pill{display:inline-block;padding:1px 9px;border-radius:9px;font-size:12px;color:#fff;font-weight:600}
.s1{background:var(--s1)} .ag{background:var(--ag)} .lk{background:var(--lk)} .rf{background:var(--bad)}
.judge{display:inline-block;padding:0 8px;border-radius:9px;font-size:12px;font-weight:700;border:1.5px solid}
.j-task_begin{color:#555;border-color:#999} .j-subgoal_complete{color:var(--ok);border-color:var(--ok)}
.j-subgoal_incomplete{color:var(--amb);border-color:var(--amb)} .j-subgoal_failed{color:var(--bad);border-color:var(--bad)}
.j-task_finish{color:#333;border-color:#333} .j-null{color:#888;border-color:#bbb}
#list{padding:12px 18px} table{border-collapse:collapse;width:100%;background:#fff}
th,td{border-bottom:1px solid #eee;padding:5px 9px;text-align:left;font-size:13px}
#list table,#cmp table{border:1px solid #cfd4db}
#list th,#list td,#cmp th,#cmp td{border:1px solid #e1e4e9}
#list thead th,#cmp thead th,#cmp tr:first-child th{border-color:#cfd4db}
#list td:not(:first-child),#cmp td:not(:first-child),#list thead th,#cmp th{text-align:center}
#list thead tr:first-child th:first-child,#cmp tr:first-child th:first-child{text-align:left}
#summary td:first-child{white-space:nowrap} th{background:#f0f2f5}
tr.row{cursor:pointer} tr.row:hover{background:#eef4ff}
#ep{display:none;padding:12px 18px}
.grid{display:grid;grid-template-columns:784px 1fr;gap:16px;align-items:start}
.vwrap{position:relative;width:768px;height:256px} video{width:768px;height:256px;background:#000;display:block;border-radius:4px}
#ov{position:absolute;left:0;top:0;width:768px;height:256px;pointer-events:none}
.ctl{display:flex;gap:5px;align-items:center;margin:6px 0} button{font:inherit;padding:2px 9px;cursor:pointer}
#strip{display:flex;height:34px;border-radius:4px;overflow:hidden;background:#e4e4e4;position:relative;user-select:none}
#strip .b{height:100%;border-right:1px solid #fff;color:#fff;font-size:11px;padding:2px 3px;cursor:pointer;overflow:hidden}
#strip .b.cur{outline:3px solid #000;outline-offset:-3px} #strip .b{position:relative}
#strip .pb{position:absolute;left:0;bottom:0;height:4px;background:#fff;opacity:.9}
.pbar{display:inline-block;width:60px;height:6px;background:#e3e8f2;border-radius:3px;vertical-align:middle;overflow:hidden;margin-right:4px}
.pbar i{display:block;height:100%;background:var(--s1)} #head{position:absolute;top:0;width:2px;height:34px;background:#000;pointer-events:none}
#tl{margin-top:10px;background:#fff;border:1px solid var(--bd);border-radius:5px;max-height:330px;overflow:auto}
#tl .r{display:grid;grid-template-columns:38px 150px 1fr 170px 90px;gap:6px;padding:4px 8px;border-bottom:1px solid #f1f1f1;cursor:pointer;font-size:13px;align-items:center}
#tl .r:hover{background:#f3f7ff} #tl .r.cur{background:#fff6cc} #tl .r.hd{font-size:11px;color:#777;font-weight:600;background:#f6f7f9;cursor:default;position:sticky;top:0}
.panel{background:#fff;border:1px solid var(--bd);border-radius:6px;padding:10px 12px}
.ph{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px}
.box{border:1px solid var(--bd);border-radius:5px;margin:8px 0;overflow:hidden}
.box .t{font-size:11px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;padding:4px 8px;background:#eef1f5;color:#445}
.box.in .t{background:#eef5ee;color:#2d5a2d} .box.out .t{background:#eef1fb;color:#2b3f7a}
.box.s2{border-color:#c9cfdc} .box.s2 .t{background:#e9ecf5;color:#2b3f7a}
.box.ex1{border-color:#b9cdf3} .box.ex1 .t{background:#e3edff;color:#1f4fae} .box.ex2{border-color:#f2c79a} .box.ex2 .t{background:#fff0e0;color:#a35300}
pre{white-space:pre-wrap;word-break:break-word;margin:0;padding:7px 9px;font:12.5px/1.4 ui-monospace,monospace;background:#fbfbfb;max-height:330px;overflow:auto}
.pics{display:flex;gap:6px;flex-wrap:wrap;padding:6px 8px} .pics img{height:110px;border:1px solid #ccc;border-radius:3px;cursor:zoom-in}
.pics .cap{font-size:11px;color:var(--mut);text-align:center}
.json .k{color:#9b2c8c} .json .s{color:#1a6b1a} .json .n{color:#888}
.g{color:var(--ok);font-weight:700} .r2{color:var(--bad);font-weight:700} .s1l{color:var(--s1);font-weight:600}
#zoom{display:none;position:fixed;inset:0;background:rgba(0,0,0,.8);align-items:center;justify-content:center;z-index:9} #zoom img{max-width:92vw;max-height:92vh}
</style></head><body>
<header><h1>Astra + System1 · turn by turn</h1><span class="mut">each turn: what Astra received → what it output (JSON) → who executed it
 · executed by <span class="pill s1">System1</span> <span class="pill ag">Harness</span> <span class="pill lk">nothing moved</span>
 · overlay <b style="color:#e91e63">control</b> / <b style="color:#00a844">perception</b></span><button id="back" style="display:none">&larr; episodes</button>
 <a id="cmplink" href="#compare/turn1_s1first,full1_s1first/full2_s1first" style="margin-left:8px">compare runs</a></header>
<div id="cmp" style="display:none;padding:12px 18px"></div>
<div id="list"><div id="summary" style="margin:0 0 10px;font-size:14px"></div><div style="margin:0 0 6px;display:flex;gap:14px;align-items:center"><span>task type <select id="fgrp"><option value="">all</option><option value="atomic_seen">atomic-seen</option><option value="composite_seen">composite-seen</option><option value="composite_unseen">composite-unseen</option></select></span><span>task <select id="ftask"><option value="">all</option></select></span><span>seed <select id="fseed"><option value="">all</option></select></span><span>result <select id="fres"><option value="">all</option><option value="1">success</option><option value="0">fail</option></select></span><span class="mut" id="fcount"></span></div><table><thead><tr><th>task</th><th>seed</th><th>task type</th><th>result</th><th>env steps</th><th>Astra replies</th><th>decision turns executed by S1</th><th>env steps executed by S1</th><th>prompt tokens</th><th>Astra cost</th><th>Astra API latency</th><th>S1 inference latency</th><th>run</th></tr></thead><tbody id="rows"></tbody></table></div>
<div id="ep"><div id="facts" style="margin-bottom:8px"></div><div class="grid"><div>
<div class="vwrap"><video id="vid" muted preload="auto"></video><canvas id="ov" width="768" height="256"></canvas></div>
<div class="ctl"><button id="play">play</button><button data-r="1">1x</button><button data-r="2">2x</button><button data-r="4">4x</button><button data-r="8">8x</button>
<label class="mut"><input type="checkbox" id="ovon" checked> overlay</label><span class="mut" id="ovn"></span></div>
<div id="strip"></div><div class="mut" style="display:flex;justify-content:space-between"><span>0</span><span>turns · click: jump · double click: play the turn's clip</span><span id="len"></span></div>
<div id="tl"></div></div>
<div class="panel" id="panel"></div></div></div>
<div id="zoom"><img></div>
<script>
const $=s=>document.querySelector(s);let EP=null,ST=[],ANN=[],CUR=-1,CLIP=null,RUN='',NAME='',SZ=256,FRAME=0,LOOP=0;
const esc=s=>String(s??'').replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const judge=j=>`<span class="judge j-${j==null?'null':esc(j)}">${j==null?'null':esc(j)}</span>`;
function who(t){if(t.refused)return '<span class="pill rf">refused: not run</span>';if(t.tool!=='python')return `<span class="pill lk">${esc(t.tool)}</span>`;
 if(!t.moved||!t.executed_by.length)return '<span class="pill lk">nothing moved</span>';return t.executed_by.map(x=>x==='s1'?'<span class="pill s1">System1</span>':'<span class="pill ag">Harness</span>').join(' → ')}
function color(t){if(t.refused)return 'var(--bad)';if(!t.moved||!t.executed_by.length)return 'var(--lk)';if(t.executed_by.length>1)return '#7b4ad9';return t.executed_by[0]==='s1'?'var(--s1)':'var(--ag)'}
function textHtml(s){return esc(s).split('\n').map(l=>/EpisodeOver|episode is over/i.test(l)?(/SUCCESS/.test(l)?`<span class="g">${l}</span>`:`<span class="r2">${l}</span>`):(l.startsWith("S1 '")?`<span class="s1l">${l}</span>`:(l.startsWith('Turn ')?`<b>${l}</b>`:l))).join('\n')}
function jsonHtml(o){const keys=['thought','judge','subgoal','code'];const ks=[...keys.filter(k=>k in o),...Object.keys(o).filter(k=>!keys.includes(k))];
 return '{\n'+ks.map((k,i)=>{const v=o[k];const vs=v===null?'<span class="n">null</span>':(typeof v==='string'?`<span class="s">${esc(JSON.stringify(v))}</span>`:esc(JSON.stringify(v)));
  return `  <span class="k">"${esc(k)}"</span>: ${vs}${i<ks.length-1?',':''}`}).join('\n')+'\n}'}
async function load(){const L=await (await fetch('/api/episodes')).json();const cfg=await (await fetch('/api/config')).json();
 if(cfg.title){document.title=cfg.title;document.querySelector('header h1').textContent=cfg.title}
 if(cfg.compare===''){$('#cmplink').style.display='none'}else if(cfg.compare){$('#cmplink').href='#compare/'+cfg.compare}
 // one record per run, task and seed (the latest); a kitchen the simulator could not build is not run
 const latest={};L.forEach(e=>{const k=e.run+'|'+e.task+'|'+e.seed;if(!latest[k]||e.t>latest[k].t)latest[k]=e});
 const E=Object.values(latest),run=E.filter(e=>e.end!=='error'),notrun=E.length-run.length;
 const W={atomic_seen:18,composite_seen:16,composite_unseen:16},G={};
 for(const k of [...Object.keys(W),'all'])G[k]={ok:0,n:0,s1t:0,t:0,s1m:0,m:0,s1s:0,st:0,rep:0,tok:0,usd:0,calls:0,sec:0,fs:0,fn:0,s1q:0,s1i:0,ta:0,tn:0,tsa:0,tsn:0,sa:0,sn:0,ssa:0,ssn:0,tasks:new Set()};
 run.forEach(e=>{for(const k of [e.group,'all']){const g=G[k];if(!g)continue;g.ok+=e.success;g.n++;g.tasks.add(e.task);g.s1t+=e.s1_turns||0;g.t+=e.all_turns||0;g.s1m+=e.s1_moving_turns||0;g.m+=e.moving_turns||0;g.s1s+=e.s1_steps||0;g.st+=e.moved_steps||0;g.rep+=e.turns||0;g.tok+=e.prompt_tokens||0;g.usd+=e.cost||0;g.calls+=e.api_calls||0;g.sec+=e.api_seconds||0;g.fs+=e.api_first_s||0;g.fn+=e.api_first_n||0;g.s1q+=e.s1_queries||0;g.s1i+=e.s1_infer_s||0;
  // System1's share per episode, averaged over the episodes (all, and the successful ones)
  const ts=e.all_turns?e.s1_turns/e.all_turns:null,ss=e.moved_steps?e.s1_steps/e.moved_steps:null;
  if(ts!=null){g.ta+=ts;g.tn++;if(e.success){g.tsa+=ts;g.tsn++}}
  if(ss!=null){g.sa+=ss;g.sn++;if(e.success){g.ssa+=ss;g.ssn++}}}});
 let wt=0,ws=0;for(const k in W){const g=G[k];if(g.n){wt+=W[k]*g.ok/g.n;ws+=W[k]}}
 const pc=(a,b)=>b?Math.round(100*a/b)+'%':'—',bar=(a,b)=>b?`<span class="pbar" style="width:70px"><i style="width:${100*a/b}%"></i></span>${pc(a,b)}`:'—';
 const NT=cfg.tasks||{};
 const TT={atomic_seen:['atomic-seen','#5b6b7f'],composite_seen:['composite-seen','#2d7d46'],composite_unseen:['composite-unseen','#8a4fb3']};
 const GR=[['atomic_seen','atomic seen'],['composite_seen','composite seen'],['composite_unseen','composite unseen'],['all','<b>all</b>']];
 const P=x=>x[1]?`${x[0]}/${x[1]} (${pc(x[0],x[1])})`:'—';
 // 1. results: this site, the reported results, the best System2 + System1
 const B=cfg.baseline,RF=(B&&B.references)||[],T={};run.forEach(e=>{const x=T[e.task]||(T[e.task]={ok:0,n:0});x.ok+=e.success;x.n++});
 const bg=(k,f='best_all')=>{const r=[0,0];if(B)for(const v of Object.values(B.tasks)){if(k!=='all'&&v.group!==k)continue;r[0]+=v[f].ok;r[1]+=v[f].n}return r};
 const wsc=(f='best_all')=>{let t=0,w=0;for(const k in W){const x=bg(k,f);if(x[1]){t+=W[k]*x[0]/x[1];w+=W[k]}}return w?(100*t/w).toFixed(1):'—'};
 const res=([k,lab])=>`<tr><td>${lab}</td><td><b>${P([G[k].ok,G[k].n])}</b></td>${RF.map(r=>`<td>${(k==='all'?r.weighted:r.groups[k]).toFixed(1)}%</td>`).join('')}${B?`<td>${P(bg(k))}</td><td>${P(bg(k,'first'))}</td>`:''}</tr>`;
 const missing=Object.keys(W).reduce((a,k)=>a+Math.max(0,(NT[k]||0)-G[k].tasks.size),0);
 let html=`<div style="display:flex;gap:18px;align-items:baseline;margin-bottom:6px"><span style="font-size:15px"><b>${run.length}</b> episodes finished${notrun?` · <span class="mut">${notrun} not run (the simulator could not build the kitchen)</span>`:''}</span>${missing?`<span class="bad">partial: ${missing} task${missing>1?'s':''} without a finished episode yet</span>`:''}</div>
 <div style="font-weight:600;margin:4px 0 2px">Results</div><table style="width:auto"><thead><tr><th>group</th><th>HexaShell + S1 (this site)</th>${RF.map(r=>`<th>${esc(r.name)}</th>`).join('')}${B?`<th>S2 + S1, best with language steering (all 30 episodes)</th><th>S2 + S1 (${(100*B.overall.run).toFixed(1)} run), first ${B.first} episodes</th>`:''}</tr></thead>
 <tbody>${GR.map(res).join('')}<tr><td><b>weighted (18/16/16)</b></td><td><b>${ws?(100*wt/ws).toFixed(1):'—'}</b></td>${RF.map(r=>`<td><b>${r.weighted.toFixed(1)}</b></td>`).join('')}${B?`<td><b>${wsc()}</b></td><td><b>${wsc('first')}</b></td>`:''}</tr></tbody></table>`;
 if(B){const order=Object.keys(W),tr=Object.entries(B.tasks).sort((x,y)=>order.indexOf(x[1].group)-order.indexOf(y[1].group)||x[0].localeCompare(y[0])).map(([t,v])=>{const h=T[t],b=v.best_all,d=h&&h.n?Math.round(100*h.ok/h.n-100*b.ok/b.n):null;
   return `<tr><td>${esc(t)}</td><td>${TT[v.group]?`<span style="color:${TT[v.group][1]};font-weight:600">${TT[v.group][0]}</span>`:esc(v.group)}</td><td>${h?`${h.ok}/${h.n} (${pc(h.ok,h.n)})`:'—'}</td><td>${b.ok}/${b.n} (${pc(b.ok,b.n)})</td><td>${v.first.ok}/${v.first.n} (${pc(v.first.ok,v.first.n)})</td><td>${d==null?'':(d>0?`<span class="ok">+${d}</span>`:(d<0?`<span class="bad">${d}</span>`:'<span class="mut">=</span>'))}</td></tr>`}).join('');
  html+=`<details style="margin-top:4px"><summary style="cursor:pointer">per task</summary><table style="width:auto"><thead><tr><th>task</th><th>task type</th><th>HexaShell + S1</th><th>S2 + S1, best with language steering</th><th>S2 + S1 (${(100*B.overall.run).toFixed(1)} run), first ${B.first}</th><th>HexaShell + S1 − S2 + S1 best (points)</th></tr></thead><tbody>${tr}</tbody></table></details>`}
 // 2. System1 involvement, cost and latency of HexaShell + S1
 const use=([k,lab])=>{const g=G[k];return `<tr><td>${lab}</td><td>${pc(g.ta,g.tn)}</td><td>${pc(g.tsa,g.tsn)}</td><td>${pc(g.sa,g.sn)}</td><td>${pc(g.ssa,g.ssn)}</td><td>${g.n?(g.rep/g.n).toFixed(1):'—'}</td><td>${g.n?Math.round(g.tok/g.n/1000)+'k':'—'}</td><td>${g.n?'$'+(g.usd/g.n).toFixed(2):'—'}</td><td>${g.calls?(g.sec/g.calls).toFixed(1)+' s':'—'}</td><td>${g.s1q?(1000*g.s1i/g.s1q).toFixed(0)+' ms':'—'}</td></tr>`};
 html+=`<div style="font-weight:600;margin:12px 0 2px">HexaShell + S1: System1 involvement, cost and latency</div><table style="width:auto"><thead>
 <tr><th rowspan="2">group</th><th colspan="2">decision turns executed by S1 (avg per episode)</th><th colspan="2">env steps executed by S1 (avg per episode)</th><th rowspan="2">Astra replies / episode</th><th rowspan="2">prompt tokens / episode</th><th rowspan="2">Astra cost / episode</th><th rowspan="2">Astra API latency (avg per call)</th><th rowspan="2">S1 inference latency (avg per query)</th></tr>
 <tr><th>all episodes</th><th>successful episodes</th><th>all episodes</th><th>successful episodes</th></tr></thead>
 <tbody>${GR.map(use).join('')}<tr><td><b>total</b></td><td></td><td></td><td></td><td></td><td></td><td></td><td><b>$${G.all.usd.toFixed(0)}</b></td><td></td><td></td></tr></tbody></table>`;
 $('#summary').innerHTML=html;
 const GO={atomic_seen:0,composite_seen:1,composite_unseen:2},LS=[...L].sort((x,y)=>(GO[x.group]??9)-(GO[y.group]??9)||String(x.task).localeCompare(String(y.task))||x.seed-y.seed||String(x.run).localeCompare(String(y.run)));
 const opts=(id,vals)=>{$(id).insertAdjacentHTML('beforeend',vals.map(v=>`<option value="${esc(v)}">${esc(v)}</option>`).join(''))};
 opts('#ftask',[...new Set(LS.map(e=>e.task))]);opts('#fseed',[...new Set(L.map(e=>e.seed))].sort((a,b)=>a-b));
 const rows=()=>{const fg=$('#fgrp').value,ft=$('#ftask').value,fs=$('#fseed').value,fr=$('#fres').value;
  const R=LS.filter(e=>(!fg||e.group===fg)&&(!ft||e.task===ft)&&(fs===''||String(e.seed)===fs)&&(!fr||String(+e.success)===fr));
  $('#fcount').textContent=`${R.length} episodes`;
  $('#rows').innerHTML=R.map(e=>`<tr class="row" data-r="${esc(e.run)}" data-e="${esc(e.episode)}"><td>${esc(e.task)}</td><td>${e.seed}</td><td>${TT[e.group]?`<span style="color:${TT[e.group][1]};font-weight:600">${TT[e.group][0]}</span>`:esc(e.group||'')}</td><td class="${e.success?'ok':'bad'}">${e.success?'success':'fail'}</td><td>${e.steps} / ${e.step_limit}</td><td>${e.turns}</td><td style="white-space:nowrap"><span class="pbar" style="width:60px"><i style="width:${e.all_turns?100*e.s1_turns/e.all_turns:0}%"></i></span>${e.all_turns?Math.round(100*e.s1_turns/e.all_turns):0}%</td><td style="white-space:nowrap"><span class="pbar" style="width:60px"><i style="width:${e.moved_steps?100*e.s1_steps/e.moved_steps:0}%"></i></span>${e.moved_steps?Math.round(100*e.s1_steps/e.moved_steps):0}%</td><td>${Math.round(e.prompt_tokens/1000)}k</td><td>${e.cost!=null?'$'+e.cost.toFixed(2):'—'}</td><td>${e.api_calls?(e.api_seconds/e.api_calls).toFixed(1)+' s':'—'}</td><td>${e.s1_queries?(1000*e.s1_infer_s/e.s1_queries).toFixed(0)+' ms':'—'}</td><td class="mut">${esc(e.run)}</td></tr>`).join('');
 document.querySelectorAll('tr.row').forEach(r=>r.onclick=()=>{location.hash=`#${r.dataset.r}/${r.dataset.e}`})};
 for(const id of ['#fgrp','#ftask','#fseed','#fres'])$(id).onchange=rows;rows();
 document.querySelectorAll('tr.row').forEach(r=>r.onclick=()=>{location.hash=`#${r.dataset.r}/${r.dataset.e}`});route()}
window.onhashchange=route;
async function cmp(a,b){const d=await (await fetch(`/api/compare?a=${a}&b=${b||''}`)).json();const C=$('#cmp');C.style.display='block';
 const pct=(x)=>x[1]?`${x[0]}/${x[1]} (${Math.round(100*x[0]/x[1])}%)`:'—';
 const W={atomic_seen:18,composite_seen:16,composite_unseen:16};const score=s=>{let t=0,w=0;for(const g in d.groups){const x=d.groups[g][s];if(x[1]){t+=W[g]*x[0]/x[1];w+=W[g]}}return w?(100*t/w).toFixed(1):'—'};
 const seeds=side=>[0,1,2].map(k=>{const e=side.seeds[k];return e?`<a href="#${e.run}/${e.episode}" title="seed ${k}" style="text-decoration:none">${e.success?'<span class="ok">✓</span>':'<span class="bad">✗</span>'}</a>`:'<span class="mut">·</span>'}).join(' ');
 const diff=(r)=>{if(!r.a.n||!r.b.n)return '';const d=r.b.ok-r.a.ok;return d>0?`<span class="ok">+${d}</span>`:(d<0?`<span class="bad">${d}</span>`:'<span class="mut">=</span>')};
 C.innerHTML=`<h2 style="font-size:16px;margin:0 0 6px">A: ${esc(d.a.join(' + '))} &nbsp; vs &nbsp; B: ${esc(d.b.join(' + '))}</h2>
 <table style="width:auto;margin-bottom:10px"><tr><th>group</th><th>A</th><th>B</th></tr>${Object.entries(d.groups).map(([g,x])=>`<tr><td>${esc(g)}</td><td>${pct(x.a)}</td><td>${pct(x.b)}</td></tr>`).join('')}
 <tr><td><b>weighted (18/16/16)</b></td><td><b>${score('a')}</b></td><td><b>${score('b')}</b></td></tr></table>
 <h3 style="font-size:14px;margin:6px 0 4px">How much System1 is involved</h3>
 <table style="width:auto;margin-bottom:12px"><tr><th>group</th><th colspan="5">A</th><th colspan="5">B</th></tr>
 <tr><th></th><th>decision turns executed by S1</th><th>env steps executed by S1</th><th>Astra cost / episode</th><th>Astra API latency</th><th>S1 inference latency</th><th>decision turns executed by S1</th><th>env steps executed by S1</th><th>Astra cost / episode</th><th>Astra API latency</th><th>S1 inference latency</th></tr>
 ${['atomic_seen','composite_seen','composite_unseen','all'].filter(g=>d.usage[g]).map(g=>{const u=d.usage[g],$c=x=>x.n?'$'+(x.cost/x.n).toFixed(2):'—',$l=x=>x.api_calls?(x.api_seconds/x.api_calls).toFixed(1)+' s':'—',$s=x=>x.s1_queries?(1000*x.s1_infer_s/x.s1_queries).toFixed(0)+' ms':'—',f=(x,y)=>x[y]?`<span class="pbar" style="width:60px"><i style="width:${100*x[y.replace('all_','s1_').replace('moving_','s1_moving_').replace('moved_','s1_')]/x[y]}%"></i></span>${Math.round(100*x[y.replace('all_','s1_').replace('moving_','s1_moving_').replace('moved_','s1_')]/x[y])}%`:'—';
  return `<tr><td>${g==='all'?'<b>all tasks</b>':esc(g)}</td><td>${f(u.a,'all_turns')}</td><td>${f(u.a,'moved_steps')}</td><td>${$c(u.a)}</td><td>${$l(u.a)}</td><td>${$s(u.a)}</td><td>${f(u.b,'all_turns')}</td><td>${f(u.b,'moved_steps')}</td><td>${$c(u.b)}</td><td>${$l(u.b)}</td><td>${$s(u.b)}</td></tr>`}).join('')}</table>
 <table><thead><tr><th>task</th><th>group</th><th>A seeds 0 1 2</th><th>A replies</th><th>A tokens</th><th>A cost</th><th>A decision turns by S1</th><th>B seeds 0 1 2</th><th>B replies</th><th>B tokens</th><th>B cost</th><th>B decision turns by S1</th><th>B−A</th></tr></thead><tbody>
 ${d.rows.map(r=>`<tr><td>${esc(r.task)}</td><td class="mut">${esc(r.group)}</td><td>${seeds(r.a)}</td><td>${r.a.replies??''}</td><td>${r.a.tokens!=null?Math.round(r.a.tokens/1000)+'k':''}</td><td>${r.a.cost!=null?'$'+r.a.cost.toFixed(2):''}</td><td>${r.a.s1!=null?Math.round(100*r.a.s1)+'%':''}</td><td>${seeds(r.b)}</td><td>${r.b.replies??''}</td><td>${r.b.tokens!=null?Math.round(r.b.tokens/1000)+'k':''}</td><td>${r.b.cost!=null?'$'+r.b.cost.toFixed(2):''}</td><td>${r.b.s1!=null?Math.round(100*r.b.s1)+'%':''}</td><td>${diff(r)}</td></tr>`).join('')}</tbody></table>`}$('#back').onclick=()=>{location.hash=''};
function route(){const h=location.hash.slice(1);$('#cmp').style.display='none';
 if(h.startsWith('compare/')){$('#ep').style.display='none';$('#list').style.display='none';$('#back').style.display='';$('#vid').pause();const [,a,b]=h.split('/');cmp(a,b);return}
 if(!h){$('#ep').style.display='none';$('#list').style.display='block';$('#back').style.display='none';$('#vid').pause();return}
 const [r,e]=h.split('/');show(r,e)}
async function show(run,name){RUN=run;NAME=name;$('#list').style.display='none';$('#ep').style.display='block';$('#back').style.display='';
 EP=await (await fetch(`/api/episode?run=${run}&ep=${name}`)).json();const T=EP.tokens||{};
 $('#facts').innerHTML=`<b style="font-size:16px">${esc(EP.task)}</b> seed ${EP.seed} · ${esc(run)} · <span class="${EP.success?'ok':'bad'}" style="font-size:15px">${EP.success?'SUCCESS':'FAIL'}</span> at step ${EP.steps} of ${EP.step_limit} · ${EP.turns.length} turns · ${Math.round((T.prompt||0)/1000)}k prompt tokens (${Math.round((T.cached||0)/1000)}k cached) · ${esc(EP.model)}<br><span class="mut">Instruction:</span> <i>${esc(EP.instruction)}</i>${EP.finish&&EP.finish.summary?`<br><span class="${EP.success?'ok':'bad'}">finish (${esc(EP.finish.status)}):</span> ${esc(EP.finish.summary)}`:''}`;
 const total=Math.max(1,EP.steps),turns=EP.turns,w=t=>(t.moved?t.step_after-t.step_before:0)+total*0.005,W=turns.reduce((a,t)=>a+w(t),0);$('#len').textContent=total+' steps';
 const fp=t=>{const g=t.exec&&t.exec.s1;return g&&g.progress!=null?Math.max(0,Math.min(1,+g.progress)):null};
 $('#strip').innerHTML=turns.map((t,i)=>`<div class="b" data-i="${i}" style="width:${100*w(t)/W}%;background:${color(t)}" title="turn ${t.n}: ${esc((t.output||{}).subgoal||'')}">${t.n}</div>`).join('')+'<div id="head"></div>';
 turns.forEach((t,i)=>{t.verdict=verdict(i)});
 $('#tl').innerHTML='<div class="r hd"><span>turn</span><span>executed by</span><span>subgoal (Astra)</span><span>Astra\'s judgement of it</span><span>steps</span></div>'+turns.map((t,i)=>{const o=t.output||{};return `<div class="r" data-i="${i}"><span><b>${t.n}</b></span><span>${who(t)}</span><span>${esc(o.subgoal||(t.tool!=='python'?t.tool:''))}</span><span>${t.verdict}</span><span class="mut">${t.step_before??''}→${t.step_after??''}</span></div>`}).join('');
 const bind=el=>{let tm;el.onclick=()=>{clearTimeout(tm);tm=setTimeout(()=>jump(+el.dataset.i),220)};el.ondblclick=()=>{clearTimeout(tm);clip(+el.dataset.i)}};
 document.querySelectorAll('#strip .b[data-i],#tl .r[data-i]').forEach(bind);CUR=-1;CLIP=null;panel(0);
 ST=await (await fetch(`/api/video_steps?run=${run}&ep=${name}`)).json();const vv=$('#vid');vv.src=`/video.mp4?run=${run}&ep=${name}`;FRAME=0;
 // the frame actually on screen (the clock can be ahead of or behind it)
 if(vv.requestVideoFrameCallback){const cb=(now,meta)=>{FRAME=Math.round(meta.mediaTime*20);vv.requestVideoFrameCallback(cb)};vv.requestVideoFrameCallback(cb)}
 const a=await (await fetch(`/api/annotations?run=${run}&ep=${name}`)).json();ANN=a.items;SZ=a.size||256;$('#ov').width=3*SZ;$('#ov').height=SZ;$('#ovn').textContent=a.available?`${ANN.length} harness annotations`:'(no camera poses: no overlay)';const my=++LOOP;tick(my)}
function pics(list){if(!list||!list.length)return '';return `<div class="pics">${list.map(p=>`<div><img src="/pic.jpg?run=${RUN}&ep=${NAME}&n=${p.n}" data-z="1"><div class="cap">picture ${p.n}: ${esc(p.caption)}</div></div>`).join('')}</div>`}
function verdict(i){const t=EP.turns[i];if(t.refused||t.tool!=='python'||!t.moved)return '<span class="mut">—</span>';
 const nx=EP.turns.slice(i+1).find(u=>u.tool==='python'&&!u.refused);
 if(nx){const j=(nx.output||{}).judge;return j?judge(j):'<span class="mut">—</span>'}
 return EP.success?'<span class="judge j-subgoal_complete">task done (env success)</span>':(EP.finish?`<span class="judge j-subgoal_failed">episode ended (${esc(EP.finish.status||'')})</span>`:'<span class="judge j-subgoal_failed">episode ended</span>')}
function s1Block(t){const x=t.exec||{},g=x.s1;
 if(!g&&!(x.motions||[]).length){return `<div class="box"><div class="t">Execution · nothing executed</div><pre>The turn only looked or measured; nothing moved.</pre></div>`}
 let h='';
 if(g){const ok=g.stop&&g.stop.startsWith('progress');h+=`<div class="box ex1"><div class="t">Execution · System1 (S1)</div><div style="padding:6px 9px">
  <div><b>${esc(g.subgoal)}</b></div>
  <div>${ok?'<span class="g">S1 judged it done</span>':(g.stop==='budget'?'<span class="r2">S1 stopped at its budget</span>':esc(g.stop||''))}${g.progress!=null?' · progress <b>'+g.progress+'</b>':''} · ${g.steps} steps (budget ${g.budget})${g.holding?' · holding something':''}</div>
  <div>est_len <b>${g.est_length}</b>${(g.options||[]).length?' · choices: '+g.options.map(o=>o[0]).sort((a,b)=>a-b).map(v=>v===g.est_length?`<b style="background:#e3edff;padding:0 4px;border-radius:3px">${v}</b>`:`${v}`).join(' / '):''}</div>
  ${(x.notes||[]).map(n=>`<div class="mut">• ${esc(n)}</div>`).join('')}
  <canvas class="mini" width="560" height="90" style="width:100%;height:90px;margin-top:4px;display:block"></canvas>
  <div style="margin-top:4px">Astra judged this execution (next turn): ${t.verdict||''}</div></div></div>`}
 if((x.motions||[]).length){h+=`<div class="box ex2"><div class="t">Execution · Harness (Astra's own calls)</div><pre>${x.motions.map(esc).join('\n')}</pre><div style="padding:0 9px 6px">Astra judged this execution (next turn): ${t.verdict||''}</div></div>`}
 return h}
function mini(t,st){const c=document.querySelector('canvas.mini');const g=t&&t.exec&&t.exec.s1;if(!c||!g)return;if(c.clientWidth&&c.width!==c.clientWidth)c.width=c.clientWidth;const x=c.getContext('2d'),W=c.width,H=c.height,P=g.curve,y=p=>H-6-p*(H-16);x.clearRect(0,0,W,H);
 x.strokeStyle='#bbb';x.setLineDash([4,3]);x.beginPath();x.moveTo(0,y(.95));x.lineTo(W,y(.95));x.stroke();x.setLineDash([]);
 x.fillStyle='#666';x.font='10px system-ui';x.fillText("System1's predicted progress (dashed: stop at 0.95)",4,10);
 if(!P.length)return;const s0=P[0][0],s1=P[P.length-1][0],X=s=>(s-s0)/Math.max(1,s1-s0)*(W-10)+5;
 x.strokeStyle='#d7dde8';x.lineWidth=2;x.beginPath();P.forEach((p,i)=>{i?x.lineTo(X(p[0]),y(p[1])):x.moveTo(X(p[0]),y(p[1]))});x.stroke();
 const upto=st==null?s1:st;let last=null;x.strokeStyle='#2f6fdb';x.lineWidth=2.4;x.beginPath();
 P.forEach((p,i)=>{if(p[0]>upto)return;i?x.lineTo(X(p[0]),y(p[1])):x.moveTo(X(p[0]),y(p[1]));last=p});x.stroke();
 if(last){x.fillStyle='#2f6fdb';x.beginPath();x.arc(X(last[0]),y(last[1]),4,0,7);x.fill();x.fillStyle='#222';x.fillText(last[1].toFixed(2),Math.min(W-28,X(last[0])+6),y(last[1])-6)}}
function panel(i){const t=EP.turns[i];if(!t)return;const o=t.output||{};
 $('#panel').innerHTML=`<div class="ph"><span style="font-size:16px"><b>Turn ${t.n}</b> of ${EP.turns.length}</span>
  <span><span class="mut">steps ${t.step_before??''}→${t.step_after??''}${t.prompt_tokens?' · '+Math.round(t.prompt_tokens/1000)+'k tokens in':''}</span> <button id="pp">&laquo;</button><button id="nn">&raquo;</button></span></div>
  <div class="box s2"><div class="t">S2 · Astra (planner)</div>
   <details><summary style="padding:4px 9px">input it received: ${esc(t.input.kind)} (${(t.input.text||'').split('\n')[0].slice(0,90).replace(/[&<>]/g,'')}…)</summary><pre>${textHtml(t.input.text)}</pre>${pics(t.input.pictures)}</details>
   <div style="padding:2px 9px 0" class="mut">output (${esc(t.tool)} call, JSON):</div><pre class="json">${jsonHtml(o)}</pre></div>
  ${t.refused?`<div class="box"><div class="t" style="background:#fdecec;color:var(--bad)">not run</div><pre>${textHtml(t.result)}</pre></div>`:(t.tool==='python'?s1Block(t):'')}
  ${i===EP.turns.length-1&&t.result?`<div class="box in"><div class="t">result of this turn (the episode ended)</div><pre>${textHtml(t.result)}</pre></div>`:''}`;
 $('#pp').onclick=()=>jump(Math.max(0,CUR-1));$('#nn').onclick=()=>jump(Math.min(EP.turns.length-1,CUR+1));mini(t,t.step_before);
 document.querySelectorAll('img[data-z]').forEach(im=>im.onclick=()=>{$('#zoom img').src=im.src;$('#zoom').style.display='flex'})}
$('#zoom').onclick=()=>{$('#zoom').style.display='none'};
function frameOf(s){let i=ST.findIndex(x=>x>=s);return i<0?ST.length-1:i}
function seek(s){const f=frameOf(s);FRAME=f;$('#vid').currentTime=(f+.5)/20}
function mark(i){if(i===CUR)return;CUR=i;document.querySelectorAll('#strip .b[data-i]').forEach(b=>b.classList.toggle('cur',+b.dataset.i===i));
 document.querySelectorAll('#tl .r[data-i]').forEach(b=>b.classList.toggle('cur',+b.dataset.i===i));const r=document.querySelector(`#tl .r[data-i="${i}"]`);if(r)r.scrollIntoView({block:'nearest'});panel(i)}
function jump(i){CLIP=null;$('#vid').pause();const t=EP.turns[i];if(t.step_before!=null)seek(t.step_before);mark(i)}
function clip(i){const t=EP.turns[i];if(t.step_before!=null)seek(t.step_before);mark(i);CLIP={end:t.moved?t.step_after:t.step_before};if(t.moved)$('#vid').play()}
function turnAt(s){for(let i=0;i<EP.turns.length;i++){const t=EP.turns[i];if(t.moved&&t.step_before!=null&&s>=t.step_before&&s<t.step_after)return i}return -1}
function draw(f){const g=$('#ov').getContext('2d');g.clearRect(0,0,3*SZ,SZ);if(!$('#ovon').checked)return;const sc=SZ/256;
 for(const a of ANN){const per=a.frames[f];if(!per)continue;const col=a.kind==='thing'?'#00c853':'#e91e63';g.strokeStyle=col;g.fillStyle=col;g.lineWidth=2*sc;g.font=`${Math.round(11*sc)}px system-ui`;
  ['left','right','wrist'].forEach((cam,ci)=>{const uv=per[cam];if(!uv)return;const P=uv.map(p=>p&&[p[0]+SZ*ci,p[1]]),p0=P[0];
   if(a.kind==='thing'){const cs=P.slice(1).filter(Boolean);if(cs.length){const xs=cs.map(p=>p[0]),ys=cs.map(p=>p[1]);g.strokeRect(Math.min(...xs),Math.min(...ys),Math.max(...xs)-Math.min(...xs),Math.max(...ys)-Math.min(...ys))}g.fillText(a.label,p0[0]+5,p0[1]-5);return}
   g.beginPath();g.moveTo(p0[0]-6,p0[1]);g.lineTo(p0[0]+6,p0[1]);g.moveTo(p0[0],p0[1]-6);g.lineTo(p0[0],p0[1]+6);g.stroke();
   if(a.kind==='drive'&&P[1]){g.beginPath();g.moveTo(p0[0],p0[1]);g.lineTo(P[1][0],P[1][1]);g.stroke()}
   const hand=P[P.length-1];if(a.kind==='goto'&&P.length>1&&hand){g.setLineDash([3,3]);g.beginPath();g.moveTo(hand[0],hand[1]);g.lineTo(p0[0],p0[1]);g.stroke();g.setLineDash([])}
   g.fillText(a.label,p0[0]+7,p0[1]+12)})}}
function tick(my){if(!EP||my!==LOOP)return;const v=$('#vid'),raw=v.requestVideoFrameCallback?FRAME:Math.floor(v.currentTime*20),f=Math.min(ST.length-1,Math.max(0,raw)),s=ST[f]??0;
 if(!v.paused){const i=turnAt(s);if(i>=0)mark(i)}if(CLIP&&s>=CLIP.end){v.pause();CLIP=null}
 const b=document.querySelector(`#strip .b[data-i="${CUR}"]`),h=$('#head'),t=EP.turns[CUR];
 if(b&&h&&t){const sp=t.moved?Math.max(1,t.step_after-t.step_before):1,fr=t.moved?Math.min(1,Math.max(0,(s-t.step_before)/sp)):0;h.style.left=(b.offsetLeft+fr*b.offsetWidth)+'px'}
 $('#play').textContent=v.paused?'play':'pause';draw(f);mini(EP.turns[CUR],s);requestAnimationFrame(()=>tick(my))}
$('#play').onclick=()=>{const v=$('#vid');CLIP=null;v.paused?v.play():v.pause()};
document.querySelectorAll('button[data-r]').forEach(b=>b.onclick=()=>{$('#vid').playbackRate=+b.dataset.r});
load();
</script></body></html>"""


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--results", type=Path, default=ROOT / "results")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8097)
    ap.add_argument("--title", default="", help="the site's title")
    ap.add_argument("--compare", default=None, help="the header's compare link, 'A runs/B runs'; '' hides it")
    ap.add_argument("--baseline", type=Path, default=None,
                    help="the previous System2+System1 results to compare with (eval/s2s1_baseline.py --out)")
    a = ap.parse_args()
    Handler.baseline = json.loads(a.baseline.read_text()) if a.baseline else None
    Handler.results = a.results.resolve()
    Handler.title, Handler.compare = a.title, a.compare
    server = ThreadingHTTPServer((a.host, a.port), Handler)
    print(f"serving {Handler.results} on http://{a.host}:{a.port}/", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
