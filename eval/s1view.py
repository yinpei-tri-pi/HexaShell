"""A local website to look at HexaShell + System1 episodes turn by turn: the video, each of Astra's turns (thought,
judge, subgoal, code, output, who executed it), and what the harness aimed at or measured drawn on the video.

    .venvs/policy/bin/python eval/s1view.py --results /home/yinpeidai/HexaShell-s1/results [--port 8095]
    # then open http://127.0.0.1:8095/  (over SSH: ssh -L 8095:127.0.0.1:8095 <host>)

Every episode recorded with subgoal labels (s1 on, or subgoal_labels on) has a per-step record in trajectory/
(the three cameras at 256 px, and since c387221 the cameras' poses); its video is made from it the first time it
is opened (ffmpeg, H.264) and kept as trajectory/video.mp4.  The harness's targets (goto, arc, push_arc, drive)
and measured things (measure) are projected into the cameras with those poses.  Steps (who moved, subgoal, what
came next) come from scripts/s1_steps.py.  Standard library, numpy, PIL; binds 127.0.0.1 unless --host says so.
"""

from __future__ import annotations

import argparse
import glob
import io
import json
import re
import subprocess
import sys
import threading
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import s1_steps  # noqa: E402
from hexashell.vision.cameras import Camera  # noqa: E402

FPS = 20
CAMS = ("left", "right", "wrist")
NAME = re.compile(r"^[A-Za-z0-9_.\-]+$")
_locks: dict[str, threading.Lock] = {}
_lock = threading.Lock()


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


# -- the list ---------------------------------------------------------------------------------------------
def episodes(results: Path) -> list[dict]:
    out = []
    for run in sorted(p for p in results.iterdir() if p.is_dir()):
        for ep in sorted(p for p in run.iterdir() if (p / "result.json").exists() and (p / "trajectory").is_dir()):
            try:
                summary, rows = s1_steps.episode_steps(ep)
            except Exception as exc:  # noqa: BLE001 - a broken record is listed, not fatal
                out.append({"run": run.name, "episode": ep.name, "error": str(exc)})
                continue
            tok = summary.get("tokens") or {}
            turns = _jsonl(ep / "cells.jsonl")
            out.append({"run": run.name, "episode": ep.name, "task": summary["task"], "seed": summary["seed"],
                        "arm": summary["arm"], "success": summary["success"], "steps": summary["steps"],
                        "step_limit": summary["step_limit"], "replies": summary["replies"],
                        "prompt_tokens": int(tok.get("prompt") or 0),
                        "s1_share": round(summary["s1_steps"] / max(1, summary["labelled_steps"]), 3),
                        "n_s1": sum(1 for r in rows if r["by"] == "s1"),
                        "n_agent": sum(1 for r in rows if r["by"] != "s1"),
                        "turn_format": any("judge" in c for c in turns)})
    return out


# -- one episode --------------------------------------------------------------------------------------------
def turns_of(ep: Path) -> list[dict]:
    """Astra's turns (cells) with who executed each, from the cells and the subgoal events."""
    cells = _jsonl(ep / "cells.jsonl")
    events = _jsonl(ep / "events.jsonl")
    replies = {e.get("turn"): e for e in events if e.get("kind") == "reply"}
    labels = [e for e in events if e.get("kind") == "subgoal"]
    out = []
    t_prev = 0.0
    for c in cells:
        t_end = float(c.get("t") or 0.0)
        movers, texts = [], []
        for e in labels:  # who moved during the cell (subgoal events logged while it ran), and the subgoals
            if t_prev <= float(e.get("t", 0.0)) <= t_end:
                if not movers or movers[-1] != e.get("by"):
                    movers.append(e.get("by"))
                if e.get("text") and e["text"] not in texts:
                    texts.append(e["text"])
        names = [k.get("name") for k in c.get("calls") or []]
        moved = c.get("step_after") is not None and c.get("step_before") is not None \
            and c["step_after"] != c["step_before"]
        if not movers and moved:
            movers = ["s1"] if "s1" in names else ["agent"]
        r = (replies.get(c.get("turn")) or {}).get("usage") or {}
        out.append({"cell": c["cell"], "turn": c.get("turn"), "t0": t_prev, "t1": t_end,
                    "thought": c.get("thought"), "judge": c.get("judge"),
                    "subgoal": c.get("subgoal") or (" / ".join(texts) if texts else None),
                    "refused": bool(c.get("refused")), "code": c.get("code") or "", "output": c.get("output") or "",
                    "error": c.get("error") or "", "step_before": c.get("step_before"),
                    "step_after": c.get("step_after"), "moved": moved,
                    "executed_by": movers if moved else [], "calls": names,
                    "prompt_tokens": r.get("prompt"), "cached": r.get("cached")})
        t_prev = t_end
    # the judgement the next turn made of this turn's step (the outcome, as System2's judge would say)
    for i, t in enumerate(out):
        nxt = next((u for u in out[i + 1:] if u["judge"] is not None and not u["refused"]), None)
        t["judged_after"] = nxt["judge"] if (t["moved"] and nxt is not None) else None
    return out


