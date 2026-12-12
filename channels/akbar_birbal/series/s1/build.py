"""Builds the 6 part scripts of Birbal Files S1 "शाही ख़ज़ाने का भूत" (one JSON per part, same shape as inbox scripts).
Every line is one shot that SHOWS what the line says: the room it happens in, who walks where (to=), what is in their
hands (hold=), the sounds it names (sfx, drawn as sound-words too). Edit the parts here, then:
    python channels/akbar_birbal/series/s1/build.py"""
import copy
import json
from pathlib import Path

HERE = Path(__file__).parent
BASE = json.loads((HERE.parents[1] / "cast.json").read_text())["cast"]
VOICE = next(c for c in BASE if c["id"] == "akbar")["voice"]


def base(cid):
    c = copy.deepcopy(next(c for c in BASE if c["id"] == cid))
    c.pop("bio", None)
    return c


CAST = {
    "akbar": base("akbar"),
    "birbal": base("birbal") | {"role": "witty minister, the detective"},
    "mulla": {"id": "mulla", "name": "Mulla Do Pyaza", "gender": "male", "role": "courtier, Birbal's jealous rival (secretly the ghost)", "voice": VOICE,
              "look": {"hairStyle": "short", "hair": "#7a7a85", "skin": "#c68b62", "top": "#3a5a40", "outfit": "kurti", "bottom": "#f4f1ea",
                       "accent": "#f4f1ea", "hat": "turban", "beard": True, "mustache": True, "body": "slim", "height": 1.1, "glasses": False}},
    "bhoot": {"id": "bhoot", "name": "Bhoot", "gender": "male", "role": "tall white ghost (a man covered in flour)", "voice": VOICE,
              "look": {"hairStyle": "short", "hair": "#f4f1ea", "skin": "#f6d5bd", "top": "#f4f1ea", "outfit": "kurti", "bottom": "#f4f1ea",
                       "accent": "#f4f1ea", "beard": True, "mustache": True, "body": "slim", "height": 1.1, "glasses": False,
                       "anklets": True, "ghost": True}},
    "bhola": {"id": "bhola", "name": "Bhola", "gender": "male", "role": "royal cook, short and round, scared of ghosts", "voice": VOICE,
              "look": {"hairStyle": "bald", "hair": "#1f1a24", "skin": "#a66e4a", "top": "#f2d16b", "outfit": "shirt", "bottom": "#3d405b",
                       "accent": "#d62828", "hat": "gamchha", "mustache": True, "beard": False, "body": "round", "height": 0.92, "glasses": False}},
}


def A(cid, x=0.5, pose="stand", expr="neutral", facing="front", hold=None, to=None, at=None):
    """one actor; to = walk/run to this x during the line (past 0..1 = in/out of frame), at = when the walk starts (0..1)"""
    a = {"id": cid, "x": x, "pose": pose, "expression": expr, "facing": facing}
    if hold:
        a["hold"] = hold
    if to is not None:
        a["to"] = to
    if at:
        a["walkAt"] = at
    return a


def X(sid, at=0.2, x=None, word=None):
    """a sound effect at this point of the line (0..1); its sound-word is drawn too (word='' for none)"""
    e = {"id": sid, "at": at}
    if x is not None:
        e["x"] = x
    if word is not None:
        e["word"] = word
    return e


def ov(kind="none", text=None, items=None):
    o = {"kind": kind}
    if text:
        o["text"] = text
    if items:
        o["items"] = items
    return o


def L(spk, text, cast, shot="wide", move="drift", place=None, time=None, o=None, props=None, fx=None, mood="mystery", bubble=None, sfx=None):
    """one line = one shot. place/time carry on from the line before unless given (a new room = a new place)."""
    return {"spk": spk, "text": text, "cast": cast, "shot": shot, "move": move, "place": place, "time": time, "o": o or ov(),
            "props": props or [], "fx": fx or [], "mood": mood, "bubble": bubble, "sfx": sfx or []}


def part(n, slug, title, topic, question, caption, cast, beats, max_cast=3):
    lines, shots = [], []
    place, time = "palace", "day"
    for i, b in enumerate(beats):
        place, time = b["place"] or place, b["time"] or time
        lines.append({"speaker": b["spk"], "text": b["text"]})
        s = {"line": i, "place": place, "time": time, "cast": b["cast"], "shot": b["shot"], "move": b["move"], "overlay": b["o"],
             "props": b["props"], "fx": b["fx"], "mood": b["mood"], "cut": "cut"}
        if b["spk"] != "narrator":
            s["focus"] = b["spk"]
        if b["bubble"]:
            s["bubble"] = b["bubble"]
        if b["sfx"]:
            s["sfx"] = b["sfx"]
        shots.append(s)
    out = {
        "slug": f"birbal-files-s1-{n}-{slug}", "tag": "बीरबल फ़ाइल्स", "title": title, "topic": topic, "question": question,
        "caption": caption, "hashtags": ["#akbarbirbal", "#birbal", "#mysterystory", "#hindistory", "#bhoot"],
        "cast": [CAST[c] for c in cast], "lines": lines, "shots": shots, "style": "kahani", "language": "hi", "format": "story",
    }
    if max_cast != 3:
        out["max_cast"] = max_cast
    return out


