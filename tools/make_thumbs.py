"""Draw the 16:9 thumbnails for the weekly compilations with the render engine, in the channel's own style.

Each entry in channels/<niche>/thumbs/specs.json is one picture: a place, the characters (recurring ones keep their
cast.json look), one clear emotion, and a big title card. Output: channels/<niche>/thumbs/<name>.jpg, 1280x720
(YouTube's size). channel.yaml `compilation.series.<label>.thumbs` / `compilation.mix.thumbs` list which files a
compilation may use; studio/compilation.py takes them in turn so two weeks in a row never share one.
Why: research/2026-12-18.md (the leaders' thumbnails: one full-width scene, a big Devanagari title, one emotion).

  python tools/make_thumbs.py                 # all
  python tools/make_thumbs.py akbar-birbal-1  # one
macOS: export CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
The title must be true for every compilation the thumbnail can go on (no count in it: the count changes).
"""

import html
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from studio import common, compiler, writer  # noqa: E402

# The scene is drawn at 960x540 and saved at 4/3 scale (1280x720): characters come out smaller than at 1920x1080 relative
# to the frame, which leaves the top band free for the title.
W, H, SCALE = 960, 540, 1280 / 960
FRAME = 36  # 1.2 s into the beat
FONTS = common.ROOT / "engine" / "node_modules" / "@fontsource" / "baloo-2" / "files"
INK, CARD = "#1e1410", "#fff4dc"  # the kahani style's ink and card colours (engine/src/core/Overlays.tsx THEME.kahani)


def plan_for(cfg, name, spec):
    """the scene only: no title card, captions, tag or handle (the title is laid over it by title_page)"""
    title = spec["title"]
    script = writer.fix_cast(cfg, writer.normalize({"title": title, "cast": spec["cast"], "style": "kahani",
                                                    "lines": [{"speaker": "narrator", "text": title}]}))
    words = {"engine": "estimate", "duration": 3.0, "words": [],
             "lines": [{"i": 0, "speaker": "narrator", "text": title, "start": 0.3, "end": 2.8, "words": []}]}
    shot = {"line": 0, "place": spec["place"], "time": spec.get("time", "day"), "shot": spec.get("shot", "wide"),
            "move": "static", "mood": spec.get("mood", "happy"), "cut": "cut", "fx": spec.get("fx", []),
            "props": spec.get("props", []), "overlay": {"kind": "none"},
            "cast": [{k: c[k] for k in ("id", "x", "pose", "expression", "facing") if k in c} for c in spec["cast"]]}
    plan = compiler.compile_plan(cfg, script, words, [shot], "kahani", f"thumb-{name}")
    plan.update(width=W, height=H, captions=False, tag="", brand="")
    return plan


def title_page(bg, title):
    """HTML: the scene full-frame, one big title card across the top in the channel's card style (Baloo 2, the
    engine's Devanagari font, so Chrome shapes the Hindi exactly as in the videos)"""
    return f"""<!doctype html><meta charset="utf-8"><style>
@font-face {{font-family: B; font-weight: 800; src: url("{(FONTS / 'baloo-2-devanagari-800-normal.woff2').as_uri()}");}}
@font-face {{font-family: B; font-weight: 800; src: url("{(FONTS / 'baloo-2-latin-800-normal.woff2').as_uri()}");
  unicode-range: U+0000-00FF;}}
html, body {{margin: 0; width: 1280px; height: 720px; overflow: hidden;}}
body {{background: url("{bg.as_uri()}") center / cover;}}
.t {{position: absolute; top: 18px; left: 50%; transform: translateX(-50%); max-width: 1180px; white-space: nowrap;
  font: 800 80px/1.12 B; color: {INK}; background: {CARD}; padding: 14px 44px 4px; border: 8px solid {INK};
  border-radius: 34px; box-shadow: 0 12px 0 {INK};}}
</style><div class="t" id="t">{html.escape(title)}</div>
<script>const t = document.getElementById('t'); let s = 80;
while (t.scrollWidth > 1180 && s > 48) {{ s -= 2; t.style.fontSize = s + 'px'; }}</script>"""


def render(cfg, plan, title, out):
    chrome = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium")
    if not chrome:
        sys.exit("set CHROME to a Chrome/Chromium binary (see the top of this file)")
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        (d / "plan.json").write_text(json.dumps(plan, ensure_ascii=False))
        subprocess.run(["node", str(common.ROOT / "engine" / "scripts" / "render.mjs"), "--plan", str(d / "plan.json"),
                        "--stills", str(d), "--frames", str(FRAME), "--scale", f"{SCALE:.6f}"], check=True,
                       cwd=common.ROOT / "engine")
        bg = d / f"f{FRAME:06d}.jpg"
        (d / "t.html").write_text(title_page(bg, title), encoding="utf-8")
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        "--window-size=1280,720", "--virtual-time-budget=3000", f"--screenshot={d / 't.png'}",
                        (d / "t.html").as_uri()], check=True, capture_output=True)
        common.run(["ffmpeg", "-v", "error", "-y", "-i", d / "t.png", "-q:v", "2", out])


def main(names):
    cfg = common.load_config()
    folder = common.ROOT / "channels" / cfg["channel"]["niche"] / "thumbs"
    specs = json.loads((folder / "specs.json").read_text(encoding="utf-8"))
    for name, spec in specs.items():
        if names and name not in names:
            continue
        out = folder / f"{name}.jpg"
        render(cfg, plan_for(cfg, name, spec), spec["title"], out)
        print(f"{name}: {out}")


if __name__ == "__main__":
    main(sys.argv[1:])