def episode(results: Path, run: str, name: str) -> dict:
    ep = results / run / name
    summary, rows = s1_steps.episode_steps(ep)
    result = json.loads((ep / "result.json").read_text())
    return {"summary": {k: v for k, v in summary.items() if k != "tokens"}, "tokens": summary.get("tokens"),
            "instruction": result.get("instruction"), "finish": result.get("finish"), "end": result.get("end"),
            "settings": {k: (result.get("settings") or {}).get(k) for k in
                         ("model", "reasoning_effort", "s1", "skills", "subgoal_labels")},
            "segments": rows, "turns": turns_of(ep)}


def _chunks(tdir: Path):
    for path in sorted(glob.glob(str(tdir / "steps_*.npz"))):
        yield np.load(path)


def build_video(ep: Path) -> tuple[Path, list[int]]:
    """trajectory/video.mp4 (the three cameras side by side, one frame per control step at 20 fps) and the step of
    each frame; made once."""
    tdir = ep / "trajectory"
    out, index = tdir / "video.mp4", tdir / "video_steps.json"
    with _lock:
        lock = _locks.setdefault(str(ep), threading.Lock())
    with lock:
        if out.exists() and index.exists():
            return out, json.loads(index.read_text())
        from PIL import Image

        meta = json.loads((tdir / "trajectory.json").read_text()) if (tdir / "trajectory.json").exists() else {}
        size = int(meta.get("size") or 256)
        tmp = tdir / "video.tmp.mp4"
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                                 f"{size * 3}x{size}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset",
                                 "veryfast", "-crf", "23", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(tmp)],
                                stdin=subprocess.PIPE)
        steps = []
        tile = Image.new("RGB", (size * 3, size))
        for z in _chunks(tdir):
            st, jpeg, offsets = z["step"], z["jpeg"], z["offsets"]
            for i in range(len(st)):
                for c in range(3):
                    k = i * 3 + c
                    tile.paste(Image.open(io.BytesIO(jpeg[offsets[k]:offsets[k + 1]].tobytes())).convert("RGB"),
                               (c * size, 0))
                proc.stdin.write(tile.tobytes())
                steps.append(int(st[i]))
        proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError("ffmpeg failed")
        tmp.replace(out)
        index.write_text(json.dumps(steps))
        return out, steps


def _cameras(ep: Path):
    """Per frame, the three cameras (None for records made before the poses were kept)."""
    poses, focals = [], []
    for z in _chunks(ep / "trajectory"):
        if "cam_pose" not in z.files:
            return None
        poses.append(z["cam_pose"])
        focals.append(z["cam_focal"])
    if not poses:
        return None
    return np.concatenate(poses), np.concatenate(focals)


