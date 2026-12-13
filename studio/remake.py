"""Remake a video that is already made: new shots, the SAME voice (no TTS calls).

    python -m studio.remake --src out/<old work folder> --shots channels/kids_stories/remake/<vid>.json --channel kids_stories

The old work folder needs script.json + words.json and either voice.wav (a local run: full new mix) or master.wav
(a GitHub run keeps only the finished mix: it is reused as it is, and only the story sounds the new shots add on top
are mixed in). The old video's line timings (words.json) stay, so the new pictures fit the old voice exactly.
Writes out/<vid>-r/final.mp4 (+ thumb.jpg, plan.json); --replace swaps it into the queued GitHub Release.
"""

import argparse
import json
import pathlib
import shutil

import numpy as np
import soundfile as sf

from . import common, compiler, director, qc, render, sound
from .common import log, run

OUT = common.ROOT / "out"


def _old_sfx(plan):
    return {(e["id"], round(e["t"], 1)) for b in plan.get("beats", []) for e in b.get("sfx") or []}


def overlay_sfx(cfg, old_master, old_plan, plan, out_wav, seed=1):
    """old finished mix + the story sounds of the new plan that the old one lacked (same level as sound.mix)"""
    x, sr = sf.read(old_master, dtype="float32")
    if x.ndim == 1:
        x = np.stack([x, x], axis=1)
    n = int(plan["duration"] * sr)
    if len(x) < n:
        x = np.concatenate([x, np.zeros((n - len(x), 2), np.float32)])
    x = x[:n]
    old = _old_sfx(old_plan)
    rng = np.random.default_rng(seed)
    add, seen, cache = np.zeros(n, np.float32), set(), {}
    for b in plan["beats"]:
        for e in b.get("sfx") or []:
            key = (e["id"], round(e["t"], 1))
            if key in seen or any(o[0] == e["id"] and abs(o[1] - e["t"]) < 0.4 for o in old):
                continue
            seen.add(key)
            if e["id"] not in cache:
                w = sound.sfx_sound(cfg, e["id"], rng)
                w = sound._resample(w, sound.SR) if sr != sound.SR else w
                cache[e["id"]] = w / (np.max(np.abs(w)) or 1) * sound.SFX_GAIN.get(e["id"], 0.6)
            w, i = cache[e["id"]], int(e["t"] * sr)
            if 0 <= i < n:
                add[i : i + len(w)] += w[: n - i]
    # the finished mix was loudness-normalised: match the added sounds to its voice level (peak of the mix ~ voice)
    level = float(np.percentile(np.abs(x[:, 0]), 99.5)) or 0.5
    y = x + (add * 0.55 * level / 0.6)[:, None]
    sf.write(out_wav, np.clip(y, -1, 1), sr, subtype="PCM_16")
    log(f"sound: reused the finished mix + {len(seen)} new story sound(s)")
    return out_wav


FACING = {"l": "left", "r": "right", "f": "front"}


def _actor(a):
    """compact actor ["id", x, pose, expression, "l"|"r"|"f", {to, walkAt, hold}?] -> shot actor dict"""
    if isinstance(a, dict):
        return a
    out = {"id": a[0], "x": a[1], "pose": a[2], "expression": a[3], "facing": FACING.get(a[4], a[4])}
    if len(a) > 5 and isinstance(a[5], dict):
        out.update(a[5])
    return out


def merge(old_shots, patch):
    """old shots + one patch per line (keys replace the old ones; null deletes; compact cast/props/sfx allowed)"""
    old = {s.get("line"): s for s in old_shots or [] if isinstance(s, dict)}
    out = []
    for i, p in enumerate(patch):
        s = {k: v for k, v in dict(old.get(i, {}), **p).items() if v is not None}
        s["line"] = i
        if "cast" in s:
            s["cast"] = [_actor(a) for a in s["cast"]]
        if "props" in s:
            s["props"] = [q if isinstance(q, dict) else {"id": q[0], "x": q[1], **({"label": q[2]} if len(q) > 2 else {})} for q in s["props"]]
        if "sfx" in s:
            s["sfx"] = [q if isinstance(q, dict) else {"id": q[0], "word": q[1]} for q in s["sfx"]]
        if isinstance(s.get("overlay"), list):
            s["overlay"] = {"kind": s["overlay"][0], **({"text": s["overlay"][1]} if len(s["overlay"]) > 1 else {}), **({"items": s["overlay"][2]} if len(s["overlay"]) > 2 else {})}
        out.append(s)
    return out


def _norm(w):
    return "".join(ch for ch in w if ch.isalnum() or "ऀ" <= ch <= "ॿ").strip("।")