N = "narrator"
# rooms: royal_chamber (Akbar's bedroom), corridor, royal_kitchen, treasury (vault door), storeroom (locked room), palace (darbar)
EMPTY_CHEST = {"id": "chest", "x": 0.74, "label": "empty"}
FLOUR = {"id": "flour", "x": 0.55}
CROWD = {"id": "crowd", "x": 0.5}

PARTS = []

# ---------------------------------------------------------------- Part 1: the ghost appears, 100 coins gone, white powder
PARTS.append(part(
    1, "aadhi-raat-ka-bhoot", "शाही ख़ज़ाने में भूत! 👻 भाग 1/6",
    "Birbal Files S1 part 1/6: at midnight hungry Akbar sneaks to the kitchen, hears anklet bells and sees a tall white ghost at the treasury; he runs. Morning: 100 gold coins gone. Birbal jokes ghosts don't need gold and finds white powder on the floor. Viewers guess what the powder is.",
    "ये सफ़ेद चीज़ क्या है? कमेंट में अंदाज़ा लगाओ!",
    "बीरबल फ़ाइल्स, भाग 1/6 👻 आधी रात, छन-छन की आवाज़, और शाही ख़ज़ाने के दरवाज़े पर एक सफ़ेद भूत! सौ मोहरें गायब... और ज़मीन पर एक सुराग़। आपका अंदाज़ा क्या है?",
    ["akbar", "bhoot", "birbal"], [
        # the sleeping palace: Akbar awake in his bedroom
        L(N, "आधी रात। पूरा महल सो रहा था... सिवाय बादशाह अकबर के।", [A("akbar", 0.35, "sit", "tired", "right")], "wide", "push_in", "royal_chamber", "night", ov("title", "बीरबल फ़ाइल्स • भाग 1")),
        # tummy growls; he tiptoes down the corridor with a lamp, toward the kitchen
        L(N, "पेट में चूहे दौड़ रहे थे। चुपके से चले रसोई की तरफ़... लड्डू खाने।", [A("akbar", -0.15, "walk", "happy", "right", hold="lamp", to=0.95, at=0.3)], "medium", "static", "corridor", "night", mood="upbeat", sfx=[X("growl", 0.05), X("footsteps", 0.45, word="")]),
        # he freezes: anklet bells in the dark
        L(N, "तभी... छन... छन... छन...", [A("akbar", 0.55, "stand", "anxious", "right", hold="lamp")], "close", "push_in", sfx=[X("anklet", 0.12)]),
        # the treasury: a tall white ghost at the vault door; Akbar peeks from the side
        L(N, "ख़ज़ाने के दरवाज़े पर खड़ा था... एक लंबा, सफ़ेद भूत!", [A("akbar", 0.02, "crouch", "anxious", "right", hold="lamp"), A("bhoot", 0.85, "walk", "angry", "left", to=0.58)], "wide", "push_in", "treasury", "night", props=[{"id": "flour", "x": 0.82}], fx=["dust"], mood="tense", sfx=[X("anklet", 0.0, x=0.7)]),
        L("bhoot", "हा हा हा! ये ख़ज़ाना अब मेरा है!", [A("bhoot", 0.55, "point", "angry", "left")], "close", "push_in", fx=["storm_cloud"], mood="tense", bubble="ख़ज़ाना मेरा है!"),
        L("akbar", "भ... भ... भूत! बचाओ!", [A("akbar", 0.3, "stand", "surprised", "right", hold="lamp")], "close", "static", fx=["speed_lines"], mood="tense", bubble="भ... भूत!"),
        # the emperor runs for his life down the corridor
        L(N, "हिंदुस्तान के बादशाह, लड्डू छोड़कर ऐसे भागे... जैसे पीछे शेर पड़ा हो!", [A("akbar", 1.25, "run", "surprised", "left", hold="lamp", to=-0.35)], "wide", "static", "corridor", "night", fx=["speed_lines"], mood="upbeat", sfx=[X("footsteps", 0.1, word="धप! धप! धप!")]),
        # morning: an empty chest in the treasury
        L(N, "सुबह ख़ज़ाने की गिनती हुई... और सौ सोने की मोहरें गायब!", [A("birbal", 0.22, "stand", "surprised", "right")], "wide", "push_in", "treasury", "day", ov("stat", "मोहरें गायब", ["100"]), props=[EMPTY_CHEST], mood="tense"),
        L("akbar", "बीरबल! हमने अपनी आँखों से भूत देखा है!", [A("birbal", 0.22, "stand", "calm", "right"), A("akbar", 0.78, "talk", "anxious", "left")], "medium", "push_in", mood="tense", bubble="हमने भूत देखा!"),
        L("birbal", "जहाँपनाह, भूत को सोने की मोहरें किसलिए? भूतों का बाज़ार लगता है क्या?", [A("birbal", 0.22, "talk", "happy", "right"), A("akbar", 0.78, "stand", "angry", "left")], "medium", "drift", mood="upbeat", bubble="भूतों का बाज़ार?"),
        L("akbar", "मज़ाक नहीं, बीरबल! तीन दिन में भूत पकड़ो!", [A("akbar", 0.6, "point", "angry", "left")], "close", "push_in", o=ov("keypoint", "तीन दिन में भूत पकड़ो!"), mood="tense"),
        # Birbal walks up to the vault door; white powder on the floor
        L(N, "बीरबल पहुँचे ख़ज़ाने के दरवाज़े पर। ज़मीन पर कुछ सफ़ेद-सफ़ेद बिखरा था।", [A("birbal", -0.2, "walk", "calm", "right", to=0.3)], "wide", "static", props=[FLOUR], fx=["dust"]),
        # he picks a pinch up and sniffs it
        L(N, "बीरबल ने उँगली से उठाया... सूँघा...", [A("birbal", 0.35, "stand", "surprised", "right", hold="pinch")], "close", "push_in", props=[FLOUR], fx=["sparkles"]),
        L("birbal", "अहा! ये भूत... कोई भूत नहीं है!", [A("birbal", 0.35, "point", "happy", "right", hold="pinch")], "close", "push_in", props=[FLOUR], fx=["light_rays"], bubble="ये भूत नहीं है!"),
        L(N, "तो बताओ, ये सफ़ेद चीज़ क्या थी? कमेंट में लिखो... जवाब कल!", [A("akbar", 0.15, "stand", "surprised", "right"), A("birbal", 0.85, "stand", "happy", "left", hold="pinch")], "wide", "drift", o=ov("list", None, ["राख?", "चूना?", "आटा?"]), props=[{"id": "flour", "x": 0.5}]),
    ]))

