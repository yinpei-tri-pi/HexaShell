"""S1 + S2 + Harness on RoboCasa: the S2 pilot runs the episode, Astra takes over the steps System2 finds too hard.

    python -m hexashell.benches.robocasa.pilot --task T --seed S --split demo --out DIR --python <robocasa python>
        [--sim-socket SOCK] --set s1=first --set s1_url=ws://... --set s2_url=http://...:8100 --set pilot=s2
        [--set pilot_tau=0.5 --set pilot_cooldown=3 --set pilot_max_takeovers=4 --set pilot_takeover_turns=10]

The loop (System2's prompt, its milestone view, the step table, steering: ``selfimprove/selfimprove/s1s2eval``):

1. System2 (the self-improvement System2 on a vLLM server) gives the next step and who should execute it.
2. ``model``: System1 runs the step (``host._s1`` with the step table's estimate and budget), no Astra.
3. ``expert`` (P(expert) >= pilot_tau, no takeover in the last pilot_cooldown System2 turns unless System1 failed the
   same step twice, at most pilot_max_takeovers): a TAKEOVER - Astra (a fresh conversation, the prompt set
   prompts/robocasa_takeover/, a briefing of where the episode stands) does that step in the same live scene and ends
   with ``robot.handback(done, outcome, next_subgoal, milestone)``; System1 then runs ``next_subgoal`` at once.
4. Every step System1 or the expert ran joins System2's view (under its milestone, how it went), and the clip of the
   last step (the recorded frames, training's clip rule) goes to System2's next turn.

The episode ends on success, the step budget, System2's task_finish (steering's final-milestone retry may overrule it)
or a safety limit. Records: the episode's folder (events.jsonl, trajectory/, result.json), pilot.json (System2's
turns, the takeovers), takeovers/NN/ (each takeover's transcript, cells, pictures, result.json).
"""

from __future__ import annotations

import argparse
import copy
import io
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

from ...runtime.episode import Episode
from ...runtime.records import Records
from ..run import load_config, make_session, settings_for
from . import protocol as P

SELFIMPROVE = Path(os.environ.get("SI_SELFIMPROVE_DIR", "~/selfimprove")).expanduser()
OPENPI = Path(os.environ.get("SI_OPENPI_DIR", "~/openpi-si")).expanduser()
for _p in (str(SELFIMPROVE), str(OPENPI / "examples" / "robocasa")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
os.environ.setdefault("SYS2_REPO", str(Path("~/sys2_train_eval").expanduser()))

OUTCOME_JUDGE = {"done": "subgoal_complete", "partial": "subgoal_incomplete", "failed": "subgoal_failed"}


# -- a takeover: an Astra episode in the live scene, ended by robot.handback ---------------------------------------
class Takeover(Episode):
    """Astra on the open session: no open / reset before, no verdict / close after; ends at robot.handback."""

    def _setup(self) -> None:
        session = self.session
        session.host.attach = self._attach
        session.host.begin_takeover()
        session.first = session.host.pictures()  # the scene now, not at the episode's start
        real_open = session.open
        session.open = lambda *a, **k: None  # the scene is open already
        try:
            super()._setup()
        finally:
            session.open = real_open

    def _answer(self, call) -> str:
        out = super()._answer(call)
        hb = self.session.host.handed_back
        if hb is not None and self.finish is None:
            self.finish = {"status": "handback", "summary": hb.get("done", "")}
        return out

    def _wrap_up(self) -> None:
        session = self.session
        real_conclude, real_close = session.conclude, session.close
        session.conclude = lambda timeout_s: dict(session.verdict or {})
        session.close = lambda: None  # the episode goes on
        try:
            super()._wrap_up()
        finally:
            session.conclude, session.close = real_conclude, real_close
            host = session.host
            host.takeover = False
            # the pilot's own steps after it: no turn, no cell of Astra's in force
            host.turn, host.turn_step0, host.cell, host.s1_cell = None, None, None, None
            session.finished = False


# -- pictures and clips ----------------------------------------------------------------------------------------
def _decode(jpeg: bytes) -> np.ndarray:
    from PIL import Image

    return np.asarray(Image.open(io.BytesIO(jpeg)).convert("RGB"))


def recorded_tiles(host, steps: list[int]) -> tuple[list[np.ndarray], list[float]]:
    """The recorded frames of ``steps`` as 256x768 tiles (left, right, wrist) and their gripper commands."""
    if not steps:
        return [], []
    r = host._call("frames", steps=[int(x) for x in steps])
    jpeg, off = np.asarray(r["jpeg"], np.uint8).tobytes(), np.asarray(r["offsets"], np.int64)
    tiles = []
    for i in range(len(r["steps"])):
        cams = [_decode(jpeg[off[3 * i + c]:off[3 * i + c + 1]]) for c in range(3)]
        tiles.append(np.concatenate(cams, axis=1))
    return tiles, [float(g) for g in np.asarray(r["grip"]).tolist()]


def scene_tile(host) -> np.ndarray:
    obs = host._call("s1_obs", size=256)["obs"]
    return np.concatenate([np.asarray(obs["images"][c], np.uint8) for c in P.CAMERAS], axis=1)


def write_clip(tiles: list[np.ndarray], path: Path) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    h, w = tiles[0].shape[:2]
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", "4",
           "-i", "-", "-an", "-vcodec", "libx264", "-crf", "26", "-pix_fmt", "yuv420p", str(path)]
    subprocess.run(cmd, input=b"".join(np.ascontiguousarray(t, np.uint8).tobytes() for t in tiles), check=True)
    return len(tiles)


