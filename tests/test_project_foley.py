import hashlib
import json

import pytest

from core.projects import temporary_video


def test_foley_only_applies_to_matching_project(tmp_path):
    (tmp_path / "video.py").write_text("AM_THANH = dict(phien_ban=2, nhac='default')", "utf8")
    (tmp_path / "script.txt").write_bytes(b"bell")
    with temporary_video(tmp_path) as video:
        assert video.AM_THANH["nhac"] == "default"
    (tmp_path / "assets").mkdir()
    sheet = tmp_path / "assets/foley.json"
    cue = dict(khung=1, t=0.25, am="mau:gong.wav", muc=-25, ly_do="strike")
    table = dict(script=hashlib.sha256(b"bell").hexdigest(), cue=[cue])
    sheet.write_text(json.dumps(table), "utf8")
    with temporary_video(tmp_path) as video:
        assert video.AM_THANH["nhac"] is None
        assert video.AM_THANH["sfx"]["cue"] == [cue]
    (tmp_path / "script.txt").write_bytes(b"different text")
    with pytest.raises(ValueError, match="V2"), temporary_video(tmp_path):
        pass
    (tmp_path / "script.txt").write_bytes(b"bell")
    cue["am"] = "lib:example"
    sheet.write_text(json.dumps(table), "utf8")
    with pytest.raises(ValueError, match="foley.json"), temporary_video(tmp_path):
        pass
