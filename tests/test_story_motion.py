"""walks across the set, story sound effects, and re-using a paid voice for a visual-only re-render"""
import json
import random

import numpy as np
import pytest

from studio import compiler, sound
from studio.produce import reuse_voice


def test_walk_to_kept_and_offscreen_start():
    acts = compiler._actors([{"id": "a", "x": 1.3, "pose": "walk", "facing": "left", "to": 0.8}], ["a"], "narrator", "palace", random.Random(1))
    assert acts[0]["x"] == 1.3 and acts[0]["to"] == 0.8


def test_walk_in_place_becomes_a_walk_across():
    acts = compiler._actors([{"id": "a", "x": 0.3, "pose": "walk", "facing": "right"}], ["a"], "narrator", "palace", random.Random(1))
    assert acts[0]["to"] == pytest.approx(0.6)
    still = compiler._actors([{"id": "a", "x": 0.3, "pose": "walk", "facing": "front"}], ["a"], "narrator", "palace", random.Random(1))
    assert "to" not in still[0]


def test_walkers_keep_their_path_when_others_are_respaced():
    acts = compiler._actors([{"id": "a", "x": 0.5}, {"id": "b", "x": 0.55}, {"id": "c", "x": 1.2, "to": 0.5, "pose": "walk"}], ["a", "b", "c"], "narrator", "palace", random.Random(1))
    c = next(a for a in acts if a["id"] == "c")
    assert (c["x"], c["to"]) == (1.2, 0.5)


def test_sfx_times_and_unknown_ids():
    out = compiler._sfx([{"id": "anklet", "at": 0.5}, {"id": "nope"}, {"id": "thud", "word": "धड़ाम!"}], 10.0, 14.0, [])
    assert out == [{"id": "anklet", "t": 12.0}, {"id": "thud", "t": 10.8, "word": "धड़ाम!"}]


def test_lie_allowed_in_palace_rooms():
    acts = compiler._actors([{"id": "a", "pose": "lie"}], ["a"], "narrator", "royal_kitchen", random.Random(1))
    assert acts[0]["pose"] == "lie"


@pytest.mark.parametrize("sid", list(sound.SFX_GAIN))
def test_every_sfx_has_a_stand_in(sid):
    w = sound.synth_sfx(sid, np.random.default_rng(1))
    assert w.dtype == np.float32 and len(w) > 0 and np.isfinite(w).all()


def test_reuse_voice_only_for_identical_lines(tmp_path):
    src, work = tmp_path / "old", tmp_path / "new"
    src.mkdir()
    work.mkdir()
    script = {"lines": [{"speaker": "narrator", "text": "आधी रात।"}]}
    (src / "script.json").write_text(json.dumps(script))
    (src / "voice.wav").write_bytes(b"RIFF")
    (src / "words.json").write_text(json.dumps({"duration": 1.0, "lines": [], "words": []}))
    assert reuse_voice(src, script, work)["duration"] == 1.0
    assert (work / "voice.wav").exists()
    with pytest.raises(SystemExit):
        reuse_voice(src, {"lines": [{"speaker": "narrator", "text": "सुबह।"}]}, work)


# ---- motion pass (studio/motion.py): the shot shows what the line says
def _ln(i, text, speaker="narrator"):
    return {"i": i, "speaker": speaker, "text": text, "start": i * 4.0, "end": i * 4.0 + 3.5,
            "words": [{"w": w, "s": i * 4.0 + 0.3 * k, "e": i * 4.0 + 0.3 * k + 0.25} for k, w in enumerate(text.split())]}


def _one(text, cast=None, place="palace", i=1):
    from studio import motion
    shot = {"place": place, "cast": cast or [{"id": "tenali", "x": 0.3, "pose": "stand", "facing": "right"}]}
    return motion.apply([shot] * (i + 1), [_ln(k, "एक दिन की बात है।") for k in range(i)] + [_ln(i, text)])[i]


def test_motion_walks_on_movement_verbs_only():
    a = _one("तेनाली दरबार पहुँचे।")["cast"][0]
    assert a["pose"] == "walk" and a["to"] > a["x"]
    assert _one("तेनाली दौड़ते हुए आए।")["cast"][0]["pose"] == "run"
    for still in ("तेनाली को पता चला।", "बाधा दौड़ में उषा थीं।", "उसने मटका लौटा दिया।", "उनका भाग्य अच्छा था।"):
        assert "to" not in _one(still)["cast"][0], still


def test_motion_walker_from_shot_actually_moves():
    s = _one("सब देखते रहे।", cast=[{"id": "golu", "x": 0.2, "pose": "walk", "facing": "front"}])
    assert s["cast"][0]["to"] > 0.2


