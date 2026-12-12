"""SOUND: an original music bed synthesised in numpy (no samples, no licences) that follows the beats' moods, soft
transition whooshes and card chimes, the voice on top with the music ducked under it, mastered to -14 LUFS.

Music = slow chord pads (detuned sines with slow attack), a gentle plucked arpeggio, a warm sub, light tape noise.
Each mood has its own key, chords and tempo; the bed crossfades when the mood changes."""

import numpy as np
import soundfile as sf

from .common import CHANNELS, ROOT, log, run

SR = 44100
NOTE = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}

# mood -> (bpm, [chords as semitone lists from C3])
MOODS = {
    "calm": (68, [[0, 4, 7, 11], [9, 12, 16, 19], [5, 9, 12, 16], [7, 11, 14, 17]]),  # Cmaj7 Am7 Fmaj7 G
    "hopeful": (78, [[5, 9, 12, 16], [7, 11, 14, 19], [4, 7, 11, 16], [9, 12, 16, 21]]),  # F G Em Am
    "tense": (72, [[9, 12, 16, 19], [5, 9, 12, 17], [2, 5, 9, 12], [4, 8, 11, 16]]),  # Am F Dm E
    "sad": (62, [[2, 5, 9, 12], [10, 14, 17, 21], [5, 9, 12, 16], [9, 12, 16, 19]]),  # Dm Bb F Am
    "upbeat": (96, [[0, 4, 7, 12], [7, 11, 14, 19], [9, 12, 16, 21], [5, 9, 12, 17]]),  # C G Am F
    "mystery": (70, [[4, 7, 11, 14], [0, 4, 7, 11], [9, 12, 16, 19], [6, 9, 12, 16]]),
}


def hz(semi, base=130.81):  # C3
    return base * 2 ** (semi / 12)


def _pad(chord, dur, rng):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n, np.float32)
    for s in chord:
        f = hz(s)
        for det in (-0.12, 0.0, 0.11):
            ph = rng.uniform(0, 2 * np.pi)
            x += np.sin(2 * np.pi * f * (1 + det / 100) * t + ph).astype(np.float32) * 0.05
            x += np.sin(2 * np.pi * f * 2 * t + ph).astype(np.float32) * 0.012
    env = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.0).clip(0, 1)
    return x * env.astype(np.float32)


def _pluck(f, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 3.2) * 0.09 + np.sin(2 * np.pi * f * 2 * t) * np.exp(-t * 5) * 0.03).astype(np.float32)


def music(beats, duration, seed=1):
    rng = np.random.default_rng(seed)
    total = int((duration + 1) * SR)
    out = np.zeros(total, np.float32)
    # mood segments (merge neighbours with the same mood, min 6 s)
    segs = []
    for b in beats:
        m = b.get("mood", "calm")
        if segs and (segs[-1][0] == m or b["start"] - segs[-1][1] < 6):
            segs[-1][2] = b["end"]
        else:
            segs.append([m, b["start"], b["end"]])
    for k, (mood, s, e) in enumerate(segs):
        bpm, chords = MOODS.get(mood, MOODS["calm"])
        bar = 4 * 60 / bpm
        x = np.zeros(int((e - s + 2.5) * SR), np.float32)
        t, ci = 0.0, 0
        while t < e - s + 1.5:
            ch = chords[ci % len(chords)]
            i0 = int(t * SR)
            pad = _pad(ch, bar * 1.15, rng)
            x[i0 : i0 + len(pad)] += pad[: len(x) - i0]
            bass = _pluck(hz(ch[0] - 12), bar) * 1.4
            x[i0 : i0 + len(bass)] += bass[: len(x) - i0]
            # arpeggio: 8th notes, gentle, skipping some
            step = 60 / bpm / 2
            for j in range(8):
                if rng.random() < (0.35 if mood in ("sad", "calm") else 0.2):
                    continue
                f = hz(ch[(j * 2 + ci) % len(ch)] + 12)
                p = _pluck(f, 1.2)
                k0 = i0 + int(j * step * SR)
                if k0 < len(x):
                    x[k0 : k0 + len(p)] += p[: len(x) - k0] * 0.8
            t += bar
            ci += 1
        fade = int(1.5 * SR)
        env = np.ones(len(x), np.float32)
        env[:fade] = np.linspace(0, 1, fade)
        env[-fade:] = np.linspace(1, 0, fade)
        a = int(max(0, s - (0.75 if k else 0)) * SR)
        seg = x * env
        out[a : a + len(seg)] += seg[: total - a]
    # tape hiss + low-pass-ish smoothing
    out += (rng.standard_normal(total).astype(np.float32) * 0.002)
    out = np.convolve(out, np.ones(6, np.float32) / 6, mode="same").astype(np.float32)
    return out[: int(duration * SR)]