def annotations(results: Path, run: str, name: str) -> dict:
    """What the harness aimed at or measured, projected into the cameras at every frame of the turn it belongs to:
    [{kind, label, turn, frames: {frame: {cam: [[u, v], ...]}}}]; the first point is the thing itself, the others
    the shape drawn with it (a box's corners, the hand, a heading)."""
    ep = results / run / name
    cams = _cameras(ep)
    if cams is None:
        return {"available": False, "items": [], "size": 256}
    poses, focals = cams
    _, steps = build_video(ep)
    steps = np.asarray(steps)
    meta_path = ep / "trajectory" / "trajectory.json"
    size = int((json.loads(meta_path.read_text()) if meta_path.exists() else {}).get("size") or 256)
    turns = turns_of(ep)
    events = _jsonl(ep / "events.jsonl")
    tcp = {}
    for row in _jsonl(ep / "states.jsonl"):
        tcp[int(row["step"])] = row["tcp"]

    def turn_of(t):
        return next((u for u in turns if u["t0"] <= t <= u["t1"]), None)

    items = []
    for e in events:
        kind = e.get("kind")
        pts, label = None, None
        if kind == "goto" and not e.get("dry_run") and e.get("target") is not None:
            pts, label = [e["target"]], "goto" + (f" grip {e['grip']}" if e.get("grip") is not None else "")
        elif kind in ("arc", "push_arc") and e.get("center") is not None and not e.get("dry_run"):
            c = np.asarray(e["center"], float)
            a = np.asarray(e.get("axis") or (0, 0, 1), float)
            pts, label = [c.tolist(), (c + 0.15 * a).tolist(), (c - 0.15 * a).tolist()], f"{kind} {e.get('angle', '')}"
        elif kind == "drive" and e.get("target") is not None:
            x, y, h = (float(v) for v in e["target"])
            pts, label = [[x, y, 0.0], [x + 0.3 * np.cos(h), y + 0.3 * np.sin(h), 0.0]], "drive"
        elif kind == "measure" and e.get("found") and e.get("center") is not None:
            c = np.asarray(e["center"], float)
            half = np.asarray(e.get("size") or (0.05, 0.05, 0.05), float) / 2
            corners = [(c + half * np.array(sg)).tolist() for sg in
                       [(a, b, d) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]]
            pts, label = [c.tolist()] + corners, str(e.get("target") or "thing").strip("'\"")
            kind = "thing"
        if pts is None:
            continue
        t = turn_of(float(e.get("t", 0.0)))
        if t is None or t["step_before"] is None:
            continue
        # a thing measured stays drawn through the next moving turn too (the motion that uses it)
        s0, s1 = t["step_before"], t["step_after"]
        if kind == "thing":
            later = [u for u in turns if u["cell"] > t["cell"] and u["moved"]]
            if later:
                s1 = max(s1, later[0]["step_after"])
        frames = {}
        for f in np.nonzero((steps >= s0) & (steps <= max(s0, s1)))[0]:
            per = {}
            hand = tcp.get(int(steps[f]))
            for ci, cam in enumerate(CAMS):
                camera = Camera(cam, float(focals[f][ci]), np.asarray(poses[f][ci], float), size, size)
                uv = []
                for p in pts + ([hand] if hand is not None and kind in ("goto", "arc", "push_arc") else []):
                    px = camera.pixel(np.asarray(p, float))
                    uv.append(None if px is None else [round(px[0], 1), round(px[1], 1)])
                if uv and uv[0] is not None:
                    per[cam] = uv
            if per:
                frames[int(f)] = per
        if frames:
            items.append({"kind": kind, "label": label, "turn": t["turn"], "cell": t["cell"], "frames": frames})
    return {"available": True, "items": items, "size": size}