# ---------------------------------------------------------------- Part 2: it's flour -> cook Bhola blamed; ghost returns while Bhola is locked up
PARTS.append(part(
    2, "aate-ka-suraag", "भूत का सुराग़: आटा! 👻 भाग 2/6",
    "Birbal Files S1 part 2/6: the white powder is flour, which leads to the royal kitchen and cook Bhola, covered in flour. Mulla Do Pyaza blames Bhola and pitches a 1000-coin ghost hawan. Birbal notes the ghost was tall and Bhola is short. Bhola is locked up anyway, and that night the ghost comes again.",
    "अगर भोला भूत नहीं, तो भूत कौन है? कमेंट में लिखो!",
    "बीरबल फ़ाइल्स, भाग 2/6 🔍 सुराग़ निकला आटा... और आटा मिलता है शाही रसोई में! पर भोला को बंद करने के बाद भी भूत फिर आया। अब बताओ, असली भूत कौन? (भाग 1 पहले देखो)",
    ["birbal", "mulla", "bhola", "bhoot"], [
        # recap: the ghost at the vault door, the powder
        L(N, "पिछली बार: भूत, सौ मोहरें गायब, और ज़मीन पर सफ़ेद पाउडर।", [A("bhoot", 0.62, "stand", "angry", "left")], "wide", "push_in", "treasury", "night", ov("title", "बीरबल फ़ाइल्स • भाग 2"), props=[{"id": "flour", "x": 0.3}], sfx=[X("anklet", 0.05)]),
        L("birbal", "ये है... आटा!", [A("birbal", 0.35, "point", "happy", "right", hold="pinch")], "close", "push_in", "treasury", "day", ov("keypoint", "सुराग़ 1: आटा"), props=[FLOUR], fx=["sparkles"], mood="upbeat"),
        # off to the kitchen
        L(N, "आधी रात को आटा? वो मिलता है... शाही रसोई में!", [A("birbal", -0.2, "walk", "calm", "right", to=1.2)], "wide", "static", "corridor", "day"),
        # the royal kitchen: Bhola kneading, flour flying, Birbal walks in
        L(N, "रसोई में मिले भोला रसोइया... सिर से पैर तक आटे में सने हुए।", [A("birbal", -0.25, "walk", "calm", "right", to=0.1), A("bhola", 0.6, "work", "happy", "left", hold="pinch")], "wide", "push_in", "royal_kitchen", "day", props=[{"id": "flour", "x": 0.45}], fx=["dust"], mood="upbeat"),
        # Mulla barges in from the right
        L(N, "तभी टपक पड़े... मुल्ला दो प्याज़ा।", [A("bhola", 0.3, "stand", "surprised", "right"), A("mulla", 1.3, "walk", "angry", "left", to=0.78)], "wide", "static", mood="tense", sfx=[X("footsteps", 0.0, word="")]),
        L("mulla", "पकड़ लिया! यही है भूत! आटा भी इसी के पास है!", [A("bhola", 0.25, "stand", "anxious", "right"), A("mulla", 0.78, "point", "angry", "left")], "medium", "push_in", fx=["speed_lines"], mood="tense", bubble="यही है भूत!"),
        L("bhola", "मैं? भूत? हुज़ूर, मुझे तो भूत के नाम से ही चक्कर...", [A("bhola", 0.4, "talk", "anxious", "right")], "close", "push_in", mood="tense", bubble="मैं? भूत?"),
        # he faints flat on the floor
        L(N, "और भोला... वहीं धड़ाम! बेहोश!", [A("bhola", 0.3, "lie", "tired", "front"), A("mulla", 0.8, "stand", "surprised", "left")], "wide", "static", mood="upbeat", sfx=[X("thud", 0.3, x=0.3)]),
        L("mulla", "नाटक कर रहा है! बड़ा हवन करवाना पड़ेगा। बस हज़ार मोहरें लगेंगी।", [A("mulla", 0.6, "stroke_beard", "happy", "left")], "close", "push_in", o=ov("keypoint", "हवन = 1000 मोहरें"), mood="tense"),
        L(N, "पर बीरबल कुछ और ही सोच रहे थे।", [A("birbal", 0.35, "stroke_beard", "calm", "right")], "close", "push_in", fx=["thought_cloud"]),
        L("birbal", "भूत तो बहुत लंबा था। और हमारा भोला? ठिगना, गोल-मटोल!", [A("birbal", 0.22, "point", "happy", "right"), A("bhola", 0.78, "stand", "surprised", "left")], "medium", "drift", mood="upbeat", bubble="भूत लंबा था!"),
        # locked in the storeroom for the night
        L(N, "फिर भी, मुल्ला की ज़िद पर, भोला को रात भर कमरे में बंद किया गया।", [A("bhola", 0.75, "sit", "sad", "left")], "wide", "pull_out", "storeroom", "night", props=[{"id": "lock", "x": 0.37}], mood="sad", sfx=[X("lock", 0.55, x=0.37)]),
        # midnight, the corridor: the bells again
        L(N, "आधी रात... फिर वही आवाज़... छन... छन... छन...", [A("birbal", 0.4, "stand", "anxious", "right", hold="lamp")], "close", "push_in", "corridor", "night", sfx=[X("anklet", 0.35)]),
        # the ghost is back at the treasury, though Bhola is locked up
        L(N, "भूत फिर आया! जबकि भोला ताले में बंद था!", [A("birbal", 0.05, "stand", "surprised", "right", hold="lamp"), A("bhoot", 0.9, "walk", "angry", "left", to=0.62)], "wide", "push_in", "treasury", "night", ov("keypoint", "भोला बंद... फिर भी भूत!"), fx=["storm_cloud"], mood="tense", sfx=[X("anklet", 0.0, x=0.75)]),
        L(N, "तो भूत कौन है? अपना शक कमेंट में लिखो!", [A("birbal", 0.5, "stroke_beard", "calm", "front", hold="lamp")], "wide", "drift", o=ov("list", None, ["कोई दरबारी?", "असली भूत?", "कोई और?"])),
    ], max_cast=4))

