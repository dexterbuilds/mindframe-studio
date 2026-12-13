"""MOTION PASS: makes a shot show what its line says, from the line's own words (owner, 2026-12-12: "if we are saying
kitchen, the animation should walk towards kitchen, and all the actions should be properly shown").
Hand-written and model shots often keep everyone standing in one room. Before the compiler checks a shot, this pass
adds what the words call for, and only what the shot does not already have:
  - a walk across the set on a movement verb (चला, दौड़ा, पहुँचा, ...), a run for दौड़/भाग
  - a sound effect on its word (दरवाज़ा -> creak, गिरा -> thud, सिक्के -> coins, ...), timed to that word
  - a held object when the line names one (दीया -> lamp, किताब -> book, ...)
  - a palace room when the line names it (ख़ज़ाना -> treasury, रसोई -> royal_kitchen, ...), kept for the next lines
    of the same palace scene
A channel turns it on with `motion_pass: true` (channel.yaml). Hand-directed series that already show every action
(the Akbar-Birbal page) leave it off, so their checked shots stay exactly as written."""

import copy
import re

# word (prefix match after punctuation is stripped) -> sound effect; a few words are too common to match alone
SFX_WORDS = [
    (("दरवाज़", "दरवाज", "किवाड़"), "creak"),
    (("खटखट", "ठकठक", "दस्तक", "खटखटा"), "knock"),
    (("धड़ाम", "धम्म", "धप्प", "गिरा", "गिरी", "गिरे", "गिरक", "फिसला", "फिसली", "फिसले", "टकराय", "टकराई", "टकराए"), "thud"),  # happened, not "गिरोगे"
    (("सिक्क", "मोहर", "अशर्फ़", "अशर्फ"), "coins"),
    (("छन्न", "छनाक", "छनछन", "चकनाचूर", "टूटा", "टूटी", "टूटे", "टूटकर", "फूटा", "फूटी", "फूटे", "फोड़"), "smash"),
    (("खनक", "खन"), "clink"),
    (("पायल", "पायलें", "पायलों", "घुँघरू", "घुंघरू"), "anklet"),  # whole words: not "पायलट"
    (("ताला", "ताले"), "lock"),
    (("काटने", "काटा", "काटी", "काटीं", "काटते", "काटकर"), "chop"),
    (("दबे", "चुपके"), "footsteps"),
]
# no laugh / gasp / growl here: the recorded ones are spooky (Akbar-Birbal ghost), and the kids page has none.
# "काट" only chops when there is something to cut
NEEDS = {"creak": ("खुल", "खोल", "बंद", "धकेल", "चरमर", "चूँ"),  # a door that moves, not "दरवाज़े के पास"
         "smash": ("छन्न", "छनाक", "चकनाचूर", "गुलदान", "फूलदान", "मटक", "घड़", "शीश", "गुल्लक", "बर्तन", "प्लेट", "खिड़की", "कप", "दीय", "मूर्ति", "आईन"),  # not "दिल टूटा"
         "chop": ("सब्ज़", "सब्ज", "लकड़", "प्याज़", "प्याज", "पेड़", "डाल", "फल")}
FALSE = {"गिर": ("गिरफ़्त", "गिरव"), "खन": ("खना", "खने", "खनि")}  # "रखना" etc. never reach here (prefix match), kept for safety

WALK = ("चला", "चली", "चले", "चल", "पहुँचा", "पहुँची", "पहुँचे", "पहुंचा", "पहुंची", "पहुंचे", "लौटा", "लौटी", "लौटे",
        "निकल", "घुसा", "घुसी", "घुसे", "आगे")  # not "निकला": a coin or an answer comes out too