def write_png(tile: np.ndarray, path: Path) -> Path:
    from PIL import Image

    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(tile).save(path)
    return path


def gripper_status(grips: list[float], window: int = 5) -> str:
    a = np.asarray(grips[-(window + 1):], float)
    if a.size == 0:
        return "open"
    s = np.sign(a)
    if len(set(s.tolist())) > 1:
        return "unsure"
    return "close" if s[-1] > 0 else "open"


# -- the briefing of a takeover --------------------------------------------------------------------------------
def briefing(conv, *, handed: str, milestone: str, s2_thought: str, takeovers: list[dict], steps_left: int,
             turns: int, decision_p: float | None) -> str:
    from selfimprove.s2 import rows_v2 as R

    done = [{"milestone": t.milestone, "subgoal": t.subgoal, "by": t.by,
             "outcome": R.OUTCOME.get(t.judge_of_this, t.judge_of_this)} for t in conv.turns]
    view = R.checklist_text(done, milestone, conv.milestones, None) if conv.milestones else "(no milestones yet)"
    lines = ["## Your takeover", "",
             f"System2 hands you the step **'{handed}'** (milestone {milestone})"
             + (f", P(expert) {decision_p:.2f}" if decision_p is not None else "") + ".",
             f"System2's reasoning: {s2_thought.strip() or '-'}", "",
             "The episode so far - System2's milestones, each done / ongoing / to do, and the steps run under the "
             "ongoing one with how they went:", "", view]
    if takeovers:
        lines += ["", "Your earlier takeovers in this episode:"]
        for i, t in enumerate(takeovers, 1):
            hb = t.get("handback") or {}
            lines.append(f"  {i}. '{t['handed']}': {hb.get('done', '(no handback)')} ({hb.get('outcome', '?')})")
    lines += ["", f"Steps left in the episode: {steps_left}. Replies for this takeover: {turns}; hand back before "
              "they run out (part 8)."]
    return "\n".join(lines)


def resolve_milestone(conv, name: str | None) -> str | None:
    """'M3' (or 'M3: ...') -> System2's full milestone line; None when it names none of them."""
    if not name:
        return None
    mid = name.split(":")[0].strip()
    return next((line for m, line in conv.milestones if m == mid), None)


