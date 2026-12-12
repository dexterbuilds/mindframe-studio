"""Makes this page's story sound effects with the ElevenLabs sound-generation API (owner's paid account, this page
only). Run once; the mp3s are committed (the 8 plain ones in assets/sfx for every page, the spooky ones here) and studio/sound.py picks them up by name. Re-run with --force to remake one:
    .venv/bin/python channels/akbar_birbal/sfx/make_sfx.py [--force anklet]"""
import json
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from studio.voice import eleven_key  # noqa: E402

HERE = Path(__file__).parent
SHARED_DIR = HERE.parents[2] / "assets" / "sfx"  # sounds every page may use (studio/sound.py looks here after the page's own)
SHARED = {"clink", "coins", "thud", "creak", "footsteps", "chop", "knock", "lock"}
SFX = {
    "anklet": ("Silver ghungroo anklet bells jingling with three slow footsteps in a silent stone palace at night, spooky, close, no music", 2.6),
    "growl": ("Loud funny cartoon stomach growl, long hungry belly rumble", 1.6),
    "clink": ("One gold coin clinking against the inside of a brass pot, single short metallic clink", 0.8),
    "coins": ("Many gold coins pouring out of a brass pot onto a stone floor, bright jingling cascade", 2.2),
    "thud": ("Cartoon man fainting and falling flat on a stone floor, heavy comic thud", 1.0),
    "creak": ("Heavy old wooden palace door creaking slowly", 1.6),
    "laugh": ("Deep spooky ghost laugh with echo in an empty hall, ha ha ha", 2.2),
    "gasp": ("A royal court crowd gasping in shock all at once", 1.2),
    "footsteps": ("Soft sneaking footsteps on a stone floor at night, four slow tiptoe steps", 2.0),
    "chop": ("Knife chopping onions fast on a wooden board", 1.6),
    "knock": ("Two loud knocks on a heavy wooden door", 1.0),
    "lock": ("Heavy iron padlock snapping shut with a click", 0.8),
}


def make(sid, force=False):
    out = (SHARED_DIR if sid in SHARED else HERE) / f"{sid}.mp3"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and not force:
        return
    text, dur = SFX[sid]
    req = urllib.request.Request(
        "https://api.elevenlabs.io/v1/sound-generation",
        data=json.dumps({"text": text, "duration_seconds": dur, "prompt_influence": 0.6}).encode(),
        headers={"xi-api-key": eleven_key(), "Content-Type": "application/json", "Accept": "audio/mpeg"},
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        out.write_bytes(r.read())
    print(f"{out.name}: {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    force = sys.argv[2:] if sys.argv[1:2] == ["--force"] else []
    for sid in SFX:
        make(sid, sid in force)