RUN = ()  # verb forms only: "दौड़" alone is also the noun "race", "भाग्य" is luck
RUN_EXACT = {"भागा", "भागी", "भागे", "भागने", "भागते", "भागकर", "भागो", "दौड़ा", "दौड़ी", "दौड़े", "दौड़ता", "दौड़ती", "दौड़ते", "दौड़कर", "दौड़ने"}
NOT_WALK = {"पता", "काम", "चलो", "चलिए", "चलते", "चलता", "आगे-पीछे", "उड़"}  # "उड़ चला" = a rocket or kite  # "पता चला" = found out; "चलो" = let's
WALK_EXACT = {"चल", "आगे", "निकल", "भाग", "दौड़"}  # these only count as a whole word followed by a movement word
WALK_NEXT = ("पड़ा", "पड़ी", "पड़े", "दिया", "दिए", "दी", "बढ़ा", "बढ़ी", "बढ़े", "गया", "गई", "गए")

HOLD_WORDS = [
    (("कपास",), "cotton"),  # before फूल: "कपास का फूल" is a cotton boll
    (("गुलाब",), "rose"),
    (("कमल",), "lotus"),
    (("फूल", "गेंदा", "गेंदे", "चमेली"), "flower"),
    (("पोटली", "थैली", "थैला"), "potli"),
    (("फ़रमान", "फरमान", "चिट्ठी", "पत्र"), "scroll"),  # not "ख़त": it is inside ख़तरा
    (("दीया", "दीये", "दीपक", "दिया जला", "लालटेन", "मशाल"), "lamp"),
    (("किताब", "पोथी", "कॉपी", "बही", "ग्रंथ"), "book"),
    (("हथौड़",), "hammer"),
    (("रस्सी", "डोर"), "rope"),
    (("प्याज़", "प्याज"), "onion"),
    (("चाकू", "छुरी"), "knife"),
    (("कलश",), "kalash"),
    (("मटका", "मटके", "घड़ा", "घड़े", "बाल्टी"), "pot"),
    (("लड्डू",), "laddoo"),
    (("अंडा", "अंडे"), "egg"),
    (("सिक्का",), "coin"),
    (("अख़बार", "अखबार"), "newspaper"),
    (("बल्ला",), "bat"),
]
HOLD_VERB = ("लेकर", "लिए", "लिया", "पकड़", "उठा", "थाम", "हाथ", "पढ़", "लाया", "लाई", "लाए", "दिखा", "खाया", "खाई", "खाने", "खाते", "बजा", "ठोक",
             "खोल", "तोड़", "सूँघ", "सूंघ")  # word starts
# things a character only has to NAME in their own line to be shown holding them ("हुज़ूर... कपास का फूल!"): the owner
# wants the picture to show what the words say, in detail (2026-12-13). A question ("कौन सा फूल?") does not count.
SHOW_NAMED = {"cotton", "rose", "lotus", "flower", "potli", "scroll", "book"}
HOLD_EXACT = {"ली", "ले"}
FREE_POSE = ("stand", "walk", "talk", "sit", "point", "run")

# palace rooms: a word in the line moves a palace shot into that room
ROOM_WORDS = [
    (("ख़ज़ान", "खज़ान", "खजान", "तिजोरी"), "treasury"),
    (("रसोई", "रसोइ", "बावर्ची", "भोजनशाला"), "royal_kitchen"),
    (("गलियार", "बरामद"), "corridor"),
    (("शयनकक्ष", "शयन", "पलंग", "बिस्तर"), "royal_chamber"),
    (("भंडार", "गोदाम", "कोठरी"), "storeroom"),
]
HOME_ROOMS = {"royal_kitchen": "kitchen", "royal_chamber": "bedroom"}  # the same words in a home story
BACK_TO_COURT = ("दरबार", "सिंहासन")
CARRY = 2  # a room stays for this many following palace lines with no room word


def _words(text):
    return [re.sub("[^\\w\u0900-\u0963\u0966-\u097F]", "", w) for w in text.split()]  # drops "।" too


def _starts(w, keys):
    return any(w.startswith(k) for k in keys)


WHOLE = {"anklet"}  # ids matched on whole words only
NEG = {"ना", "न", "नहीं", "मत"}  # "ना घड़ा टूटे" = so the pot does not break