# ---------------------------------------------------------------- Part 3: Birbal's night watch; the ghost drops a half-eaten onion
PARTS.append(part(
    3, "pyaaz-wala-bhoot", "भूत प्याज़ खाता है?! 🧅 भाग 3/6",
    "Birbal Files S1 part 3/6: Birbal keeps watch outside the treasury, Akbar hides behind a pillar and his stomach growls. The tall white ghost comes; Birbal politely compliments its anklets; the ghost flees and drops a half-eaten onion. Who in court loves onions most?",
    "दरबार में प्याज़ का सबसे बड़ा शौक़ीन कौन? कमेंट में नाम लिखो!",
    "बीरबल फ़ाइल्स, भाग 3/6 🧅 बीरबल और बादशाह, आधी रात, भूत के सामने! और भूत छोड़ गया एक अजीब सुराग़... आधा खाया प्याज़! शक किस पर है?",
    ["akbar", "birbal", "bhoot"], [
        L(N, "अब बीरबल ने ठान लिया... आज रात भूत से ख़ुद मिलेंगे!", [A("birbal", -0.15, "walk", "calm", "right", hold="lamp", to=0.6)], "wide", "static", "corridor", "night", ov("title", "बीरबल फ़ाइल्स • भाग 3")),
        # the stake-out: Birbal sits by the vault, Akbar hides behind the coin heap
        L(N, "ख़ज़ाने के बाहर बैठे बीरबल... और खंभे के पीछे छुपे बादशाह अकबर।", [A("birbal", 0.3, "sit", "calm", "right", hold="lamp"), A("akbar", 0.95, "crouch", "anxious", "left")], "wide", "drift", "treasury", "night"),
        L("akbar", "बीरबल... अगर भूत ने हमें खा लिया तो?", [A("birbal", 0.3, "sit", "calm", "right", hold="lamp"), A("akbar", 0.9, "crouch", "anxious", "left")], "close", "push_in", mood="tense", bubble="भूत ने खा लिया तो?"),
        L("birbal", "घबराइए मत, जहाँपनाह। ये भूत मोहरें खाता है... बादशाह नहीं।", [A("birbal", 0.3, "sit", "happy", "right", hold="lamp"), A("akbar", 0.9, "crouch", "anxious", "left")], "close", "drift", mood="upbeat", bubble="ये मोहरें खाता है!"),
        # a scary growl... it's Akbar's stomach
        L(N, "तभी... गुर्र्र्र... डरावनी आवाज़! पर ये भूत नहीं... बादशाह का पेट था!", [A("birbal", 0.3, "sit", "surprised", "right", hold="lamp"), A("akbar", 0.85, "stand", "surprised", "left")], "medium", "push_in", mood="upbeat", sfx=[X("growl", 0.1, x=0.85)]),
        L("akbar", "माफ़ करना... कल लड्डू खा ही नहीं पाए थे।", [A("akbar", 0.75, "talk", "happy", "left")], "close", "static", mood="upbeat", bubble="लड्डू रह गए थे..."),
        L(N, "और फिर... छन... छन... छन...", [A("birbal", 0.3, "stand", "anxious", "right", hold="lamp"), A("akbar", 0.85, "crouch", "anxious", "left")], "wide", "push_in", fx=["dust"], sfx=[X("anklet", 0.2, x=0.6)]),
        # the ghost glides in, lamp in hand
        L(N, "सफ़ेद भूत! लंबा... बहुत लंबा... हाथ में दिया।", [A("birbal", 0.05, "stand", "surprised", "right"), A("bhoot", 1.25, "walk", "angry", "left", hold="lamp", to=0.62)], "wide", "static", fx=["dust"], mood="tense", sfx=[X("anklet", 0.05, x=0.9)]),
        L("bhoot", "कौन है वहाँ? भाग जाओ, वरना श्राप दे दूँगा!", [A("bhoot", 0.62, "point", "angry", "left", hold="lamp")], "close", "push_in", fx=["storm_cloud"], mood="tense", bubble="भाग जाओ!"),
        L("birbal", "नमस्ते भूत जी! आपकी पायल बड़ी सुंदर है। कहाँ से ख़रीदी?", [A("birbal", 0.22, "wave", "happy", "right"), A("bhoot", 0.78, "stand", "surprised", "left", hold="lamp")], "medium", "drift", mood="upbeat", bubble="पायल कहाँ से ली?"),
        # the ghost freezes, then runs off, bells jangling
        L(N, "भूत एक पल को रुका... फिर सिर पर पैर रखकर भागा!", [A("birbal", 0.2, "stand", "happy", "right"), A("bhoot", 0.75, "run", "anxious", "right", hold="lamp", to=1.4, at=0.35)], "wide", "static", fx=["speed_lines"], mood="upbeat", sfx=[X("anklet", 0.4, x=0.9, word="छन! छन! छन!")]),
        # something fell: Birbal bends down for it
        L(N, "भागते हुए कुछ गिरा। बीरबल ने उठाया... आधा खाया हुआ प्याज़!", [A("birbal", 0.3, "crouch", "surprised", "right")], "medium", "push_in", props=[{"id": "onion", "x": 0.55}], fx=["sparkles"]),
        L("akbar", "भूत... प्याज़ खाता है?!", [A("birbal", 0.2, "stand", "happy", "right", hold="onion"), A("akbar", 0.75, "talk", "surprised", "left")], "medium", "push_in", mood="upbeat", bubble="प्याज़?!"),
        L("birbal", "जहाँपनाह, ये भूत नहीं, इंसान है। लंबा है... और इसे प्याज़ बहुत पसंद है!", [A("birbal", 0.25, "talk", "happy", "right", hold="onion"), A("akbar", 0.78, "stand", "surprised", "left")], "medium", "push_in", o=ov("keypoint", "सुराग़ 2: आधा खाया प्याज़ 🧅"), fx=["light_rays"], bubble="ये इंसान है!"),
        L(N, "दरबार में प्याज़ का सबसे बड़ा शौक़ीन कौन? कमेंट में नाम लिखो!", [A("birbal", 0.22, "stand", "calm", "right", hold="onion"), A("akbar", 0.78, "stroke_beard", "neutral", "left")], "wide", "drift", o=ov("list", None, ["सुराग़: आटा", "लंबा कद", "आधा प्याज़"])),
    ]))