def test_motion_sfx_on_its_word_and_not_false_friends():
    s = _one("और धड़ाम! वो गिरा।")
    assert s["sfx"][0]["id"] == "thud" and 0 <= s["sfx"][0]["at"] < 0.2
    assert _one("गुलदान टूट गया, छन्न!")["sfx"][0]["id"] == "smash"
    for quiet in ("राकेश शर्मा पायलट थे।", "दरवाज़े के पास खूँटी थी।", "ना घड़ा टूटे।", "उसका दिल टूटा।"):
        assert not _one(quiet).get("sfx"), quiet


def test_motion_caps_repeats_and_keeps_own_sfx():
    from studio import motion
    lines = [_ln(k, "सिक्के मिले।") for k in range(8)]
    got = [[q["id"] for q in s.get("sfx", [])] for s in motion.apply([{"place": "village", "cast": []}] * 8, lines)]
    assert sum(g == ["coins"] for g in got) == 2
    own = motion.apply([{"place": "village", "sfx": [{"id": "knock", "at": 0.5}]}], [_ln(0, "सिक्के मिले।")])[0]
    assert own["sfx"] == [{"id": "knock", "at": 0.5}]


def test_motion_hold_and_palace_room_carry():
    assert _one("बीरबल दीया लेकर आए।")["cast"][0]["hold"] == "lamp"
    from studio import motion
    lines = [_ln(0, "महल में सुबह हुई।"), _ln(1, "तेनाली रसोई में गए।"), _ln(2, "वहाँ खाना बन रहा था।"), _ln(3, "फिर दरबार लगा।")]
    places = [s["place"] for s in motion.apply([{"place": "palace", "cast": []}] * 4, lines)]
    assert places == ["palace", "royal_kitchen", "royal_kitchen", "palace"]


def test_motion_pass_only_where_turned_on():
    from studio import common, compiler
    cfg = common.load_config()
    s = {"cast": [{"id": "golu", "name": "Golu", "gender": "male"}], "lines": [{"speaker": "narrator", "text": "और धड़ाम! गोलू गिरा।"}]}
    words = {"duration": 3.5, "words": [], "lines": [_ln(0, "और धड़ाम! गोलू गिरा।")]}
    shots = [{"place": "park", "cast": [{"id": "golu", "x": 0.5, "pose": "stand"}]}]
    assert "sfx" not in compiler.compile_plan(dict(cfg, motion_pass=False), s, words, shots, "kahani", "m0")["beats"][0]
    assert compiler.compile_plan(dict(cfg, motion_pass=True), s, words, shots, "kahani", "m1")["beats"][0]["sfx"][0]["id"] == "thud"


def test_motion_shows_what_a_speaker_names():
    # owner 2026-12-13: "when Birbal says the flower, show him holding the flower"
    b = [{"id": "birbal", "x": 0.4, "pose": "stand", "facing": "right"}]
    assert _one("हुज़ूर, सबसे अच्छा फूल है... कपास का फूल!", cast=b, place="park")["cast"][0].get("hold") is None  # narrator line
    from studio import motion
    lines = [_ln(0, "हुज़ूर, सबसे अच्छा फूल है... कपास का फूल!", "birbal"), _ln(1, "कपास? ना ख़ुशबू, ना रंग!"), _ln(2, "फिर सब चुप।")]
    got = [[a.get("hold") for a in s["cast"]] for s in motion.apply([{"place": "park", "cast": b}] * 3, lines)]
    assert got == [["cotton"], ["cotton"], [None]]  # named -> held; still named -> still held; not named -> put away
    assert motion.apply([{"place": "park", "cast": b}], [_ln(0, "गुलाब, जहाँपनाह!", "birbal")])[0]["cast"][0]["hold"] == "rose"
    assert motion.apply([{"place": "park", "cast": b}], [_ln(0, "सबसे अच्छा फूल कौन सा है?", "birbal")])[0]["cast"][0].get("hold") is None
    assert _one("तेनाली ने पोटली खोली।")["cast"][0]["hold"] == "potli"


def test_no_two_people_look_alike():
    from studio import compiler
    fixed = {"birbal": {"look": {"hat": "turban", "mustache": True, "beard": False, "body": "slim", "plume": True}}}
    script = {"cast": [{"id": "birbal", "name": "Birbal", "gender": "male"},
                       {"id": "ginti_mantri", "name": "Mantri", "gender": "male", "look": {"hat": "turban", "mustache": True, "body": "slim", "plume": True}},
                       {"id": "sipahi", "name": "Sipahi", "gender": "male", "look": {"hat": "turban", "mustache": True, "body": "slim"}}]}
    cast = compiler.looks(script, 1, fixed)
    sigs = [compiler._sig(c["look"]) for c in cast]
    assert len(set(sigs)) == 3, sigs
    assert cast[0]["look"]["hat"] == "turban" and cast[0]["look"]["plume"]  # Birbal keeps his look
    assert not any(c["look"].get("plume") for c in cast[1:])  # the kalgi is Birbal's alone
    assert all(c["look"]["hat"] != "turban" for c in cast[1:])