# -- the server ---------------------------------------------------------------------------------------------
class Handler(BaseHTTPRequestHandler):
    results: Path = Path(".")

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
            if url.path == "/api/episode":
                return self._json(episode(self.results, *self._ep(q)))
            if url.path == "/api/video_steps":
                run, name = self._ep(q)
                return self._json(build_video(self.results / run / name)[1])
            if url.path == "/api/annotations":
                return self._json(annotations(self.results, *self._ep(q)))
            if url.path == "/video.mp4":
                run, name = self._ep(q)
                return self._file(build_video(self.results / run / name)[0], "video/mp4")
        except FileNotFoundError as exc:
            return self._send(str(exc).encode(), "text/plain", HTTPStatus.NOT_FOUND)
        except Exception as exc:  # noqa: BLE001
            return self._send(f"{type(exc).__name__}: {exc}".encode(), "text/plain", HTTPStatus.INTERNAL_SERVER_ERROR)
        self._send(b"not found", "text/plain", HTTPStatus.NOT_FOUND)

    def _file(self, path: Path, ctype: str):
        """A file, with the byte ranges a video element asks for when it seeks."""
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


PAGE = r"""<!doctype html><html><head><meta charset="utf-8"><title>HexaShell + System1 episodes</title>
<style>
:root{--s1:#2f6fdb;--s1bg:#e6efff;--ag:#e07b12;--agbg:#fff1e3;--ok:#1a8a3a;--bad:#c62828;--mut:#666;--bd:#ddd;--lk:#9e9e9e}
*{box-sizing:border-box} body{font:14px/1.4 system-ui,sans-serif;margin:0;color:#222;background:#fafafa}
header{padding:10px 16px;background:#fff;border-bottom:1px solid var(--bd);display:flex;gap:14px;align-items:center;flex-wrap:wrap}
h1{font-size:17px;margin:0} select{font:inherit;padding:3px 6px}
.pill{display:inline-block;padding:1px 8px;border-radius:9px;font-size:12px;color:#fff}
.s1{background:var(--s1)} .ag{background:var(--ag)} .lk{background:var(--lk)}
.ok{color:var(--ok);font-weight:700} .bad{color:var(--bad);font-weight:700}
#list{padding:10px 16px} table{border-collapse:collapse;width:100%;background:#fff}
th,td{border-bottom:1px solid #eee;padding:4px 8px;text-align:left;font-size:13px} th{background:#f3f3f3;position:sticky;top:0}
tr.row:hover{background:#f5f9ff;cursor:pointer} .bar{display:inline-block;height:8px;background:var(--s1);vertical-align:middle;border-radius:2px}
#view{display:none;padding:10px 16px} .cols{display:flex;gap:14px;align-items:flex-start}
.left{flex:0 0 780px;position:sticky;top:8px} .right{flex:1;min-width:400px;max-height:calc(100vh - 80px);overflow:auto}
.vwrap{position:relative;width:768px;height:256px} video{width:768px;height:256px;background:#000;display:block;border-radius:4px}
canvas#ov{position:absolute;left:0;top:0;width:768px;height:256px;pointer-events:none}
#now{margin:6px 0;padding:8px 10px;border-radius:6px;font-size:14px;min-height:46px;border:2px solid #ccc;background:#fff}
.ctl{display:flex;gap:4px;align-items:center;flex-wrap:wrap;margin-top:4px} button{font:inherit;padding:2px 8px;cursor:pointer}
#strip{display:flex;height:40px;margin-top:6px;border-radius:4px;overflow:hidden;background:#eee;position:relative;user-select:none}
#strip .tb{height:100%;border-right:1px solid #fff;cursor:pointer;color:#fff;font-size:11px;overflow:hidden;white-space:nowrap;padding:2px 3px;position:relative}
#strip .tb.cur{outline:3px solid #000;outline-offset:-3px} #strip .tb.ref{background:repeating-linear-gradient(45deg,#c62828,#c62828 4px,#e57373 4px,#e57373 8px)}
#head{position:absolute;top:0;width:2px;height:40px;background:#000;pointer-events:none}
.ticks{font-size:11px;color:var(--mut);display:flex;justify-content:space-between}
.card{background:#fff;border:1px solid var(--bd);border-left:6px solid var(--lk);border-radius:5px;margin:0 0 8px;padding:7px 9px;cursor:pointer}
.card.k-s1{border-left-color:var(--s1)} .card.k-ag{border-left-color:var(--ag)} .card.k-mix{border-left-color:#7b4ad9} .card.cur{outline:2px solid #000}
.card .top{display:flex;justify-content:space-between;font-size:12px;color:var(--mut);gap:6px}
.card .sg{font-size:14px;font-weight:600;margin:3px 0} .card .th{font-size:13px;color:#333;margin:3px 0;font-style:italic}
.judge{display:inline-block;padding:0 7px;border-radius:8px;font-size:11px;font-weight:600;border:1px solid}
.j-task_begin{color:#555;border-color:#999} .j-subgoal_complete{color:var(--ok);border-color:var(--ok)}
.j-subgoal_incomplete{color:#b8860b;border-color:#b8860b} .j-subgoal_failed{color:var(--bad);border-color:var(--bad)} .j-task_finish{color:#555;border-color:#555}
pre{white-space:pre-wrap;word-break:break-word;margin:4px 0;font:12px/1.35 ui-monospace,monospace;background:#f7f7f7;padding:5px;border-radius:3px}
pre.out{background:#fcfcf4;max-height:240px;overflow:auto} pre.err{background:#fff0f0;color:var(--bad)}
.hl-s1{background:var(--s1bg);color:var(--s1);font-weight:600}
details summary{font-size:12px;color:#666;cursor:pointer}
.facts{font-size:13px;margin:4px 0 8px} .note{font-size:12px;color:var(--mut)}
.legend{font-size:12px;color:#444}
</style></head><body>
<header><h1>HexaShell + System1</h1>
<span class="legend">Astra plans every turn; executed by <span class="pill s1">System1</span> <span class="pill ag">Harness</span> <span class="pill lk">looked only</span> · overlay: <b style="color:#e91e63">control</b> (goto / arc / drive) <b style="color:#00c853">perception</b> (measured)</span>
<span id="filters">run <select id="frun"></select> task <select id="ftask"></select> arm <select id="farm"></select>
result <select id="fok"><option value="">all</option><option value="1">success</option><option value="0">fail</option></select></span>
<button id="back" style="display:none">&larr; episodes</button></header>
<div id="list"><table><thead><tr><th>run</th><th>task</th><th>seed</th><th>arm</th><th>result</th><th>env steps</th>
<th>Astra replies</th><th>prompt tokens</th><th>System1 share of steps</th><th>subgoals by S1 / harness</th><th>turn format</th></tr></thead><tbody id="rows"></tbody></table></div>
<div id="view"><div class="facts" id="facts"></div><div class="cols"><div class="left">
<div class="vwrap"><video id="vid" muted preload="auto"></video><canvas id="ov" width="768" height="256"></canvas></div>
<div class="ctl"><button id="play">play</button><button data-r="1">1x</button><button data-r="2">2x</button><button data-r="4">4x</button><button data-r="8">8x</button>
<button id="prev">&laquo; turn</button><button id="next">turn &raquo;</button><label class="note"><input type="checkbox" id="ovon" checked> overlay</label>
<span class="note" id="ovnote"></span></div>
<div id="now">loading...</div>
<div id="strip"></div><div class="ticks"><span>0</span><span>Astra's turns (single click: jump · double click: play that turn's clip)</span><span id="t1"></span></div>
</div><div class="right"><div id="cards"></div></div></div></div>
<script>
const $=s=>document.querySelector(s); let ALL=[],EP=null,STEPS=[],ANN=[],CUR=-1,CLIP=null;
const esc=s=>String(s??'').replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const WHO={s1:['System1','var(--s1)'],agent:['Harness','var(--ag)']};
async function load(){ALL=await (await fetch('/api/episodes')).json();const opt=(id,v)=>{$(id).innerHTML='<option value="">all</option>'+[...new Set(v)].sort().map(x=>`<option>${esc(x)}</option>`).join('')};
 opt('#frun',ALL.map(e=>e.run));opt('#ftask',ALL.map(e=>e.task));opt('#farm',ALL.map(e=>e.arm));list();route();}
function list(){const f={run:$('#frun').value,task:$('#ftask').value,arm:$('#farm').value,ok:$('#fok').value};
 $('#rows').innerHTML=ALL.filter(e=>(!f.run||e.run==f.run)&&(!f.task||e.task==f.task)&&(!f.arm||e.arm==f.arm)&&(!f.ok||String(+e.success)==f.ok)).map(e=>e.error?`<tr><td>${esc(e.run)}</td><td colspan=10>${esc(e.episode)}: ${esc(e.error)}</td></tr>`:
 `<tr class="row" data-run="${esc(e.run)}" data-ep="${esc(e.episode)}"><td>${esc(e.run)}</td><td>${esc(e.task)}</td><td>${e.seed}</td><td>${esc(e.arm)}</td><td class="${e.success?'ok':'bad'}">${e.success?'success':'fail'}</td><td>${e.steps} / ${e.step_limit}</td><td>${e.replies}</td><td>${Math.round(e.prompt_tokens/1000)}k</td><td><span class="bar" style="width:${Math.round(e.s1_share*80)}px"></span> ${Math.round(e.s1_share*100)}%</td><td>${e.n_s1} / ${e.n_agent}</td><td>${e.turn_format?'yes':''}</td></tr>`).join('');
 document.querySelectorAll('tr.row').forEach(r=>r.onclick=()=>{location.hash=`#${r.dataset.run}/${r.dataset.ep}`});}
['#frun','#ftask','#farm','#fok'].forEach(id=>$(id).onchange=list);
window.onhashchange=route;$('#back').onclick=()=>{location.hash=''};
function route(){const h=location.hash.slice(1);if(!h){$('#view').style.display='none';$('#list').style.display='block';$('#filters').style.display='';$('#back').style.display='none';$('#vid').pause();return}
 const [run,ep]=h.split('/');show(run,ep);}
function kindOf(t){if(t.refused)return 'ref';const m=t.executed_by||[];if(!t.moved||!m.length)return 'lk';if(m.length>1)return 'mix';return m[0]==='s1'?'s1':'ag'}
function whoText(t){if(t.refused)return '<span class="pill" style="background:var(--bad)">refused: not run</span>';const m=t.executed_by||[];if(!t.moved||!m.length)return '<span class="pill lk">looked only</span>';return m.map(x=>`<span class="pill" style="background:${WHO[x][1]}">${WHO[x][0]}</span>`).join(' then ')}
const judge=j=>j?`<span class="judge j-${esc(j)}">${esc(j)}</span>`:'';
function hlOut(o){return esc(o).split('\n').map(l=>l.startsWith("S1 '")?`<span class="hl-s1">${l}</span>`:l).join('\n')}
async function show(run,ep){$('#list').style.display='none';$('#filters').style.display='none';$('#back').style.display='';$('#view').style.display='block';
 EP=await (await fetch(`/api/episode?run=${run}&ep=${ep}`)).json();const S=EP.summary,T=EP.tokens||{};
 $('#facts').innerHTML=`<b>${esc(S.task)}</b> seed ${S.seed} · run ${esc(run)} · arm <b>${esc(S.arm)}</b> · <span class="${S.success?'ok':'bad'}">${S.success?'SUCCESS':'FAIL'}</span> at step ${S.steps} (budget ${S.step_limit}) · ${S.replies} Astra replies · ${Math.round((T.prompt||0)/1000)}k prompt tokens (${Math.round((T.cached||0)/1000)}k cached) · ${esc(EP.settings.model)} (${esc(EP.settings.reasoning_effort)})<br>Instruction: <i>${esc(EP.instruction)}</i>${EP.finish&&EP.finish.summary?`<br><span class="${S.success?'ok':'bad'}">Astra's finish (${esc(EP.finish.status)}):</span> ${esc(EP.finish.summary)}`:''}`;
 const total=Math.max(1,S.steps), turns=EP.turns; $('#t1').textContent=total+' steps';
 const w=t=>Math.max(t.moved?(t.step_after-t.step_before):0,0)+total*0.004;
 const W=turns.reduce((a,t)=>a+w(t),0);
 $('#strip').innerHTML=turns.map((t,i)=>{const k=kindOf(t),bg={s1:'var(--s1)',ag:'var(--ag)',mix:'#7b4ad9',lk:'var(--lk)',ref:''}[k];return `<div class="tb ${k==='ref'?'ref':''}" data-i="${i}" style="width:${100*w(t)/W}%;background:${bg}" title="turn ${t.turn}: ${esc(t.subgoal||'')}">${t.turn}</div>`}).join('')+'<div id="head"></div>';
 $('#cards').innerHTML=turns.map((t,i)=>{const k=kindOf(t);return `<div class="card k-${k==='ref'||k==='lk'?'lk':k}" data-i="${i}" id="card${i}">
  <div class="top"><span><b>Turn ${t.turn}</b> ${judge(t.judge)} ${whoText(t)}</span><span>steps ${t.step_before}&rarr;${t.step_after}${t.prompt_tokens?' · '+Math.round(t.prompt_tokens/1000)+'k in':''}</span></div>
  ${t.subgoal?`<div class="sg">${esc(t.subgoal)}</div>`:''}${t.thought?`<div class="th">${esc(t.thought)}</div>`:''}
  ${t.judged_after?`<div class="note">judged by the next turn: ${judge(t.judged_after)}</div>`:''}
  ${t.error?`<pre class="err">${esc(t.error)}</pre>`:''}
  <details><summary>code</summary><pre>${esc(t.code)}</pre></details>
  ${t.output?`<details ${t.calls.includes('s1')?'open':''}><summary>output</summary><pre class="out">${hlOut(t.output)}</pre></details>`:''}</div>`}).join('');
 const bind=el=>{let tm=null;el.onclick=e=>{if(e.target.closest('details'))return;clearTimeout(tm);tm=setTimeout(()=>jump(+el.dataset.i),220)};
  el.ondblclick=e=>{if(e.target.closest('details'))return;clearTimeout(tm);clip(+el.dataset.i)}};
 document.querySelectorAll('#strip .tb,.card').forEach(bind);
 CUR=-1;CLIP=null;$('#now').textContent='making the video (first open only)...';
 STEPS=await (await fetch(`/api/video_steps?run=${run}&ep=${ep}`)).json();const v=$('#vid');v.src=`/video.mp4?run=${run}&ep=${ep}`;
 const a=await (await fetch(`/api/annotations?run=${run}&ep=${ep}`)).json();ANN=a.items;
 $('#ovnote').textContent=a.available?`${ANN.length} harness annotations`:'(no camera poses in this record: no overlay)';tick();}
function frameOf(step){let i=STEPS.findIndex(s=>s>=step);return i<0?STEPS.length-1:i}
function seekStep(step){$('#vid').currentTime=(frameOf(step)+.5)/20}
function jump(i){CLIP=null;const t=EP.turns[i];$('#vid').pause();seekStep(t.step_before??0);mark(i)}
function clip(i){const t=EP.turns[i];seekStep(t.step_before??0);CLIP={i,end:t.moved?t.step_after:t.step_before};mark(i);if(t.moved)$('#vid').play()}
function mark(i){if(i===CUR)return;CUR=i;document.querySelectorAll('#strip .tb').forEach((b,j)=>b.classList.toggle('cur',j===i));document.querySelectorAll('.card').forEach((b,j)=>b.classList.toggle('cur',j===i));
 const c=$('#card'+i);if(c)c.scrollIntoView({block:'nearest',behavior:'smooth'});const t=EP.turns[i];if(!t)return;
 $('#now').style.borderColor={s1:'var(--s1)',ag:'var(--ag)',mix:'#7b4ad9',lk:'#ccc',ref:'var(--bad)'}[kindOf(t)];
 $('#now').innerHTML=`<b>Turn ${t.turn}</b> ${judge(t.judge)} ${whoText(t)} &nbsp;<b>${esc(t.subgoal||'')}</b>${t.thought?`<div class="th" style="font-size:13px;color:#444;font-style:italic">${esc(t.thought)}</div>`:''}`}
function turnAt(step){const T=EP.turns;let best=-1;for(let i=0;i<T.length;i++){const t=T[i];if(t.step_before==null)continue;if(t.moved&&step>=t.step_before&&step<t.step_after)return i;if(t.step_before<=step)best=i}return best}
function draw(f){const c=$('#ov'),g=c.getContext('2d');g.clearRect(0,0,768,256);if(!$('#ovon').checked)return;
 for(const a of ANN){const per=a.frames[f];if(!per)continue;const col=a.kind==='thing'?'#00c853':'#e91e63';g.strokeStyle=col;g.fillStyle=col;g.lineWidth=2;g.font='11px system-ui';
  ['left','right','wrist'].forEach((cam,ci)=>{const uv=per[cam];if(!uv)return;const ox=256*ci,P=uv.map(p=>p&&[p[0]+ox,p[1]]);const p0=P[0];
   if(a.kind==='thing'){const cs=P.slice(1).filter(Boolean);if(cs.length){const xs=cs.map(p=>p[0]),ys=cs.map(p=>p[1]);g.strokeRect(Math.min(...xs),Math.min(...ys),Math.max(...xs)-Math.min(...xs),Math.max(...ys)-Math.min(...ys))}
    g.beginPath();g.arc(p0[0],p0[1],3,0,7);g.fill();g.fillText(a.label,p0[0]+5,p0[1]-5);return}
   g.beginPath();g.moveTo(p0[0]-6,p0[1]);g.lineTo(p0[0]+6,p0[1]);g.moveTo(p0[0],p0[1]-6);g.lineTo(p0[0],p0[1]+6);g.stroke();
   if(a.kind==='drive'&&P[1]){g.beginPath();g.moveTo(p0[0],p0[1]);g.lineTo(P[1][0],P[1][1]);g.stroke()}
   if((a.kind==='arc'||a.kind==='push_arc')&&P[1]&&P[2]){g.setLineDash([4,3]);g.beginPath();g.moveTo(P[1][0],P[1][1]);g.lineTo(P[2][0],P[2][1]);g.stroke();g.setLineDash([])}
   const hand=P[P.length-1];if(a.kind!=='drive'&&hand&&P.length>(a.kind==='goto'?1:3)){g.setLineDash([3,3]);g.beginPath();g.moveTo(hand[0],hand[1]);g.lineTo(p0[0],p0[1]);g.stroke();g.setLineDash([])}
   g.fillText(a.label,p0[0]+7,p0[1]+12)})}}
function tick(){if(!EP)return;const v=$('#vid'),f=Math.min(STEPS.length-1,Math.max(0,Math.floor(v.currentTime*20))),st=STEPS[f]??0;
 const i=turnAt(st);if(i>=0)mark(i);if(CLIP&&st>=CLIP.end){v.pause();CLIP=null}
 const strip=$('#strip'),h=$('#head'),blk=strip.querySelector(`.tb[data-i="${CUR}"]`);
 if(h&&blk&&EP.turns[CUR]){const t=EP.turns[CUR],span=t.moved?Math.max(1,t.step_after-t.step_before):1,fr=t.moved?Math.min(1,Math.max(0,(st-t.step_before)/span)):0;h.style.left=(blk.offsetLeft+fr*blk.offsetWidth)+'px'}
 $('#play').textContent=v.paused?'play':'pause';draw(f);requestAnimationFrame(tick)}
$('#play').onclick=()=>{const v=$('#vid');CLIP=null;v.paused?v.play():v.pause()};
document.querySelectorAll('button[data-r]').forEach(b=>b.onclick=()=>{$('#vid').playbackRate=+b.dataset.r});
$('#prev').onclick=()=>jump(Math.max(0,CUR-1));$('#next').onclick=()=>jump(Math.min(EP.turns.length-1,CUR+1));
load();
</script></body></html>"""


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--results", type=Path, default=ROOT / "results")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8095)
    a = ap.parse_args()
    Handler.results = a.results.resolve()
    server = ThreadingHTTPServer((a.host, a.port), Handler)
    print(f"serving {Handler.results} on http://{a.host}:{a.port}/", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