# ---------------------------------------------------------------- Part 4: Mulla's hawan + "ghost's message": Birbal must leave; the pot clinks
PARTS.append(part(
    4, "birbal-mahal-se-bahar", "बीरबल महल से बाहर?! 😱 भाग 4/6",
    "Birbal Files S1 part 4/6: Mulla Do Pyaza arrives with a hawan pot and claims the ghost told him in a dream that the coins return only if Birbal leaves. He forbids anyone to touch the pot; it clinks when he bends. Three days are over: Akbar orders Birbal out of the palace. Birbal asks for one last night.",
    "क्या बीरबल की नौकरी बचेगी? कमेंट में बताओ!",
    "बीरबल फ़ाइल्स, भाग 4/6 😱 भूत का 'संदेश': बीरबल को महल से निकालो! तीन दिन पूरे, भूत अब भी आज़ाद... और मुल्ला के कलश से आई एक अजीब आवाज़। क्या आपने सुराग़ पकड़ा?",
    ["akbar", "birbal", "mulla"], [
        # the darbar: Akbar on the throne, Mulla walks in hugging the kalash
        L(N, "तीसरी सुबह। मुल्ला दो प्याज़ा पहुँचे दरबार में... हाथ में हवन का कलश।", [A("akbar", 0.5, "sit", "neutral", "front"), A("mulla", 1.3, "walk", "happy", "left", hold="kalash", to=0.85)], "wide", "static", "palace", "day", ov("title", "बीरबल फ़ाइल्स • भाग 4")),
        L("mulla", "जहाँपनाह! कल रात भूत ने मेरे सपने में आकर संदेश दिया है!", [A("mulla", 0.78, "talk", "surprised", "left", hold="kalash")], "close", "push_in", fx=["thought_cloud"], bubble="भूत का संदेश!"),
        L("akbar", "क्या संदेश, मुल्ला जी?", [A("akbar", 0.5, "sit", "anxious", "right")], "close", "static", mood="tense", bubble="क्या संदेश?"),
        L("mulla", "भूत कहता है: जब तक बीरबल महल में है, मोहरें वापस नहीं आएँगी!", [A("birbal", 0.18, "stand", "surprised", "right"), A("mulla", 0.82, "point", "angry", "left", hold="kalash")], "medium", "push_in", o=ov("keypoint", "भूत कहता है: बीरबल को निकालो!"), fx=["storm_cloud"], mood="tense"),
        L(N, "पूरा दरबार सन्न।", [A("birbal", 0.15, "stand", "surprised", "right"), A("akbar", 0.5, "sit", "surprised", "front"), A("mulla", 0.85, "stand", "happy", "left", hold="kalash")], "wide", "pull_out", props=[CROWD], mood="tense", sfx=[X("gasp", 0.05)]),
        L("birbal", "बड़ा समझदार भूत है। मेरा नाम तक याद है!", [A("birbal", 0.3, "talk", "happy", "right")], "close", "drift", mood="upbeat", bubble="समझदार भूत है!"),
        # Mulla sets up the hawan, clutching the kalash
        L("mulla", "हँसो मत! हवन होगा, और ये कलश कोई नहीं छुएगा... भूत नाराज़ हो जाएगा!", [A("mulla", 0.8, "talk", "angry", "left", hold="kalash")], "medium", "push_in", props=[{"id": "hawan", "x": 0.3}], mood="tense", bubble="कलश मत छूना!"),
        L(N, "बीरबल ने देखा, मुल्ला कलश को ऐसे पकड़े थे... जैसे उसमें जान हो।", [A("birbal", 0.15, "stroke_beard", "calm", "right"), A("mulla", 0.8, "stand", "anxious", "left", hold="kalash")], "medium", "push_in", props=[{"id": "hawan", "x": 0.48}], fx=["thought_cloud"]),
        # he bends down... clink!
        L(N, "और जब मुल्ला जी झुके... कलश से आई हल्की सी आवाज़... खन!", [A("mulla", 0.6, "crouch", "anxious", "left", hold="kalash")], "close", "push_in", fx=["sparkles"], sfx=[X("clink", 0.78)]),
        L("akbar", "बीरबल, तीन दिन पूरे। भूत नहीं पकड़ा गया। कल से तुम महल नहीं आओगे।", [A("akbar", 0.5, "sit", "sad", "left")], "close", "push_in", mood="sad", bubble="कल से महल मत आना"),
        L(N, "बीरबल... महल से बाहर? और मुल्ला दो प्याज़ा, मूँछों में मुस्कुराए।", [A("birbal", 0.18, "stand", "sad", "right"), A("mulla", 0.82, "stroke_beard", "happy", "left")], "medium", "drift", props=[{"id": "hawan", "x": 0.5}], mood="sad"),
        L("birbal", "बस एक आख़िरी रात दीजिए। कल सुबह, पूरे दरबार के सामने... भूत ख़ुद पकड़ा जाएगा!", [A("birbal", 0.35, "point", "hopeful", "right")], "close", "push_in", fx=["light_rays"], mood="hopeful", bubble="भूत ख़ुद पकड़ा जाएगा!"),
        L(N, "क्या बीरबल की नौकरी बचेगी? कमेंट में बताओ!", [A("birbal", 0.18, "stand", "hopeful", "right"), A("mulla", 0.82, "stroke_beard", "happy", "left")], "wide", "drift", o=ov("list", None, ["बीरबल जीतेंगे?", "या महल छोड़ेंगे?"]), props=[{"id": "hawan", "x": 0.5}]),
    ]))