def _sfx_for(ln):
    """[(sfx id, word index)] for one line, at most 2, never the same id twice"""
    ws = _words(ln["text"])
    out = []
    for i, w in enumerate(ws):
        for keys, sid in SFX_WORDS:
            if any(out_id == sid for out_id, _ in out) or not (w in keys if sid in WHOLE else _starts(w, keys)):
                continue
            if any(x in NEG for x in ws[max(0, i - 2) : i]):
                continue
            if any(w.startswith(f) for f in FALSE.get(next((k for k in keys if w.startswith(k)), ""), ())):
                continue
            if sid in NEEDS and not any(_starts(x, NEEDS[sid]) for x in ws):
                continue
            out.append((sid, i))
            break
    return out[:2]


def _walk_kind(ln):
    """'run', 'walk' or None from the line's verbs"""
    ws = _words(ln["text"])
    for i, w in enumerate(ws):
        prev = ws[i - 1] if i else ""
        nxt = ws[i + 1] if i + 1 < len(ws) else ""
        if prev in NOT_WALK or w in NOT_WALK or nxt.startswith(("दिया", "दी", "दे", "दिए")):  # "लौटा दिया" = gave back
            continue
        if w in WALK_EXACT:
            if nxt.startswith(WALK_NEXT):
                return "run" if w in ("भाग", "दौड़") else "walk"
            continue
        if _starts(w, RUN) or w in RUN_EXACT:
            return "run"
        if w in WALK:
            return "walk"
    return None


def _hold_for(ln):
    text = ln["text"]
    ws = _words(text)
    thing = next((hold for keys, hold in HOLD_WORDS if any(k in text for k in keys)), None)
    if thing is None:
        return None
    if any(_starts(w, HOLD_VERB) or w in HOLD_EXACT for w in ws):
        return thing
    spoken = ln.get("speaker") not in (None, "", "narrator")
    if spoken and thing in SHOW_NAMED and "?" not in text:
        return thing
    return None


AT = ("में", "से", "तक", "के", "की", "पर", "वाले", "वाली")  # "रसोई में" is a place; "ख़ज़ाने का थोड़ा" is not


def _room_for(ln):
    ws = _words(ln["text"])
    for keys, room in ROOM_WORDS:
        for i, w in enumerate(ws):
            if _starts(w, keys) and i + 1 < len(ws) and ws[i + 1] in AT:
                return room
    return None


def _subject(cast, speaker, focus):
    """the actor the line is about: the focus, else the one speaker, else the only actor"""
    ids = [a.get("id") for a in cast]
    if focus in ids:
        return cast[ids.index(focus)]
    if speaker in ids:
        return cast[ids.index(speaker)]
    return cast[0] if len(cast) == 1 else None


def _word_at(ln, i):
    """fraction 0..1 of the line where word i starts (the voice's own timing)"""
    ws = ln.get("words") or []
    span = max(0.1, ln["end"] - ln["start"])
    if i < len(ws):
        return round(min(0.95, max(0.0, (ws[i]["s"] - ln["start"]) / span)), 3)
    return 0.3


