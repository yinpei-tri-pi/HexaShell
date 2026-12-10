"""A static page of plain HexaShell episodes, reply by reply: the model's reasoning summary, its code cell, the cell's
output, the pictures it was shown next, and each reply's tokens and seconds. Two runs of the same episodes side by
side (e.g. Claude Opus 5.5 and GPT-6.2-Astra).

    python3 eval/replyview.py --run "Opus 5.5=results/opus55_debug" --run "GPT-6.2-Astra=results/hexa_target5" \
        --episodes CloseFridge:30,GetToastedBread:40 --out ~/selfimprove/site/opus_debug

Standard library only. Pictures are copied next to the page; everything else is read from events.jsonl, cells.jsonl
and transcript.json.
"""

from __future__ import annotations

import argparse
import ast
import glob
import html
import json
import shutil
from pathlib import Path


def record(run: Path, task: str, seed: int) -> Path | None:
    """The episode's record: the last one without errors, else the last."""
    recs = sorted(Path(p).parent for p in glob.glob(f"{run}/{task}_s{seed}-*/result.json"))
    good = [r for r in recs if not json.loads((r / "result.json").read_text()).get("errors")]
    return (good or recs or [None])[-1]


def parse(value):
    if isinstance(value, str):
        try:
            return ast.literal_eval(value)
        except (ValueError, SyntaxError):
            return value
    return value


def turns(rec: Path) -> tuple[dict, list[dict]]:
    result = json.loads((rec / "result.json").read_text())
    replies = [json.loads(line) for line in open(rec / "events.jsonl")]
    replies = [e for e in replies if e.get("kind") == "reply"]
    cells = [json.loads(line) for line in open(rec / "cells.jsonl")] if (rec / "cells.jsonl").exists() else []
    by_turn: dict[int, list[dict]] = {}
    for c in cells:
        by_turn.setdefault(int(c.get("turn") or 0), []).append(c)
    pictures: dict[int, list[tuple[str, str]]] = {}
    transcript = json.loads((rec / "transcript.json").read_text())
    k = 0
    for m in transcript:
        if m.get("role") == "assistant":
            k += 1
        elif m.get("role") == "user" and isinstance(m.get("content"), list):
            label = ""
            for part in m["content"]:
                part = parse(part) if isinstance(part, str) else part
                if part.get("type") == "text" and str(part.get("text", "")).startswith("[picture"):
                    label = part["text"]
                elif part.get("type") == "picture":
                    p = parse(part.get("file")) if isinstance(part.get("file"), str) else part.get("file")
                    pictures.setdefault(k, []).append((str(p), label))
    out = []
    for i, r in enumerate(replies, 1):
        out.append({"turn": i, "reasoning": r.get("reasoning") or "", "text": r.get("text") or "",
                    "usage": r.get("usage") or {}, "seconds": r.get("seconds"), "cells": by_turn.get(i, []),
                    "pictures": pictures.get(i, [])})
    return result, out


def column(name: str, rec: Path | None, media: Path, prefix: str) -> str:
    if rec is None:
        return f"<div class='col'><h3>{html.escape(name)}</h3><p class='muted'>no record</p></div>"
    result, ts = turns(rec)
    tok = result.get("tokens") or {}
    head = (f"<h3>{html.escape(name)} <span class='{'ok' if result.get('success') else 'no'}'>"
            f"{'success' if result.get('success') else html.escape(str(result.get('end')))}</span></h3>"
            f"<p class='muted'>{len(ts)} replies · {result.get('step')} / {result.get('step_limit')} steps · "
            f"{result.get('seconds', 0):.0f} s · prompt {tok.get('prompt', 0):,} (cached {tok.get('cached', 0):,}) · "
            f"output {tok.get('completion', 0):,} (reasoning {tok.get('reasoning', 0):,})</p>")
    body = []
    for t in ts:
        u = t["usage"]
        meta = (f"prompt {u.get('prompt', 0):,} · cached {u.get('cached', 0):,} · out {u.get('completion', 0):,} · "
                f"reasoning {u.get('reasoning', 0):,} · {t['seconds'] or 0:.1f} s")
        parts = [f"<div class='turn'><div class='th'><b>Reply {t['turn']}</b><span class='muted'>{meta}</span></div>"]
        if t["reasoning"].strip():
            parts.append(f"<div class='label'>reasoning (summary)</div><div class='reason'>{html.escape(t['reasoning'].strip())}</div>")
        if t["text"].strip():
            parts.append(f"<div class='label'>text</div><div class='reason'>{html.escape(t['text'].strip())}</div>")
        for c in t["cells"]:
            parts.append(f"<div class='label'>code (cell {c.get('cell')}, steps {c.get('step_before')} → {c.get('step_after')})</div>"
                         f"<pre class='code'>{html.escape(c.get('code') or '')}</pre>")
            out = (c.get("output") or "") + (("\n" + c["error"]) if c.get("error") else "")
            parts.append(f"<div class='label'>output</div><pre class='out'>{html.escape(out.strip()[:6000])}</pre>")
        if t["pictures"]:
            imgs = []
            for f, label in t["pictures"]:
                src = rec / f
                if src.exists():
                    dst = media / prefix / Path(f).name
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, dst)
                    imgs.append(f"<figure><img loading='lazy' src='media/{prefix}/{Path(f).name}'>"
                                f"<figcaption>{html.escape(label)}</figcaption></figure>")
            parts.append(f"<div class='label'>pictures shown next</div><div class='pics'>{''.join(imgs)}</div>")
        parts.append("</div>")
        body.append("".join(parts))
    return f"<div class='col'>{head}{''.join(body)}</div>"


