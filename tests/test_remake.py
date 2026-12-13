"""studio/remake.py: new shots on an old voice (no TTS)"""

import numpy as np
import pytest
import soundfile as sf

from studio import common, remake


def test_merge_keeps_old_fields_and_expands_compact_ones():
    old = [{"line": 0, "place": "palace", "overlay": {"kind": "title", "text": "x"}, "mood": "upbeat",
            "cast": [{"id": "raja", "x": 0.5, "pose": "stand"}]}]
    new = remake.merge(old, [{"place": "treasury", "cast": [["raja", 0.1, "walk", "happy", "r", {"to": 0.6}]],
                              "props": [["kite", 0.3, "cut"]], "sfx": [["coins", "सिक्के"]], "mood": None}])
    s = new[0]
    assert s["place"] == "treasury" and s["overlay"]["kind"] == "title" and "mood" not in s
    assert s["cast"] == [{"id": "raja", "x": 0.1, "pose": "walk", "expression": "happy", "facing": "right", "to": 0.6}]
    assert s["props"] == [{"id": "kite", "x": 0.3, "label": "cut"}]
    assert s["sfx"] == [{"id": "coins", "word": "सिक्के"}]


def test_time_sfx_plays_on_its_word_and_refuses_a_missing_word():
    words = {"lines": [{"start": 1.0, "end": 3.0, "text": "उसने सिक्के गिने।",
                        "words": [{"w": "उसने", "s": 1.0, "e": 1.4}, {"w": "सिक्के", "s": 2.0, "e": 2.4}, {"w": "गिने।", "s": 2.5, "e": 3.0}]}]}
    shots = remake.time_sfx([{"line": 0, "sfx": [{"id": "coins", "word": "सिक्के"}]}], words)
    assert shots[0]["sfx"][0]["at"] == 0.5
    with pytest.raises(SystemExit):
        remake.time_sfx([{"line": 0, "sfx": [{"id": "thud", "word": "धड़ाम"}]}], words)


def test_overlay_adds_only_the_new_sounds(tmp_path):
    cfg = common.load_config("kids_stories")
    sr = 44100
    x = np.zeros((sr * 3, 2), np.float32)
    x[:, :] = 0.3 * np.sin(np.linspace(0, 600, sr * 3))[:, None]
    sf.write(tmp_path / "old.wav", x, sr)
    old_plan = {"beats": [{"sfx": [{"id": "coins", "t": 0.5}]}]}
    plan = {"duration": 3.0, "beats": [{"sfx": [{"id": "coins", "t": 0.5}, {"id": "thud", "t": 2.0}]}]}
    remake.overlay_sfx(cfg, tmp_path / "old.wav", old_plan, plan, tmp_path / "new.wav")
    y, _ = sf.read(tmp_path / "new.wav")
    assert len(y) == len(x)
    assert np.allclose(y[: int(1.9 * sr)], x[: int(1.9 * sr)], atol=1e-3)  # the old coins are not doubled
    assert np.abs(y[int(2.0 * sr): int(2.3 * sr)] - x[int(2.0 * sr): int(2.3 * sr)]).max() > 0.01  # the thud is in


def test_replace_refuses_another_storys_release(tmp_path, monkeypatch):
    # 2026-12-13: a work folder that belonged to the J. C. Bose video was remade into Birbal's flower-story release
    import json, types
    from studio import remake
    flower = {"title": "सबसे अच्छा फूल कौन सा?", "topic": "Birbal: best flower", "lines": [{"text": "गुलाब, कमल..."}] * 11}
    plants = {"title": "पौधे भी जवाब देते हैं!", "topic": "J. C. Bose", "lines": [{"text": "क्या पौधे..."}] * 10}
    (tmp_path / "script.json").write_text(json.dumps(plants, ensure_ascii=False))
    calls = []
    def fake_run(cmd, **kw):
        calls.append(cmd)
        return types.SimpleNamespace(stdout=json.dumps(flower, ensure_ascii=False), returncode=0)
    monkeypatch.setattr(remake, "run", fake_run)
    import pytest
    with pytest.raises(SystemExit, match="wrong source folder"):
        remake.replace(tmp_path, "video-20261210-1302-kahani")
    assert not any("upload" in c for c in calls)
    (tmp_path / "script.json").write_text(json.dumps(flower, ensure_ascii=False))
    remake.replace(tmp_path, "video-20261210-1302-kahani")
    assert any("upload" in c for c in calls)
