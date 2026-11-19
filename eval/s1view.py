"""A local website to look at HexaShell + System1 episodes: the video, who moved (System1 or the harness), the
subgoal of every step, and the model's cells aligned with them.

    .venvs/policy/bin/python eval/s1view.py --results /home/yinpeidai/HexaShell-s1/results [--port 8095]
    # then open http://127.0.0.1:8095/  (over SSH: ssh -L 8095:127.0.0.1:8095 <host>)

Every episode recorded with subgoal labels (s1 on, or subgoal_labels on) has a per-step record in trajectory/
(the three cameras at 256 px); its video is made from that the first time it is opened (ffmpeg, H.264) and kept
as trajectory/video.mp4.  The steps (who moved, subgoal, what came next) come from scripts/s1_steps.py.
Standard library, numpy and PIL; binds 127.0.0.1 unless --host says otherwise.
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

FPS = 20
NAME = re.compile(r"^[A-Za-z0-9_.\-]+$")
_video_locks: dict[str, threading.Lock] = {}
_lock = threading.Lock()


# -- data ------------------------------------------------------------------------------------------------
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
            out.append({"run": run.name, "episode": ep.name, "task": summary["task"], "seed": summary["seed"],
                        "arm": summary["arm"], "success": summary["success"], "steps": summary["steps"],
                        "step_limit": summary["step_limit"], "replies": summary["replies"],
                        "prompt_tokens": int(tok.get("prompt") or 0),
                        "s1_share": round(summary["s1_steps"] / max(1, summary["labelled_steps"]), 3),
                        "n_s1": sum(1 for r in rows if r["by"] == "s1"),
                        "n_agent": sum(1 for r in rows if r["by"] != "s1")})
    return out


def episode(results: Path, run: str, name: str) -> dict:
    ep = results / run / name
    summary, rows = s1_steps.episode_steps(ep)
    result = json.loads((ep / "result.json").read_text())
    cells = []
    for line in (ep / "cells.jsonl").read_text().splitlines():
        c = json.loads(line)
        cells.append({"cell": c["cell"], "turn": c.get("turn"), "code": c.get("code") or "",
                      "output": c.get("output") or "", "error": c.get("error") or "",
                      "step_before": c.get("step_before"), "step_after": c.get("step_after"),
                      "seconds": c.get("seconds"),
                      "calls": [k.get("name") for k in c.get("calls") or []]})
    replies = {}
    for line in (ep / "events.jsonl").read_text().splitlines():
        e = json.loads(line)
        if e.get("kind") == "reply":
            u = e.get("usage") or {}
            replies[e.get("turn")] = {"prompt": u.get("prompt"), "completion": u.get("completion"),
                                      "cached": u.get("cached"), "seconds": e.get("seconds")}
    for c in cells:
        c["reply"] = replies.get(c["turn"])
    return {"summary": {k: v for k, v in summary.items() if k != "tokens"}, "tokens": summary.get("tokens"),
            "instruction": result.get("instruction"), "finish": result.get("finish"), "end": result.get("end"),
            "card": result.get("card"), "settings": {k: (result.get("settings") or {}).get(k) for k in
                                                    ("model", "reasoning_effort", "s1", "skills", "subgoal_labels")},
            "segments": rows, "cells": cells, "video": (ep / "trajectory" / "video_steps.json").exists()}


def _chunks(tdir: Path):
    for path in sorted(glob.glob(str(tdir / "steps_*.npz"))):
        z = np.load(path)
        yield z["step"], z["jpeg"], z["offsets"]


def build_video(ep: Path) -> tuple[Path, list[int]]:
    """trajectory/video.mp4 (the three cameras side by side, one frame per control step at 20 fps) and the step
    of each frame; made once."""
    tdir = ep / "trajectory"
    out, index = tdir / "video.mp4", tdir / "video_steps.json"
    key = str(ep)
    with _lock:
        lock = _video_locks.setdefault(key, threading.Lock())
    with lock:
        if out.exists() and index.exists():
            return out, json.loads(index.read_text())
        from PIL import Image

        meta = json.loads((tdir / "trajectory.json").read_text()) if (tdir / "trajectory.json").exists() else {}
        size = int(meta.get("size") or 256)
        ncam = len(meta.get("cams") or ["left", "right", "wrist"])
        tmp = tdir / "video.tmp.mp4"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
               f"{size * ncam}x{size}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
               "-crf", "23", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(tmp)]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        steps = []
        tile = Image.new("RGB", (size * ncam, size))
        for st, jpeg, offsets in _chunks(tdir):
            for i in range(len(st)):
                for c in range(ncam):
                    k = i * ncam + c
                    im = Image.open(io.BytesIO(jpeg[offsets[k]:offsets[k + 1]].tobytes())).convert("RGB")
                    tile.paste(im, (c * size, 0))
                proc.stdin.write(tile.tobytes())
                steps.append(int(st[i]))
        proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError("ffmpeg failed")
        tmp.replace(out)
        index.write_text(json.dumps(steps))
        return out, steps


# -- the server ------------------------------------------------------------------------------------------
class Handler(BaseHTTPRequestHandler):
    results: Path = Path(".")

    def log_message(self, fmt, *args):  # quiet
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
                run, name = self._ep(q)
                return self._json(episode(self.results, run, name))
            if url.path == "/api/video_steps":
                run, name = self._ep(q)
                _, steps = build_video(self.results / run / name)
                return self._json(steps)
            if url.path == "/video.mp4":
                run, name = self._ep(q)
                path, _ = build_video(self.results / run / name)
                return self._file(path, "video/mp4")
        except FileNotFoundError as exc:
            return self._send(str(exc).encode(), "text/plain", HTTPStatus.NOT_FOUND)
        except Exception as exc:  # noqa: BLE001
            return self._send(f"{type(exc).__name__}: {exc}".encode(), "text/plain", HTTPStatus.INTERNAL_SERVER_ERROR)
        self._send(b"not found", "text/plain", HTTPStatus.NOT_FOUND)

    def _file(self, path: Path, ctype: str):
        """A file, with the byte ranges a video element asks for when it seeks."""
        size = path.stat().st_size
        rng = self.headers.get("Range")
        m = re.match(r"bytes=(\d*)-(\d*)", rng or "")
        if m:
            start = int(m.group(1)) if m.group(1) else 0
            end = int(m.group(2)) if m.group(2) else size - 1
            end = min(end, size - 1)
            with open(path, "rb") as f:
                f.seek(start)
                body = f.read(end - start + 1)
            return self._send(body, ctype, HTTPStatus.PARTIAL_CONTENT,
                              {"Content-Range": f"bytes {start}-{end}/{size}", "Accept-Ranges": "bytes"})
        self._send(path.read_bytes(), ctype, extra={"Accept-Ranges": "bytes"})


PAGE = r"""<!doctype html><html><head><meta charset="utf-8"><title>HexaShell + System1 episodes</title>
<style>
:root{--s1:#2f6fdb;--s1bg:#e6efff;--ag:#e07b12;--agbg:#fff1e3;--ok:#1a8a3a;--bad:#c62828;--mut:#666;--bd:#ddd}
*{box-sizing:border-box} body{font:14px/1.4 system-ui,sans-serif;margin:0;color:#222;background:#fafafa}
header{padding:10px 16px;background:#fff;border-bottom:1px solid var(--bd);display:flex;gap:14px;align-items:center;flex-wrap:wrap}
h1{font-size:17px;margin:0} select,input{font:inherit;padding:3px 6px}
.legend span{display:inline-block;padding:1px 8px;border-radius:9px;margin-right:6px;font-size:12px}
.s1{background:var(--s1);color:#fff} .ag{background:var(--ag);color:#fff} .un{background:#999;color:#fff}
#list{padding:10px 16px} table{border-collapse:collapse;width:100%;background:#fff}
th,td{border-bottom:1px solid #eee;padding:4px 8px;text-align:left;font-size:13px} th{background:#f3f3f3;position:sticky;top:0}
tr.row:hover{background:#f5f9ff;cursor:pointer} .ok{color:var(--ok);font-weight:600} .bad{color:var(--bad);font-weight:600}
.bar{display:inline-block;height:8px;background:var(--s1);vertical-align:middle;border-radius:2px}
#view{display:none;padding:10px 16px} .cols{display:flex;gap:14px;align-items:flex-start}
.left{flex:0 0 780px;position:sticky;top:8px} .right{flex:1;min-width:380px;max-height:calc(100vh - 90px);overflow:auto}
video{width:768px;background:#000;display:block;border-radius:4px}
#now{margin:6px 0;padding:8px 10px;border-radius:6px;font-size:15px;min-height:42px;border:2px solid #ccc;background:#fff}
#now .who{font-weight:700;margin-right:8px;padding:2px 9px;border-radius:9px;color:#fff}
#timeline{position:relative;height:34px;background:#eee;border-radius:4px;overflow:hidden;cursor:pointer;margin-top:4px}
#timeline .seg{position:absolute;top:0;height:22px;border-right:1px solid #fff}
#timeline .cell{position:absolute;top:22px;height:12px;border-left:1px solid #555;opacity:.6}
#timeline .head{position:absolute;top:0;width:2px;height:34px;background:#000}
.ticks{font-size:11px;color:var(--mut);display:flex;justify-content:space-between}
.cellbox{background:#fff;border:1px solid var(--bd);border-left:5px solid #bbb;border-radius:4px;margin:0 0 8px;padding:6px 8px}
.cellbox.cur{outline:2px solid #000} .cellbox.k-s1{border-left-color:var(--s1)} .cellbox.k-ag{border-left-color:var(--ag)}
.cellbox.k-look{border-left-color:#bbb}
.cellhead{font-size:12px;color:var(--mut);cursor:pointer;display:flex;justify-content:space-between}
pre{white-space:pre-wrap;word-break:break-word;margin:4px 0;font:12px/1.35 ui-monospace,monospace;background:#f7f7f7;padding:5px;border-radius:3px}
pre.out{background:#fcfcf4;max-height:220px;overflow:auto} pre.err{background:#fff0f0;color:var(--bad)}
.hl-s1{background:var(--s1bg);color:var(--s1);font-weight:600} .hl-sg{background:var(--agbg);color:#9a4d00;font-weight:600}
.s1line{color:var(--s1);font-weight:600}
#segs td.s1c{color:var(--s1);font-weight:600} #segs td.agc{color:var(--ag);font-weight:600}
#segs tr.cur{background:#fffbd6} #segs tr{cursor:pointer}
.facts{font-size:13px;color:#333;margin:4px 0 8px} .facts b{font-weight:600}
button{font:inherit;padding:2px 8px;cursor:pointer}
.next-moved_on,.next-task_done{color:var(--ok)} .next-continued,.next-retried{color:#b8860b} .next-taken_over,.next-ended{color:var(--bad)}
</style></head><body>
<header><h1>HexaShell + System1</h1>
<span class="legend">Astra plans every subgoal; executed by: <span class="s1">System1 (robot.s1)</span><span class="ag">Harness (Astra's own motion calls)</span><span class="un">no subgoal</span></span>
<span id="filters">run <select id="frun"></select> task <select id="ftask"></select> arm <select id="farm"></select>
result <select id="fok"><option value="">all</option><option value="1">success</option><option value="0">fail</option></select></span>
<button id="back" style="display:none">&larr; episodes</button></header>
<div id="list"><table><thead><tr><th>run</th><th>task</th><th>seed</th><th>arm</th><th>result</th><th>env steps</th>
<th>Astra replies</th><th>prompt tokens</th><th>System1 share of steps</th><th>subgoals executed by S1 / harness</th></tr></thead><tbody id="rows"></tbody></table></div>
<div id="view"><div class="facts" id="facts"></div><div class="cols"><div class="left">
<video id="vid" controls muted preload="auto"></video>
<div id="now">loading video (made on first open, ~10-40 s)...</div>
<div><button data-r="1">1x</button><button data-r="2">2x</button><button data-r="4">4x</button><button data-r="8">8x</button>
<button id="prevseg">&laquo; step</button><button id="nextseg">step &raquo;</button></div>
<div id="timeline"></div><div class="ticks"><span id="t0">0</span><span>subgoals (top, by mover) and Astra's cells (ticks below)</span><span id="t1"></span></div>
<h3 style="margin:12px 0 4px;font-size:14px">Subgoals issued by Astra, in order (and Astra's judgement after each)</h3>
<div style="max-height:300px;overflow:auto"><table id="segs"><thead><tr><th>#</th><th>issued in</th><th>subgoal (Astra)</th><th>executed by</th><th>env steps</th><th>System1 stop</th><th>Astra's judgement after it</th></tr></thead><tbody></tbody></table></div>
</div><div class="right"><h3 style="margin:0 0 6px;font-size:14px">Astra's turns (the planner: each reply is one cell; the S1 result it saw is in the output)</h3><div id="cells"></div></div></div></div>
<script>
const $=s=>document.querySelector(s); let ALL=[], EP=null, STEPS=[], CUR={seg:-1,cell:-1};
const esc=s=>String(s??'').replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const NEXT={moved_on:'judged done → next subgoal',task_done:'task done (env success)',continued:'judged partway → "continue to …"',retried:'judged failed → "… again"',taken_over:'took the step over (other executor)',ended:'episode ended in this step'};
async function load(){ALL=await (await fetch('/api/episodes')).json(); const opt=(id,vals)=>{$(id).innerHTML='<option value="">all</option>'+[...new Set(vals)].sort().map(v=>`<option>${esc(v)}</option>`).join('')};
 opt('#frun',ALL.map(e=>e.run)); opt('#ftask',ALL.map(e=>e.task)); opt('#farm',ALL.map(e=>e.arm)); list(); route();}
function list(){const f={run:$('#frun').value,task:$('#ftask').value,arm:$('#farm').value,ok:$('#fok').value};
 $('#rows').innerHTML=ALL.filter(e=>(!f.run||e.run==f.run)&&(!f.task||e.task==f.task)&&(!f.arm||e.arm==f.arm)&&(!f.ok||String(+e.success)==f.ok)).map(e=>e.error?`<tr><td>${esc(e.run)}</td><td colspan=9>${esc(e.episode)}: ${esc(e.error)}</td></tr>`:
 `<tr class="row" data-run="${esc(e.run)}" data-ep="${esc(e.episode)}"><td>${esc(e.run)}</td><td>${esc(e.task)}</td><td>${e.seed}</td><td>${esc(e.arm)}</td><td class="${e.success?'ok':'bad'}">${e.success?'success':'fail'}</td><td>${e.steps} / ${e.step_limit}</td><td>${e.replies}</td><td>${Math.round(e.prompt_tokens/1000)}k</td><td><span class="bar" style="width:${Math.round(e.s1_share*80)}px"></span> ${Math.round(e.s1_share*100)}%</td><td>${e.n_s1} / ${e.n_agent}</td></tr>`).join('');
 document.querySelectorAll('tr.row').forEach(r=>r.onclick=()=>{location.hash=`#${r.dataset.run}/${r.dataset.ep}`});}
['#frun','#ftask','#farm','#fok'].forEach(id=>$(id).onchange=list);
window.onhashchange=route; $('#back').onclick=()=>{location.hash=''};
function route(){const h=location.hash.slice(1); if(!h){$('#view').style.display='none';$('#list').style.display='';$('#filters').style.display='';$('#back').style.display='none';$('#vid').pause();return}
 const [run,ep]=h.split('/'); show(run,ep);}
const who=b=>b==='s1'?['System1','var(--s1)','s1c']:['Harness','var(--ag)','agc'];
function hlCode(code){return esc(code).split('\n').map(l=>/robot\.s1\(|\bs1\(|\bstep\(|\bs\('/.test(l)?`<span class="s1line">${l}</span>`:l).join('\n')
  .replace(/(subgoal\s*=\s*['"][^'"]*['"])/g,'<span class="hl-sg">$1</span>').replace(/(robot\.subgoal\([^)]*\))/g,'<span class="hl-sg">$1</span>');}
function hlOut(out){return esc(out).split('\n').map(l=>l.startsWith("S1 '")?`<span class="hl-s1">${l}</span>`:l).join('\n');}
async function show(run,ep){$('#list').style.display='none';$('#filters').style.display='none';$('#back').style.display='';$('#view').style.display='block';
 EP=await (await fetch(`/api/episode?run=${run}&ep=${ep}`)).json(); const S=EP.summary, T=EP.tokens||{};
 $('#facts').innerHTML=`<b>${esc(S.task)}</b> seed ${S.seed} · run ${esc(run)} · arm <b>${esc(S.arm)}</b> · <span class="${S.success?'ok':'bad'}">${S.success?'SUCCESS':'FAIL'}</span> at step ${S.steps}/${S.step_limit} · ${S.replies} Astra replies · ${Math.round((T.prompt||0)/1000)}k prompt tokens (${Math.round((T.cached||0)/1000)}k cached) · model ${esc(EP.settings.model)} (${esc(EP.settings.reasoning_effort)})<br>Instruction: <i>${esc(EP.instruction)}</i>${EP.finish&&EP.finish.summary?`<br>Astra's finish: ${esc(EP.finish.status)} - ${esc(EP.finish.summary)}`:''}`;
 const lim=S.step_limit||S.steps||1; const tl=$('#timeline'); tl.innerHTML='';
 EP.segments.forEach((g,i)=>{const d=document.createElement('div'); d.className='seg'; d.style.left=(100*g.start/lim)+'%'; d.style.width=Math.max(.15,100*g.steps/lim)+'%'; d.style.background=who(g.by)[1]; d.title=`${who(g.by)[0]}: ${g.subgoal} (${g.steps} steps)`; d.onclick=e=>{e.stopPropagation();seek(g.start)}; tl.appendChild(d)});
 EP.cells.forEach(c=>{if(c.step_before==null)return; const d=document.createElement('div'); d.className='cell'; d.style.left=(100*c.step_before/lim)+'%'; d.title=`cell ${c.cell}`; tl.appendChild(d)});
 const hd=document.createElement('div'); hd.className='head'; hd.id='head'; tl.appendChild(hd);
 tl.onclick=e=>{const r=tl.getBoundingClientRect(); seek(Math.round(lim*(e.clientX-r.left)/r.width))}; $('#t1').textContent=lim+' steps';
 $('#segs tbody').innerHTML=EP.segments.map((g,i)=>{const w=who(g.by), s1=g.s1||{}; const c=issuer(g); return `<tr data-i="${i}"><td>${i+1}</td><td>${c?'turn '+c.turn:''}</td><td>${esc(g.subgoal)}${g.kind!=='first'?` <i>(${g.kind})</i>`:''}</td><td class="${w[2]}">${w[0]}</td><td>${g.steps}</td><td>${g.by==='s1'?esc((s1.stop||'')+(s1.progress!=null?' '+s1.progress:'')):''}</td><td class="next-${g.next}">${NEXT[g.next]||g.next}</td></tr>`}).join('');
 document.querySelectorAll('#segs tbody tr').forEach(r=>r.onclick=()=>seek(EP.segments[+r.dataset.i].start));
 $('#cells').innerHTML=EP.cells.map((c,i)=>{const moved=c.step_after!=null&&c.step_before!=null&&c.step_after!==c.step_before; const s1=c.calls.includes('s1');
  const k=s1?'k-s1':(moved?'k-ag':'k-look'); const tag=s1?'<span class="s1" style="padding:0 6px;border-radius:8px">issued a System1 step</span>':(moved?'<span class="ag" style="padding:0 6px;border-radius:8px">moved with its own calls</span>':'<span class="un" style="padding:0 6px;border-radius:8px">looked / measured only</span>');
  const r=c.reply||{}; return `<div class="cellbox ${k}" id="cell${i}"><div class="cellhead" data-i="${i}"><span><b>Astra turn ${c.turn}</b> ${tag} &nbsp;cell ${c.cell} · steps ${c.step_before}&rarr;${c.step_after}</span><span>${r.prompt?Math.round(r.prompt/1000)+'k in':''}</span></div>
  <pre>${hlCode(c.code)}</pre>${c.output?`<details ${s1||c.error?'open':''}><summary style="font-size:12px;color:#666">output</summary><pre class="out">${hlOut(c.output)}</pre></details>`:''}${c.error?`<pre class="err">${esc(c.error)}</pre>`:''}</div>`}).join('');
 document.querySelectorAll('.cellhead').forEach(h=>h.onclick=()=>{const c=EP.cells[+h.dataset.i]; if(c.step_before!=null)seek(c.step_before)});
 CUR={seg:-1,cell:-1}; $('#now').textContent='making the video (first open only)...';
 STEPS=await (await fetch(`/api/video_steps?run=${run}&ep=${ep}`)).json(); const v=$('#vid'); v.src=`/video.mp4?run=${run}&ep=${ep}`; v.playbackRate=1; tick();}
function issuer(g){return EP.cells.find(c=>c.step_before!=null&&c.step_before<=g.start&&(g.start<c.step_after||c.step_before===c.step_after&&c.step_before===g.start))||EP.cells.filter(c=>c.step_before!=null&&c.step_before<=g.start).pop()}
function stepAt(t){return STEPS.length?STEPS[Math.min(STEPS.length-1,Math.max(0,Math.floor(t*20)))]:0}
function seek(step){let i=STEPS.findIndex(s=>s>=step); if(i<0)i=STEPS.length-1; $('#vid').currentTime=(i+.5)/20;}
function tick(){if(!EP)return; const v=$('#vid'), st=stepAt(v.currentTime), lim=EP.summary.step_limit||1;
 const h=$('#head'); if(h)h.style.left=(100*st/lim)+'%';
 const si=EP.segments.findIndex(g=>st>=g.start&&st<g.start+Math.max(1,g.steps));
 if(si!==CUR.seg){CUR.seg=si; document.querySelectorAll('#segs tbody tr').forEach((r,i)=>r.classList.toggle('cur',i===si)); const g=EP.segments[si];
  if(g){const w=who(g.by); $('#now').style.borderColor=w[1]; const c=issuer(g); $('#now').innerHTML=`<span style="color:#666;font-size:13px">Astra's subgoal${c?' (turn '+c.turn+')':''}:</span> <b>${esc(g.subgoal)}</b> &nbsp;<span style="color:#666;font-size:13px">executed by</span> <span class="who" style="background:${w[1]}">${w[0]}</span> <span style="color:#666;font-size:13px">· step ${st} / ${lim}</span>`;
   const row=document.querySelector(`#segs tbody tr[data-i="${si}"]`); if(row)row.scrollIntoView({block:'nearest'})}
  else{$('#now').style.borderColor='#ccc'; $('#now').innerHTML=`<span class="who" style="background:#999">no subgoal</span> <span style="color:#666">step ${st}</span>`}}
 const ci=EP.cells.findIndex(c=>c.step_before!=null&&st>=c.step_before&&st<c.step_after);
 if(ci!==CUR.cell&&ci>=0){CUR.cell=ci; document.querySelectorAll('.cellbox').forEach((b,i)=>b.classList.toggle('cur',i===ci)); const b=$('#cell'+ci); if(b&&!$('#vid').paused)b.scrollIntoView({block:'nearest',behavior:'smooth'})}
 requestAnimationFrame(tick);}
document.querySelectorAll('button[data-r]').forEach(b=>b.onclick=()=>{$('#vid').playbackRate=+b.dataset.r});
$('#prevseg').onclick=()=>{const i=Math.max(0,CUR.seg-1); if(EP.segments[i])seek(EP.segments[i].start)};
$('#nextseg').onclick=()=>{const i=Math.min(EP.segments.length-1,CUR.seg+1); if(EP.segments[i])seek(EP.segments[i].start)};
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