class Pass:
    """one per video: remembers the room a palace scene moved into"""

    def __init__(self):
        self.room, self.left = None, 0
        self.heard = {}  # sfx id -> line indexes it was added on (each sound at most twice a video, 2+ lines apart)
        self.n = -1
        self.had = {}  # actor id -> (thing, line) last shown in their hand

    def shot(self, s, ln):
        self.n += 1
        s = copy.deepcopy(s) if isinstance(s, dict) else {}
        cast = [a for a in (s.get("cast") or []) if isinstance(a, dict)]
        s["cast"] = cast
        self._place(s, ln)
        if cast:
            self._walk(s, ln, cast)
            self._hold(s, ln, cast)
        self._sfx(s, ln, cast)
        return s

    def _place(self, s, ln):
        room = _room_for(ln)
        place = s.get("place")
        if place == "palace":
            if room:  # the hook (line 0) is a flash-forward: its room is not kept
                s["place"], self.room, self.left = room, room, (CARRY if ln.get("i", 1) else 0)
            elif self.room and self.left > 0 and not any(k in ln["text"] for k in BACK_TO_COURT):
                s["place"], self.left = self.room, self.left - 1
            else:
                self.room = None
        elif room in HOME_ROOMS and place in ("living_room", "bedroom", "kitchen"):
            s["place"] = HOME_ROOMS[room]
            self.room = None
        elif place not in (None, "palace") and place != self.room:
            self.room = None

    def _walk(self, s, ln, cast):
        if any(a.get("to") is not None for a in cast):
            return
        kind = _walk_kind(ln)
        walkers = [a for a in cast if a.get("pose") in ("walk", "run")]
        if not kind and not walkers:
            return
        a = walkers[0] if walkers else _subject(cast, ln.get("speaker"), s.get("focus"))
        if a is None or a.get("pose") not in ("stand", "talk", "walk", "run", None):
            return
        try:
            x = min(1.0, max(0.0, float(a.get("x", 0.5))))
        except (TypeError, ValueError):
            x = 0.5
        right = a.get("facing") == "right" or (a.get("facing") != "left" and x < 0.5)
        step = 0.55 if (kind or a.get("pose")) == "run" else 0.38
        a["pose"] = "run" if (kind == "run" or a.get("pose") == "run") else "walk"
        a["facing"] = "right" if right else "left"
        a["to"] = round(min(1.15, x + step) if right else max(-0.15, x - step), 3)
        others = [o for o in cast if o is not a]
        if others:  # never walk through the people standing in the way: stop short of the nearest one
            ahead = [float(o.get("x", 0.5)) for o in others if (float(o.get("x", 0.5)) > x) == right]
            if ahead:
                near = min(ahead, key=lambda v: abs(v - x))
                stop = near - 0.2 if right else near + 0.2
                if (stop - x) * (1 if right else -1) > 0.1:
                    a["to"] = round(stop, 3)
                else:
                    a["to"] = round(max(-0.15, x - step) if right else min(1.15, x + step), 3)
                    a["facing"] = "left" if right else "right"
        if ln.get("speaker") == a.get("id"):
            a["walkAt"] = 0.1

    def _hold(self, s, ln, cast):
        for a in cast:
            if a.get("hold"):
                self.had[a.get("id")] = (a["hold"], self.n)
        if any(a.get("hold") for a in cast):
            return
        hold = _hold_for(ln)
        a = _subject(cast, ln.get("speaker"), s.get("focus")) if hold else None
        if a is not None and a.get("pose", "stand") in FREE_POSE:
            a["hold"] = hold
            self.had[a.get("id")] = (hold, self.n)
            return
        # still holding it: a thing shown in the last two lines stays in that hand while the words keep naming it
        text = ln["text"]
        for a in cast:
            thing, n = self.had.get(a.get("id"), (None, -9))
            keys = next((k for k, h in HOLD_WORDS if h == thing), ())
            if thing and self.n - n <= 2 and any(k in text for k in keys) and a.get("pose", "stand") in FREE_POSE:
                a["hold"] = thing
                self.had[a.get("id")] = (thing, self.n)
                return

    def _sfx(self, s, ln, cast):
        if s.get("sfx"):
            return
        got = [(sid, i) for sid, i in _sfx_for(ln) if len(self.heard.get(sid, [])) < 2 and all(self.n - k >= 2 for k in self.heard.get(sid, []))]
        if not got:
            return
        for sid, _ in got:
            self.heard.setdefault(sid, []).append(self.n)
        xs = [float(a.get("to", a.get("x", 0.5))) for a in cast] or [0.5]
        s["sfx"] = [{"id": sid, "at": _word_at(ln, i), "x": round(min(0.85, max(0.15, xs[0])), 3)} for sid, i in got]


def apply(shots, lines):
    """-> new shot list, one per line, with the motion the words call for (shots are not changed in place)"""
    p = Pass()
    return [p.shot(shots[i] if i < len(shots) else {}, ln) for i, ln in enumerate(lines)]