def time_sfx(shots, words):
    """an sfx given by its word ({"id", "word"} with no "at") plays on that word of the line"""
    for s in shots:
        ln = words["lines"][s["line"]]
        span = max(0.1, ln["end"] - ln["start"])
        for q in s.get("sfx") or []:
            if q.get("at") is None and q.get("word"):
                key = _norm(q["word"])
                hit = next((w for w in ln["words"] if key and _norm(w["w"]).startswith(key)), None)
                if hit is None:
                    raise SystemExit(f"line {s['line']}: sfx word {q['word']!r} is not in {ln['text']!r}")
                q["at"] = round(min(1, max(0, (hit["s"] - ln["start"]) / span)), 3)
    return shots


def remake(cfg, src, shots_file, vid=None):
    src = pathlib.Path(src)
    script = json.loads((src / "script.json").read_text())
    words = json.loads((src / "words.json").read_text())
    old_meta = json.loads((src / "meta.json").read_text()) if (src / "meta.json").exists() else {}
    new = json.loads(pathlib.Path(shots_file).read_text())
    if isinstance(new, dict) and "patch" in new:
        new = merge(script.get("shots"), new["patch"])
    new = new.get("shots", new) if isinstance(new, dict) else new
    if len(new) != len(script["lines"]):
        raise SystemExit(f"{shots_file}: {len(new)} shots for {len(script['lines'])} lines")
    new = time_sfx([dict(s, line=i) for i, s in enumerate(new)], words)
    script = dict(script, shots=new)
    vid = vid or (old_meta.get("id") or src.name) + "-r"
    work = OUT / vid
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    common.write_json(work / "script.json", script)
    shutil.copy(src / "words.json", work / "words.json")
    style = old_meta.get("style") or script.get("style") or "kahani"
    shots, _ = director.plan(cfg, None, script, style, 1)
    plan = compiler.compile_plan(cfg, script, words, shots, style, vid)
    bad = compiler.check(plan)
    if bad:
        raise SystemExit(f"plan failed checks: {bad}")
    render.write_plan(plan, work / "plan.json")
    seed = common.stable_seed(vid) % 1000
    if (src / "voice.wav").exists():
        sound.mix(cfg, plan, src / "voice.wav", work / "master.wav", seed=seed)
    else:
        old_plan = json.loads((src / "plan.json").read_text()) if (src / "plan.json").exists() else {}
        overlay_sfx(cfg, src / "master.wav", old_plan, plan, work / "master.wav", seed=seed)
    meta = dict(old_meta, remade_from=old_meta.get("id"), director={"director": "remake"}, seconds=plan["duration"])
    common.write_json(work / "meta.json", meta)
    (work / "chunks").mkdir()
    rng = f"0-{render.frames(plan) - 1}"
    render.chunk(cfg, work / "plan.json", rng, work / "chunks" / "000000.mp4")
    final = render.join(sorted((work / "chunks").glob("*.mp4")), work / "master.wav", work / "final.mp4", plan["fps"])
    run(["ffmpeg", "-v", "error", "-y", "-ss", "1.2", "-i", final, "-frames:v", "1", "-q:v", "3", work / "thumb.jpg"], check=False)
    probs = qc.check(final, plan)
    if probs:
        raise SystemExit(f"QC failed: {probs}")
    shutil.rmtree(work / "chunks", ignore_errors=True)
    log(f"remade: {final}")
    return work


def same_story(ours, theirs):
    """two script.json dicts tell the same story: same topic, same number of lines, same first line"""
    def key(s):
        lines = s.get("lines") or []
        return (" ".join(str(s.get("topic") or "").split()), len(lines), (lines[0].get("text") if lines else "").strip())
    return key(ours) == key(theirs)


def replace(work, tag):
    """swap the remade video into its queued GitHub Release (same tag: the queue and history stay as they are).
    Refuses when the release holds another story: a work folder that belongs to a different video once put the
    J. C. Bose video into Birbal's flower-story release (2026-12-12 and again 2026-12-13)."""
    got = run(["gh", "release", "download", tag, "-p", "script.json", "-O", "-"], capture=True)
    theirs = json.loads(got.stdout)
    ours = json.loads((work / "script.json").read_text())
    if not same_story(ours, theirs):
        raise SystemExit(f"{tag} holds {theirs.get('title')!r}, but this remake is {ours.get('title')!r}: wrong source folder, nothing uploaded")
    files = [work / "final.mp4", work / "thumb.jpg", work / "script.json"]
    run(["gh", "release", "upload", tag, *[f for f in files if f.exists()], "--clobber"])
    log(f"replaced the video in {tag}")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True, help="old work folder: script.json, words.json, voice.wav or master.wav")
    ap.add_argument("--shots", required=True, help="JSON list of new shots, one per line")
    ap.add_argument("--channel", default=None)
    ap.add_argument("--vid", default=None)
    ap.add_argument("--replace", default=None, help="release tag to swap the new final.mp4 into")
    a = ap.parse_args(argv)
    cfg = common.load_config(a.channel)
    work = remake(cfg, a.src, a.shots, a.vid)
    if a.replace:
        replace(work, a.replace)


if __name__ == "__main__":
    import sys

    main(sys.argv[1:])