# ---------------------------------------------------------------- Part 5: the "magic flour in the beard" trap; Mulla touches his beard; coins not at his house
PARTS.append(part(
    5, "daadhi-mein-aata", "चोर की दाढ़ी में आटा! 🧔 भाग 5/6",
    "Birbal Files S1 part 5/6: in full court Birbal says he threw magic flour on the ghost last night and it is now in the ghost's beard. Mulla Do Pyaza instantly brushes his beard: caught (the classic 'thief's beard' trick). Mulla demands proof: his house is searched and no coins are found. Where are the 100 coins?",
    "सौ मोहरें कहाँ छुपी हैं? याद करो भाग 4... और कमेंट करो!",
    "बीरबल फ़ाइल्स, भाग 5/6 🧔 बीरबल की सबसे पुरानी चाल... और भूत ख़ुद पकड़ा गया! पर मोहरें अब भी गायब। भाग 4 में एक सुराग़ छुपा था। पकड़ा आपने?",
    ["akbar", "birbal", "mulla"], [
        L(N, "आख़िरी सुबह। पूरा दरबार भरा था।", [A("birbal", 0.15, "stand", "calm", "right"), A("akbar", 0.5, "sit", "neutral", "front"), A("mulla", 0.85, "stand", "neutral", "left")], "wide", "push_in", "palace", "day", ov("title", "बीरबल फ़ाइल्स • भाग 5"), props=[CROWD]),
        # Birbal holds up a pinch of "magic flour"
        L("birbal", "कल रात भूत फिर आया, और मैंने उस पर जादुई आटा फेंका।", [A("birbal", 0.22, "talk", "calm", "right", hold="pinch"), A("akbar", 0.55, "sit", "neutral", "left")], "medium", "push_in", fx=["sparkles"], bubble="जादुई आटा!"),
        L("akbar", "जादुई आटा? वो क्या होता है?", [A("akbar", 0.5, "sit", "surprised", "left")], "close", "static", bubble="जादुई आटा?"),
        L("birbal", "ये आटा धूप में चमकता है। और वो गिरा था... भूत की दाढ़ी में!", [A("birbal", 0.3, "point", "happy", "right", hold="pinch")], "close", "push_in", o=ov("keypoint", "भूत की दाढ़ी में आटा!"), fx=["light_rays"], mood="tense"),
        L(N, "दरबार में सन्नाटा। और तभी...", [A("birbal", 0.15, "stand", "calm", "right"), A("akbar", 0.5, "sit", "neutral", "front"), A("mulla", 0.85, "stand", "anxious", "left")], "wide", "pull_out", props=[CROWD], mood="tense"),
        # Mulla brushes his beard in a panic; the court gasps
        L(N, "मुल्ला दो प्याज़ा ने झट से अपनी दाढ़ी झाड़ी! और किसी ने नहीं।", [A("mulla", 0.7, "stroke_beard", "anxious", "left")], "close", "push_in", fx=["speed_lines"], mood="tense", sfx=[X("gasp", 0.55)]),
        L("birbal", "मुल्ला जी, दाढ़ी में कुछ अटका है क्या?", [A("birbal", 0.2, "point", "happy", "right"), A("mulla", 0.8, "stroke_beard", "anxious", "left")], "medium", "drift", mood="upbeat", bubble="दाढ़ी में कुछ है?"),
        L("mulla", "म... मैं तो... बस... खुजली हो रही थी!", [A("mulla", 0.7, "stroke_beard", "anxious", "left")], "close", "push_in", mood="upbeat", bubble="खुजली थी!"),
        L("birbal", "जादुई आटा कुछ नहीं होता, मुल्ला जी। पर चोर की दाढ़ी में तिनका... हमेशा होता है!", [A("birbal", 0.3, "point", "happy", "right")], "close", "push_in", o=ov("quote", "चोर की दाढ़ी में तिनका"), fx=["light_rays"], mood="upbeat"),
        # Akbar springs up from the throne
        L("akbar", "मुल्ला! तो वो सफ़ेद भूत... तुम थे?!", [A("akbar", 0.5, "point", "angry", "right")], "close", "push_in", fx=["storm_cloud"], mood="tense", bubble="भूत तुम थे?!"),
        L(N, "लंबा कद... आधा खाया प्याज़... हवन का लालच... सारे सुराग़ एक ही तरफ़!", [A("mulla", 0.6, "stand", "anxious", "left")], "medium", "push_in", o=ov("list", None, ["लंबा कद", "आधा प्याज़", "हवन का लालच"]), mood="tense"),
        L("mulla", "सबूत कहाँ है? मोहरें तो मेरे पास नहीं मिलेंगी!", [A("birbal", 0.18, "stand", "calm", "right"), A("mulla", 0.82, "point", "angry", "left")], "medium", "drift", mood="tense", bubble="सबूत कहाँ है?"),
        # the search: Mulla's storeroom, an empty chest
        L(N, "मुल्ला के घर की तलाशी हुई... और एक भी मोहर नहीं मिली!", [A("birbal", 0.3, "crouch", "surprised", "right"), A("mulla", 0.95, "stroke_beard", "happy", "left")], "wide", "push_in", "storeroom", "day", ov("keypoint", "एक भी मोहर नहीं!"), props=[{"id": "chest", "x": 0.55, "label": "empty"}], sfx=[X("creak", 0.05, x=0.55)]),
        # back in court, the hawan kalash still sits there...
        L(N, "तो सौ मोहरें गईं कहाँ? भाग 4 में सुराग़ था... कमेंट में बताओ!", [A("birbal", 0.18, "stroke_beard", "calm", "right"), A("mulla", 0.85, "stand", "happy", "left")], "wide", "drift", "palace", "day", ov("list", None, ["रसोई में?", "कलश में?", "कुएँ में?"]), props=[{"id": "hawan", "x": 0.5}]),
    ]))

