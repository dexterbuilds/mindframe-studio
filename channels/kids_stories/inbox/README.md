# Script inbox

Scripts written ahead (by Claude's daily writer task), one video each, same shape as `../launch/*.json` (with `shots`).
Make takes the oldest file here that no video was made from yet (history.json `script_file`), so the file name order is
the making order: `YYYYMMDD-NN-slug.json`. Files stay here after use; history.json says which ones are done.
Check a script before pushing it:
`CHANNEL=kids_stories .venv/bin/python -m studio.produce prepare --script <file> --voice fake --no-judge --test`

Shots show what each line says (NICHE.md story craft 9): the room, the walk ("to"), the action ("hold", pose), the sound
("sfx"). Look at a still of every line before pushing, not just three.