CSS = """
body{margin:0;font:14px/1.45 system-ui,sans-serif;background:#f9f9f7;color:#0b0b0b}
header{padding:14px 22px}h1{font-size:20px;margin:0 0 4px}.muted{color:#6b6a66;font-size:12.5px}
nav{padding:0 22px 8px}nav a{margin-right:12px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:0 22px 30px}
.col{background:#fff;border:1px solid #e1e0d9;border-radius:10px;padding:10px 12px;min-width:0}
.col h3{margin:2px 0 4px}.ok{color:#0ca30c}.no{color:#d03b3b}
.turn{border-top:1px solid #eeede8;padding:8px 0}.th{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
.label{font-size:11.5px;color:#898781;margin-top:6px;text-transform:uppercase;letter-spacing:.03em}
.reason{white-space:pre-wrap;background:#f4f3ef;border-radius:6px;padding:6px 8px}
pre{white-space:pre-wrap;word-break:break-word;margin:2px 0;padding:6px 8px;border-radius:6px;font-size:12.5px}
.code{background:#0d1117;color:#e6edf3}.out{background:#f4f3ef;max-height:260px;overflow:auto}
.pics{display:flex;flex-wrap:wrap;gap:6px}figure{margin:0;width:31%}img{width:100%;border-radius:4px}
figcaption{font-size:11px;color:#6b6a66}
"""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--run", action="append", required=True, help="'Name=results/RUN' (two for side by side)")
    ap.add_argument("--episodes", required=True, help="Task:seed,Task:seed")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--title", default="HexaShell replies")
    args = ap.parse_args()
    runs = [(r.split("=", 1)[0], Path(r.split("=", 1)[1]).expanduser()) for r in args.run]
    eps = [(e.split(":")[0], int(e.split(":")[1])) for e in args.episodes.split(",")]
    out = args.out.expanduser()
    media = out / "media"
    if media.exists():
        shutil.rmtree(media)
    out.mkdir(parents=True, exist_ok=True)
    pages = []
    for task, seed in eps:
        cols = [column(name, record(run, task, seed), media, f"{task}_{seed}_{i}") for i, (name, run) in enumerate(runs)]
        page = f"{task}_{seed}.html"
        nav = " ".join(f"<a href='{t}_{s}.html'>{t} {s}</a>" for t, s in eps)
        (out / page).write_text(f"<!doctype html><meta charset='utf-8'><title>{task} {seed}</title><style>{CSS}</style>"
                                f"<header><h1>{html.escape(args.title)}: {task}, recording {seed}</h1>"
                                f"<div class='muted'>each reply: the model's reasoning summary, its code, the output, "
                                f"the pictures it was shown next</div></header><nav>{nav}</nav>"
                                f"<div class='pair'>{''.join(cols)}</div>")
        pages.append(page)
    (out / "index.html").write_text(f"<!doctype html><meta http-equiv='refresh' content='0; url={pages[0]}'>")
    print(json.dumps({"out": str(out), "pages": pages}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
