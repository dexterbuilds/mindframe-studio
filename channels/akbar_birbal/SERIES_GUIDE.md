# बीरबल फ़ाइल्स: weekly series guide

Owner decisions (2026-12-11/12): a separate Akbar-Birbal page; **one new 6-part series (case) every week**, parts
posted **Tue-Sun, one a day at 20:00 IST**; next week's case is chosen by **comment vote** on Part 6; a **weekly Claude
task** makes each series. The owner posts by hand: nothing on this page is ever queued or posted by a bot.

## Weekly rhythm

| Day | What happens |
|---|---|
| Sun 20:00 | Part 6 of the current case: finale + moral + 3 case options for next week ("कमेंट में बताओ") |
| Mon 12:00 | Vote closes. Owner (or Claude, if the owner says so in chat) writes the winner into `next-case.txt` |
| Mon 13:00 | Weekly task writes + renders the next case (6 parts) with ElevenLabs, puts videos + captions out for the owner |
| Tue-Sun 20:00 | Owner posts one part a day; pins the question as a comment |

If `next-case.txt` is missing or empty, the task picks the option it judges strongest and says so in its report. The
task deletes `next-case.txt` after using it.

## What every case must be

- Hindi (Devanagari), spoken and flowing, family audience: suspense first, comedy second, never scary-gory. Kids watch.
- A **fair-play mystery**: every clue is on screen before the reveal. Culprit is someone viewers met in Part 1-2.
- 6 parts. Each part: a 1-line recap (Parts 2-6), one new clue or twist, a cliffhanger, and a real comment question.
- Part 6: the reveal, a light funny punishment, a one-line moral spoken by Birbal, then **3 new case options** as a
  list overlay ("जादुई आईना?", ...) and the question "अगला केस आप चुनोगे... कमेंट में बताओ!".
- Classic Birbal tricks are welcome (चोर की दाढ़ी में तिनका, the perfumed tail, the shrinking sticks...) but don't
  reuse one already used (see `seasons.md`).
- Recurring cast: Akbar, Birbal, Mulla Do Pyaza (rival, comic, not always the culprit), Bhola the cook.

## Show what the words say (owner, 2026-12-12)

Owner feedback on the first cut of S1: "Scenes should change based on the narration... if we are saying kitchen, the
animation should walk towards kitchen, and all the actions should be properly shown." So **every line is one shot that
shows its own words**:

- **The room the line is in.** Kitchen -> `royal_kitchen`, treasury -> `treasury`, bedroom -> `royal_chamber`, a hall
  or a walk between rooms -> `corridor`, a locked room / someone's store -> `storeroom`, the court -> `palace`. Change
  the place the moment the story moves; never let two different rooms look like the same throne hall.
- **Movement is movement.** "चले रसोई की तरफ़" = a walk across the frame (`to`), not a figure standing still.
  "भागे" = `run` with a `to` past the frame edge. Someone arriving = walks in from outside (`x` 1.3 -> `to` 0.8).
- **Actions are visible.** Picking up = `crouch`; sniffing/showing a pinch of flour = hold `pinch`; chopping = `work` +
  hold `knife` + prop `board`; a guilty beard-brush or thinking = `stroke_beard`; fainting = `lie` + sfx `thud`;
  carrying the hawan kalash = hold `kalash`; tipping it over = hold `kalash_tip` + prop `coins_spill` + sfx `coins`.
- **Every sound the words name is heard and seen**: `sfx` plays the sound and draws its sound-word (छन… छन…, खन!,
  गुर्र्र्र…, धड़ाम!). Put it at the moment it's said (`at` 0..1 of the line).
- Talking to someone: both in the shot, facing each other (speaker `talk`, listener reacting).
- Props are drawn behind people: put a clue (flour, onion, chest) where nobody stands, and above the caption zone.

## Hard limits (each cost a render cycle once)

- **Length:** 135-148 Hindi words and at most 15 lines per part. ElevenLabs reads about 0.5 s a word: that gives
  65-84 s with the 4 s end card. Never over 88 s.