def whoosh(rng, dur=0.6):
    n = int(dur * SR)
    t = np.arange(n) / SR
    noise = rng.standard_normal(n).astype(np.float32)
    k = np.ones(40, np.float32) / 40
    noise = np.convolve(noise, k, mode="same")
    env = np.sin(np.pi * t / dur) ** 2
    return (noise * env * 0.25).astype(np.float32)


def chime(f=880, dur=1.2):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return ((np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.5 * t)) * np.exp(-t * 4) * 0.06).astype(np.float32)


# ---- story sound effects (beat["sfx"]): a recorded/generated file when the channel has one
#      (channels/<ch>/sfx/<id>.mp3|wav, then assets/sfx/), else a small synthesised stand-in
SFX_GAIN = {"anklet": 0.9, "growl": 0.8, "clink": 0.7, "coins": 0.75, "thud": 0.9, "creak": 0.6, "laugh": 0.7, "gasp": 0.6,
            "footsteps": 0.45, "chop": 0.6, "knock": 0.7, "lock": 0.7}


def _decode(path):
    import subprocess

    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(out, np.float32).copy()


def _bell(rng, dur=0.35, lo=3000, hi=7500, n=6, decay=0.09):
    t = np.arange(int(dur * SR)) / SR
    x = np.zeros_like(t, dtype=np.float32)
    for _ in range(n):
        f = rng.uniform(lo, hi)
        x += (np.sin(2 * np.pi * f * t + rng.uniform(0, 6.3)) * np.exp(-t / (decay * rng.uniform(0.6, 1.4)))).astype(np.float32)
    return x / n


def _thump(f=70, dur=0.35, noise=0.3, rng=None):
    t = np.arange(int(dur * SR)) / SR
    x = np.sin(2 * np.pi * f * t * (1 - 0.3 * t)) * np.exp(-t / 0.08)
    if rng is not None:
        x += rng.standard_normal(len(t)) * noise * np.exp(-t / 0.02)
    return x.astype(np.float32)


def _place(parts, total):
    out = np.zeros(int(total * SR), np.float32)
    for at, w in parts:
        i = int(at * SR)
        out[i : i + len(w)] += w[: max(0, len(out) - i)]
    return out


def synth_sfx(sid, rng):
    if sid == "anklet":  # ghungroo: a shake of little bells on each of three slow steps
        return _place([(k * 0.5 + j * 0.035, _bell(rng) * 0.6) for k in range(3) for j in range(5)], 1.6)
    if sid == "clink":
        return _bell(rng, 0.6, 1800, 5200, 5, 0.18)
    if sid == "coins":
        return _place([(rng.uniform(0, 1.2), _bell(rng, 0.4, 1800, 5200, 4, 0.12) * rng.uniform(0.4, 1)) for _ in range(16)], 1.8)
    if sid == "thud":
        return _place([(0, _thump(60, 0.5, 0.5, rng)), (0.12, _thump(50, 0.3, 0.2, rng) * 0.5)], 0.6)
    if sid == "growl":
        t = np.arange(int(1.4 * SR)) / SR
        n = np.convolve(rng.standard_normal(len(t)), np.ones(220) / 220, mode="same") * 6
        return (n * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t)) * np.minimum(1, t / 0.2) * np.minimum(1, (1.4 - t) / 0.4)).astype(np.float32)
    if sid == "creak":
        t = np.arange(int(1.0 * SR)) / SR
        f = 320 + 120 * np.sin(2 * np.pi * 0.8 * t)
        ph = np.cumsum(2 * np.pi * f / SR)
        return (((ph / np.pi) % 2 - 1) * 0.25 * np.minimum(1, t / 0.1) * np.minimum(1, (1 - t) / 0.2)).astype(np.float32)
    if sid == "footsteps":
        return _place([(k * 0.45, _thump(90, 0.2, 0.4, rng) * 0.6) for k in range(4)], 1.9)
    if sid in ("chop", "knock"):
        return _place([(k * 0.28, _thump(240 if sid == "chop" else 160, 0.12, 0.6, rng)) for k in range(3 if sid == "chop" else 2)], 0.9)
    if sid == "smash":  # a clay pot or glass breaking: a knock, a burst of shards, a few pieces landing
        burst = [(rng.uniform(0, 0.08), _bell(rng, 0.3, 2500, 8000, 6, 0.05) * rng.uniform(0.5, 1)) for _ in range(10)]
        bits = [(0.25 + rng.uniform(0, 0.5), _bell(rng, 0.15, 3000, 7000, 3, 0.03) * rng.uniform(0.2, 0.5)) for _ in range(6)]
        return _place([(0, _thump(120, 0.25, 0.9, rng))] + burst + bits, 1.0)
    if sid == "lock":
        return _place([(0, _bell(rng, 0.2, 1500, 3500, 3, 0.03)), (0, _thump(300, 0.1, 0.5, rng))], 0.25)
    return np.zeros(int(0.1 * SR), np.float32)  # laugh / gasp: only from a file