# -- the episode -----------------------------------------------------------------------------------------------
def run(session, settings, out_root: Path) -> dict:
    from selfimprove.s1s2eval import steps as ST
    from selfimprove.s1s2eval.client import DecisionClient
    from selfimprove.s1s2eval.run import ARMS
    from selfimprove.s1s2eval.s2 import Conversation, clip_frame_indices, parse
    from selfimprove.s1s2eval.steering import Steering, plan_text

    t0 = time.time()
    rec = Records(out_root, session.info, name=session.record_name())
    session.open(settings, rec, lambda kind, image, caption: None)
    host = session.host  # configured by CasaSession.open (s1, s1_url, labels)
    goal = str(session.facts.get("instruction") or "")
    task = session.task
    url = settings.s2_url.rstrip("/")
    s2_host, s2_port = url.split("//", 1)[-1].split(":")[0], int(url.rsplit(":", 1)[-1].split("/")[0])
    client = DecisionClient(s2_host, s2_port, settings.s2_model, max_tokens=1024, inline_media=True)
    table = ST.load()
    steer = Steering(task, **ARMS.get(settings.pilot_steer, ARMS["full"]))
    conv = Conversation(goal)
    limit = int(session.facts.get("horizon") or P.HORIZON[task])
    doc = {"task": task, "seed": session.seed, "instruction": goal, "settings": {
        k: getattr(settings, k) for k in ("pilot", "s2_url", "s2_model", "pilot_tau", "pilot_cooldown",
                                          "pilot_max_takeovers", "pilot_takeover_turns", "pilot_steer", "model")},
        "turns": [], "takeovers": [], "error": None}
    media = rec.dir / "pilot"

    def ask(user: str, system: str, **m):
        t = time.time()
        r = client.chat(system, user, **m)
        return parse(r["text"]), {"user": user, "raw": r["text"], "s2_s": round(time.time() - t, 2),
                                  "p_expert": r.get("p_expert"), "usage": r.get("usage")}

    def over() -> bool:
        return bool(session.over)

    def run_s1(subgoal: str, est: int, budget: int) -> dict:
        step0 = int(session.step or 0)
        try:
            res = host.dispatch("s1", (subgoal,), {"est_len": int(est), "budget": int(budget)})
            err = None
        except Exception as exc:  # noqa: BLE001 - CallFailed / Stop: recorded, the loop decides
            res, err = None, f"{type(exc).__name__}: {exc}"
        step1 = int(session.step or 0)
        return {"step0": step0, "step1": step1, "n": step1 - step0, "error": err,
                "stop": getattr(res, "stop", None)}

    def clip_of(step0: int, step1: int, name: str):
        """The clip of steps step0..step1-1 (training's rule), its frame count and the gripper status at its end."""
        n = max(0, step1 - step0)
        if n == 0:
            tile = scene_tile(host)
            return write_clip([tile, tile], media / f"{name}.mp4"), media / f"{name}.mp4", gripper_status([])
        idx = [step0 + i for i in clip_frame_indices(n)]
        grip_steps = list(range(max(step0, step1 - 6), step1))
        tiles, _ = recorded_tiles(host, idx)
        _, grips = recorded_tiles(host, grip_steps)
        return write_clip(tiles, media / f"{name}.mp4"), media / f"{name}.mp4", gripper_status(grips)

    term, takeovers, cooldown, last_fail = None, 0, 0, {"base": None, "n": 0}
    try:
        system, user = conv.first_prompt()
        scene = write_png(scene_tile(host), media / "scene.png")
        reply, info = ask(user, system, image=scene)
        doc["turns"].append({"turn": 0, **info, "parsed": reply})
        pending_next = None  # the handback's next step: System1 runs it before System2 is asked again
        for k in range(1, 200):
            if over():
                term = "env_success" if session.status.get("success") else "step_limit"
                break
            rec_t: dict = {"turn": k}
            if pending_next is not None:
                subgoal, milestone, decision = pending_next["subgoal"], pending_next["milestone"], None
                pending_next = None
                rec_t["from_handback"] = True
                sz = ST.for_subgoal(subgoal, table)
                est, rr = sz["est_length"], {"force_steps": 0, "interventions": []}
            else:
                held = steer.held()
                if held:
                    subgoal, milestone, decision = held["subgoal"], conv.current_milestone, None
                    sz = ST.for_subgoal(subgoal, table)
                    est, rr = int(held.get("est") or sz["est_length"]), {"force_steps": 0, "interventions": []}
                    rec_t["held_by_rule"] = held.get("rule")
                else:
                    if not reply["ok"]:
                        term = "s2_unparsed"
                        break
                    conv.observe(reply)
                    judge, subgoal = reply["judge"], reply.get("subgoal") or ""
                    milestone, decision = reply.get("milestone") or conv.current_milestone, reply.get("decision")
                    # System1 failing the same step twice lets a takeover through the cooldown
                    from selfimprove.data.episode import base_step

                    prev = conv.turns[-1] if conv.turns else None
                    if prev is not None and prev.by == "s1" and judge in ("subgoal_failed", "subgoal_incomplete"):
                        b = base_step(prev.subgoal) or prev.subgoal
                        last_fail = {"base": b, "n": last_fail["n"] + 1 if last_fail["base"] == b else 1}
                    elif judge == "subgoal_complete":
                        last_fail = {"base": None, "n": 0}
                    sz = ST.for_subgoal(subgoal or "-", table)
                    rr = steer.apply(conv, judge=judge, milestone=milestone, subgoal=subgoal, est=sz["est_length"],
                                     turn=k)
                    if judge in ("task_finish", "task_failed") and not rr.get("suppress_task_finish"):
                        term = f"s2_{judge}"
                        break
                    if rr.get("stop_episode"):
                        term = "rule_stop"
                        break
                    subgoal, est = (rr.get("subgoal") or subgoal), int(rr.get("est") or sz["est_length"])
                    if not subgoal:
                        term = "no_subgoal"
                        break
                    sz = ST.for_subgoal(subgoal, table)
                    cooldown = max(0, cooldown - 1)
                    p = info.get("p_expert")
                    wants = decision == "expert" and (p is None or p >= settings.pilot_tau)
                    allowed = takeovers < settings.pilot_max_takeovers and (cooldown == 0 or last_fail["n"] >= 2)
                    # p_decision: this turn's decision's P(expert); p_expert (from **info below) belongs to the NEXT reply
                    rec_t.update(p_decision=p, wants_expert=wants, takeover_allowed=allowed)
                    if settings.pilot and wants and allowed:
                        # -- the takeover --------------------------------------------------------------
                        takeovers += 1
                        n_lab, step0 = len(host.label_log), int(session.step or 0)
                        session.takeover_brief = briefing(
                            conv, handed=subgoal, milestone=milestone, s2_thought=reply.get("thought") or "",
                            takeovers=doc["takeovers"], steps_left=limit - step0, turns=settings.pilot_takeover_turns,
                            decision_p=p)
                        ts = copy.copy(settings)
                        ts.max_turns = int(settings.pilot_takeover_turns)
                        ep = Takeover(session, ts, rec.dir / "takeovers")
                        ep.run()
                        session.takeover_brief = None
                        hb = host.handed_back
                        tk = {"n": takeovers, "turn": k, "handed": subgoal, "milestone": milestone, "p_expert": p,
                              "handback": hb, "steps": int(session.step or 0) - step0, "replies": ep.turns,
                              "tokens": ep.tokens, "end": ep.end, "record": str(ep.rec.dir)}
                        doc["takeovers"].append(tk)
                        labs = host.label_log[n_lab:]
                        # the takeover's steps join System2's view: each labelled step, the last with the handback's
                        # verdict (a takeover that labelled nothing: the handed step itself)
                        seen = []
                        for _, text, by in labs:
                            if not seen or seen[-1][0] != text:
                                seen.append((text, by))
                        if not seen:
                            seen = [(subgoal, "agent")]
                        outcome = OUTCOME_JUDGE.get((hb or {}).get("outcome"), "subgoal_incomplete")
                        for i, (text, by) in enumerate(seen):
                            t = conv.add_step(milestone, text, "s1" if by == "s1" else "agent", None)
                            t.judge_of_this = outcome if i == len(seen) - 1 else "subgoal_complete"
                        cooldown, last_fail = int(settings.pilot_cooldown), {"base": None, "n": 0}
                        rec_t.update(takeover=takeovers, handback=hb)
                        doc["turns"].append(rec_t)
                        if over():
                            continue
                        nxt = (hb or {}).get("next_subgoal")
                        if nxt:
                            pending_next = {"subgoal": nxt,
                                            "milestone": resolve_milestone(conv, (hb or {}).get("milestone"))
                                            or milestone}
                            continue
                        # no next step: System2 judges the takeover's last step from its clip
                        last = conv.turns[-1]
                        last.judge_of_this = None
                        steps_lab = [s for s, text, _ in labs if text == last.subgoal] or [step0]
                        n_fr, clip, grip = clip_of(min(steps_lab), int(session.step or 0), f"turn{k:02d}")
                        system, user = conv.turn_prompt(grip, "ongoing")
                        reply, info = ask(user, system, video=clip, n_video_frames=n_fr)
                        doc["turns"][-1].update(**info, parsed=reply, clip_frames=n_fr)
                        continue
            # -- System1 runs the step ---------------------------------------------------------------------
            step = conv.add_step(milestone, subgoal, "s1", decision)
            force = int(rr.get("force_steps") or 0)
            budget = force if force > 0 else (sz["budget"] if est == sz["est_length"] else min(400, 2 * est))
            budget = max(1, min(budget, limit - int(session.step or 0)))
            ran = run_s1(subgoal, est, budget)
            steer.executed(subgoal, est, [])
            rec_t.update(subgoal=subgoal, milestone=step.milestone, decision=decision, est_length=est, budget=budget,
                         n_steps=ran["n"], s1_stop=ran["stop"], s1_error=ran["error"],
                         interventions=rr.get("interventions") or [], steps_used=int(session.step or 0))
            if over():
                doc["turns"].append(rec_t)
                continue
            n_fr, clip, grip = clip_of(ran["step0"], ran["step1"], f"turn{k:02d}")
            system, user = conv.turn_prompt(grip, "ongoing")
            reply, info = ask(user, system, video=clip, n_video_frames=n_fr)
            rec_t.update(**info, parsed=reply, clip_frames=n_fr, gripper=grip)
            doc["turns"].append(rec_t)
            (rec.dir / "pilot.json").write_text(json.dumps(doc, indent=1, default=str))
        else:
            term = "max_turns"
    except Exception as exc:  # noqa: BLE001
        import traceback

        doc["error"] = f"{type(exc).__name__}: {exc}"
        doc["traceback"] = traceback.format_exc()[-4000:]
        term = term or "error"
    verdict = {}
    try:
        verdict = session.conclude(60.0) or {}
    except Exception as exc:  # noqa: BLE001
        doc.setdefault("errors", []).append(f"verdict: {exc}")
    tokens = {"prompt": 0, "completion": 0, "cached": 0, "reasoning": 0}
    for t in doc["takeovers"]:
        for key in tokens:
            tokens[key] += int((t.get("tokens") or {}).get(key) or 0)
    result = {"bench": "robocasa", "task": task, "seed": session.seed, "success": bool(verdict.get("success")),
              "step": verdict.get("step"), "step_limit": verdict.get("step_limit"), "end": term, "verdict": verdict,
              "mode": "s1+s2+harness" if settings.pilot else "s1+s2", "takeovers": len(doc["takeovers"]),
              "takeover_steps": sum(t["steps"] for t in doc["takeovers"]), "s2_turns": len(doc["turns"]),
              "tokens": tokens, "decisions": {d: sum(1 for t in doc["turns"] if t.get("decision") == d)
                                              for d in ("model", "expert")},
              "seconds": round(time.time() - t0, 1), "error": doc["error"]}
    doc["result"] = result
    try:
        session.close()
    except Exception:  # noqa: BLE001
        pass
    (rec.dir / "pilot.json").write_text(json.dumps(doc, indent=1, default=str))
    rec.write_json("result.json", result)
    rec.close()
    return {"record": str(rec.dir), **result}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m hexashell.benches.robocasa.pilot", description=__doc__.splitlines()[0])
    ap.add_argument("--task", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--config", default=str(Path(__file__).resolve().parents[3] / "config" / "benches.yml"))
    ap.add_argument("--python", default=None)
    ap.add_argument("--env-file", default=None)
    ap.add_argument("--egl", default=None)
    ap.add_argument("--sim-socket", default=None)
    ap.add_argument("--split", default=None)
    ap.add_argument("--set", action="append", default=[], metavar="NAME=VALUE")
    args = ap.parse_args(argv)
    python = args.python or os.environ.get("HEXASHELL_ROBOCASA_PYTHON")
    if not python:
        ap.error("--python or $HEXASHELL_ROBOCASA_PYTHON: the RoboCasa environment's Python")
    settings = settings_for("robocasa", args.task, args.config, args.set)
    if not settings.s2_url:
        ap.error("--set s2_url=http://host:port (System2's vLLM server)")
    split = args.split or os.environ.get("HEXASHELL_ROBOCASA_SPLIT") or None
    session = make_session("robocasa", args.task, args.seed, python=python,
                           env_file=args.env_file or os.environ.get("HEXASHELL_ROBOCASA_ENV") or None,
                           egl=args.egl if args.egl is not None else os.environ.get("HEXASHELL_EGL_DEVICE"), split=split)
    session.sim_socket = args.sim_socket or None
    print(json.dumps(run(session, settings, Path(args.out)), ensure_ascii=False, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