- **ElevenLabs credits cost the owner money.** One voicing pass per part. Changing shots, props, sound or music needs
  no new voice: re-render with `--reuse-voice out/<old vid>` (lines must be word-for-word the same). Never re-voice for
  a visual fix; never make test voicings or new sound effects unless the owner asks. Sound effects already exist in
  `channels/akbar_birbal/sfx/` (reuse them).
- **Cast:** 3 people per part by default, at most 3 in one shot. A part may set `max_cast=4` in `part(...)` when a 4th
  person is only seen (e.g. the ghost in a recap); speakers still at most 3 voices.
- **Engine vocabulary only** (studio/compiler.py, `series/s1/build.py` shows every one in use):
  - places: `palace` (darbar, throne), `treasury`, `royal_kitchen`, `corridor`, `royal_chamber`, `storeroom`, and
    outside `village`, `forest`, `lake`, `mountain`, `park` (never `kitchen`/`office`: modern rooms)
  - poses: stand sit walk run crouch lie head_in_hands stroke_beard wave point talk cheer work
  - walking: actor `to` (end x; -0.35..1.35, past the edge = off screen) and `at` (start, 0..1 of the line)
  - holds: lamp, kalash, kalash_tip, pinch, onion, knife, laddoo, coin, book, rope, pot (on the head!), flower, rose, lotus,
    cotton, potli, scroll
  - props: flour, onion, coins_spill, board, laddoos, hawan, lock, chest (label "gold" full of gold / "empty"; "open" = grey stones), diya,
    pot_fire, crowd, cart, bucket, books, plants, stars, camel, kite, bonfire, rocks, birds
  - sfx: anklet, growl, clink, coins, thud, creak, laugh, gasp, footsteps (no word), chop, knock, lock; `word=` to
    change the drawn word, `word=""` for none
  - looks: `anklets: true` (ghungroo on the feet), `ghost: true` (pale glow)
- Hats: `turban` (colour = `accent`), `crown`, `gamchha`. **Never `cap`** (draws a baseball cap).
- Characters always wear shoes. People + the camel only: no other animals can be drawn (a "missing parrot" must stay
  off screen).
- Night rooms (treasury, corridor, ...) are dark with torch light; carry a `lamp` at night.
- Camel prop: scale `s: 0.55`, character at x 0, camel at x 0.28, wide + drift.
- **Voices:** only owner-approved ElevenLabs voices (channel.yaml `voice.elevenlabs.voices`). A new character reuses
  one of those voice ids: add to its cast entry `"voice": {"eleven": "<id>", "edge": "hi-IN-MadhurNeural"}`, never the
  same voice as another speaker in the same part. **No female speaking roles** until the owner approves a female
  ElevenLabs voice (narrate around them).

## How to make a case

1. Copy `series/s1/build.py` to `series/s<N>/build.py`, rewrite `PARTS` (and `CAST` for new people), run it.
2. Check words/lines per part (the build prints them).
3. Render each part (one at a time; wait if a kids-page render is running, `pgrep -f render.mjs`):
   `CHANNEL=akbar_birbal .venv/bin/python -m studio.produce all --script channels/akbar_birbal/series/s<N>/<file>.json --voice elevenlabs --no-judge --test`
   then copy `out/<vid>/final.mp4` to `test-videos/akbar-birbal-s<N>/<file>.mp4`.
4. Check: duration <= 88 s, `qc: OK` in the log, and **look at one frame from the middle of every line** next to its
   text: is it the right room, is the action in the words happening, is the sound-word there? Fix the shot and
   re-render with `--reuse-voice out/<that vid>` (no new voice).
5. Write `series/s<N>/POSTING.md` (copy-paste captions and pinned comment in Hinglish, i.e. Roman-letter Hindi,
   never Devanagari (owner 2026-12-13); dates Tue-Sun 20:00), add the case to
   `seasons.md`, commit the scripts (videos are gitignored) and push.