def sfx_sound(cfg, sid, rng):
    ch = (cfg.get("channel") or {}).get("niche") or ""
    for d in ([CHANNELS / ch / "sfx"] if ch else []) + [ROOT / "assets" / "sfx"]:
        for ext in ("wav", "mp3"):
            f = d / f"{sid}.{ext}"
            if f.exists():
                try:
                    return _decode(f)
                except Exception as e:  # a broken file falls back to the stand-in
                    log(f"sound: could not read {f.name}: {e}")
    return synth_sfx(sid, rng)


def _resample(x, sr_in):
    if sr_in == SR:
        return x
    n = int(len(x) * SR / sr_in)
    return np.interp(np.linspace(0, len(x), n, endpoint=False), np.arange(len(x)), x).astype(np.float32)


def mix(cfg, plan, voice_wav, out_wav, seed=1):
    """voice + ducked music + sfx -> out_wav (stereo 44.1 kHz, loudness-normalised)"""
    sc = cfg.get("sound") or {}
    v, sr = sf.read(voice_wav, dtype="float32")
    if v.ndim > 1:
        v = v.mean(axis=1)
    v = _resample(v, sr)
    dur = plan["duration"]
    n = int(dur * SR)
    voice = np.zeros(n, np.float32)
    voice[: min(n, len(v))] = v[:n]
    m = music(plan["beats"], dur, seed)
    m = m / (np.max(np.abs(m)) or 1) * 0.5
    # duck: envelope of the voice (smoothed), music gain between gap and under-voice levels
    win = int(0.25 * SR)
    env = np.convolve(np.abs(voice) > 0.02, np.ones(win) / win, mode="same")
    env = np.clip(env * 3, 0, 1)
    g_under = 10 ** (float(sc.get("music_db_under_voice", -20)) / 20)
    g_gap = 10 ** (float(sc.get("music_db_in_gaps", -11)) / 20)
    gain = g_gap + (g_under - g_gap) * env
    # end card: music up
    end_start = int((dur - plan["endcard"]["seconds"]) * SR)
    gain[end_start:] = np.linspace(gain[end_start] if end_start < n else g_gap, g_gap * 1.6, max(0, n - end_start))
    sfx = np.zeros(n, np.float32)
    rng = np.random.default_rng(seed)
    for b in plan["beats"][1:]:
        i = int((b["start"] - 0.3) * SR)
        if b["cut"] in ("wipe", "fade") and 0 <= i < n:
            w = whoosh(rng)
            sfx[i : i + len(w)] += w[: n - i] * (0.7 if b["cut"] == "fade" else 1.0)
    for b in plan["beats"]:
        if b["overlay"]["kind"] != "none":
            i = int((b["start"] + 0.05) * SR)
            c = chime(rng.choice([784, 880, 988]))
            sfx[i : i + len(c)] += c[: n - i]
    # story sound effects, each once (a split beat repeats its list)
    seen, story = set(), np.zeros(n, np.float32)
    cache = {}
    for b in plan["beats"]:
        for e in b.get("sfx") or []:
            key = (e["id"], round(e["t"], 2))
            if key in seen:
                continue
            seen.add(key)
            if e["id"] not in cache:
                w = sfx_sound(cfg, e["id"], rng)
                cache[e["id"]] = w / (np.max(np.abs(w)) or 1) * SFX_GAIN.get(e["id"], 0.6)
            w = cache[e["id"]]
            i = int(e["t"] * SR)
            if 0 <= i < n:
                story[i : i + len(w)] += w[: n - i]
    if seen:
        log(f"sound: {len(seen)} story sound effects")
    mixed = voice + m[:n] * gain + sfx * 0.6 + story * 0.55
    fade = int(1.2 * SR)
    mixed[-fade:] *= np.linspace(1, 0, fade)
    stereo = np.stack([mixed, mixed], axis=1)
    pre = out_wav.with_name("premix.wav")
    sf.write(pre, np.clip(stereo, -1, 1), SR, subtype="PCM_16")
    target = float(sc.get("target_lufs", -14))
    run(["ffmpeg", "-v", "error", "-y", "-i", pre, "-af", f"loudnorm=I={target}:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "2", out_wav])
    pre.unlink(missing_ok=True)
    log(f"sound: mixed {dur:.1f} s -> {out_wav.name} ({target} LUFS)")
    return out_wav
