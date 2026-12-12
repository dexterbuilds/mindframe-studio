# Remakes (2026-12-12)

One file per queued video (`<vid>.json`): new shots for a video that was already made with the old engine, so its
pictures follow its words (NICHE.md story craft 9). `{"patch": [...]}` has one entry per line; each key replaces the
script's own shot (cast/props/sfx may be compact: `["id", x, pose, expression, "l|r|f", {to, walkAt, hold}]`,
`["prop", x, label?]`, `["sfx", "word it plays on"]`).

    python -m studio.remake --channel kids_stories --src <old work folder> --shots channels/kids_stories/remake/<vid>.json --replace video-<vid>

The old voice is reused (no TTS): voice.wav when the video was made locally, else the finished mix from the GitHub
run with only the new story sounds added on top.