# ---------------------------------------------------------------- Part 6: finale, coins + two onions in the hawan pot; Mulla peels onions for a month
PARTS.append(part(
    6, "kalash-ka-raaz", "कलश का राज़! केस बंद 🔍 भाग 6/6",
    "Birbal Files S1 part 6/6 (finale): Birbal says let's do the hawan now; Mulla panics about the pot. Birbal tips it over: 100 gold coins and two onions fall out. Mulla confesses he played ghost to shame Birbal and win the hawan reward. Akbar's sentence: a month peeling onions in Bhola's kitchen. Moral: whoever cheats by spreading fear gets caught.",
    "बीरबल फ़ाइल्स सीज़न 2 में कौन सा केस चाहिए? कमेंट करो!",
    "बीरबल फ़ाइल्स, भाग 6/6 🔍 केस बंद! सौ मोहरें मिलीं... और साथ में दो प्याज़ 😂 अगला केस आप चुनो: कमेंट में बताओ सीज़न 2 में क्या चाहिए!",
    ["akbar", "birbal", "mulla", "bhola"], [
        L(N, "आख़िरी भाग। सौ मोहरें... आख़िर कहाँ हैं?", [A("birbal", 0.15, "stroke_beard", "calm", "right"), A("mulla", 0.85, "stand", "anxious", "left", hold="kalash")], "wide", "push_in", "palace", "day", ov("title", "बीरबल फ़ाइल्स • भाग 6"), props=[{"id": "hawan", "x": 0.45}]),
        L("birbal", "जहाँपनाह, चलिए मुल्ला जी का हवन... अभी शुरू करते हैं!", [A("birbal", 0.15, "talk", "happy", "right"), A("akbar", 0.52, "sit", "neutral", "left")], "medium", "drift", mood="upbeat", bubble="हवन अभी!"),
        L(N, "मुल्ला का चेहरा सफ़ेद पड़ गया... बिना आटे के!", [A("mulla", 0.7, "stand", "surprised", "left", hold="kalash")], "close", "push_in", fx=["speed_lines"], mood="upbeat"),
        L("mulla", "न... नहीं! वो कलश मत छूना! भूत नाराज़ हो जाएगा!", [A("mulla", 0.7, "talk", "anxious", "left", hold="kalash")], "close", "push_in", mood="tense", bubble="कलश मत छूना!"),
        L("birbal", "भूत तो यहीं खड़ा है, मुल्ला जी!", [A("birbal", 0.18, "point", "happy", "right"), A("mulla", 0.82, "stand", "anxious", "left", hold="kalash")], "medium", "push_in", mood="upbeat", bubble="भूत यहीं खड़ा है!"),
        # Birbal turns the kalash upside down: coins pour out
        L(N, "बीरबल ने कलश उल्टा किया... और... खन! खन! खन!", [A("birbal", 0.3, "stand", "happy", "right", hold="kalash_tip"), A("mulla", 0.9, "stand", "surprised", "left")], "medium", "push_in", props=[{"id": "coins_spill", "x": 0.6}], fx=["sparkles"], mood="tense", sfx=[X("coins", 0.45)]),
        L(N, "निकलीं पूरी सौ सोने की मोहरें! और साथ में... दो प्याज़!", [A("akbar", 0.12, "stand", "surprised", "right"), A("mulla", 0.9, "head_in_hands", "anxious", "left")], "wide", "push_in", o=ov("stat", "मोहरें मिलीं + 2 प्याज़", ["100"]), props=[{"id": "coins_spill", "x": 0.5}], fx=["sparkles", "light_rays"], mood="upbeat"),
        L("akbar", "मुल्ला दो प्याज़ा... और कलश में भी दो प्याज़! हा हा हा!", [A("akbar", 0.35, "cheer", "happy", "right", hold="onion")], "close", "static", mood="upbeat", bubble="दो प्याज़! हा हा!"),
        L("mulla", "माफ़ कीजिए! बीरबल को नीचा दिखाने के लिए भूत बना। सोचा, हवन के बाद मोहरें 'मिल' जाएँगी... और इनाम मुझे!", [A("mulla", 0.65, "head_in_hands", "sad", "left")], "close", "push_in", mood="sad", bubble="माफ़ कीजिए..."),
        L("akbar", "सज़ा सुनो: एक महीना, भोला की रसोई में... प्याज़ काटोगे!", [A("akbar", 0.2, "point", "angry", "right"), A("mulla", 0.8, "stand", "sad", "left")], "medium", "push_in", o=ov("keypoint", "सज़ा: एक महीना प्याज़ काटो!"), mood="upbeat"),
        # the royal kitchen: Mulla chopping onions in tears, Bhola watching
        L(N, "और मुल्ला दो प्याज़ा पूरे महीने रोते रहे... प्याज़ जो काट रहे थे!", [A("mulla", 0.3, "work", "sad", "right", hold="knife"), A("bhola", 0.85, "stand", "happy", "left")], "medium", "drift", "royal_kitchen", "day", props=[{"id": "board", "x": 0.52}], mood="upbeat", sfx=[X("chop", 0.15, x=0.4)]),
        L("akbar", "बीरबल, तुम महल कभी नहीं छोड़ोगे!", [A("birbal", 0.2, "stand", "happy", "right"), A("akbar", 0.78, "cheer", "happy", "left")], "medium", "push_in", "palace", "day", fx=["sparkles"], mood="upbeat", bubble="महल कभी मत छोड़ना!"),
        L("birbal", "डर दिखाकर ठगने वाला... आख़िर में ख़ुद पकड़ा जाता है।", [A("birbal", 0.4, "stand", "calm", "right")], "close", "push_in", o=ov("quote", "डर दिखाकर ठगने वाला, ख़ुद पकड़ा जाता है"), fx=["light_rays"], mood="hopeful"),
        L(N, "केस बंद! अगला केस आप चुनोगे... कमेंट में बताओ!", [A("akbar", 0.2, "cheer", "happy", "right"), A("birbal", 0.8, "wave", "happy", "left")], "wide", "drift", o=ov("list", None, ["जादुई आईना?", "गायब तोता?", "नक़ली राजा?"]), mood="upbeat"),
    ], max_cast=4))

if __name__ == "__main__":
    for p in PARTS:
        n = p["slug"].split("-")[3]
        out = HERE / f"{n}-{p['slug'].split('-', 4)[4]}.json"
        out.write_text(json.dumps(p, ensure_ascii=False, indent=1) + "\n")
        words = sum(len(ln["text"].split()) for ln in p["lines"])
        print(f"{out.name}: {len(p['lines'])} lines, {words} words")
