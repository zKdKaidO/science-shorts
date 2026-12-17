"""Tích hợp khuôn, chính sách phát âm và preflight. Không cần dữ liệu giọng."""
from pathlib import Path
import shutil
import pytest
from types import SimpleNamespace


import create_project
from tools import loi_doc as ld
from validation import preflight as pf

ROOT = Path(__file__).resolve().parents[1]
MAU = ROOT / "projects/template"


def test_english_policy(tmp_path):
    chung = tmp_path / "chung.txt"
    chung.write_text("Kepler = Kép lơ\nNASA = Na-sa\nλ = lam-đa", encoding="utf8")
    assert ld.tach("Kepler", ld.tu_dien(chung))["tts"] == "Kép lơ"
    bang = ld.tu_dien(chung, MAU / "pronunciation.txt")
    t = "Kepler, NASA, Black Hole và Solar System."
    assert ld.tach(t, bang)["tts"] == t
    assert "λ" in bang
    r = ld.tach("{Kepler|Kép lơ|toc=1.06} và {Solar System|Solar System|ngon_ngu=en}", bang)
    assert r["hien_thi"] == "Kepler và Solar System"
    assert r["tts"] == "Kép lơ và Solar System"
    assert [c["toc"] for c in r["cum"]] == [1.06, 1.0]


def test_template_excludes_media(tmp_path, monkeypatch):
    root = tmp_path / "projects/template"
    shutil.copytree(MAU, root, ignore=shutil.ignore_patterns("voice", "build"))
    (root/"voice").mkdir()
    (root/"voice/khung_01.wav").write_bytes(b"test")
    (root/"clip.mp4").write_bytes(b"test")
    monkeypatch.setattr(create_project, "ROOT", tmp_path)
    project = create_project.create("audit")
    assert not list((project/"voice").iterdir()) and not (project/"clip.mp4").exists()
    assert len(ld.doc_kich_ban(project/"script.txt")) == 2
    assert not (project/"am_thanh_v2.py").exists()


def test_template_runtime():
    import render
    m, d = render.load_project("template")
    assert m.AM_THANH["phien_ban"] == 2 and m.AM_THANH["giong"] == "ban_B"
    assert not m.AM_THANH["nhac"] and not m.AM_THANH["sfx"]["cue"]
    assert set(m.CUM) == {r[0] for r in m.KHUNG}
    for k, _, _, duration, *_ in m.KHUNG:
        assert m.CUM[k][-1][-1] == duration
    legacy, _ = render.load_project("demo")
    assert not hasattr(legacy, "AM_THANH")


def test_v2_preflight(tmp_path):
    q = pf.KetQua("test","production")
    module = SimpleNamespace(AM_THANH=dict(phien_ban=2, ambience="lib:none/missing"))
    pf.kiem_sfx_nhac(q,module,[dict(k=1, reference=3)],{},tmp_path)
    assert q.status == pf.ERROR and q.muc[-1]["code"] == "AUDIO_V2_INVALID"


def test_low_is_visible(tmp_path):
    vd = tmp_path/"voice"
    vd.mkdir()
    (tmp_path/"video.py").write_text("cues_tu_moc", encoding="utf8")
    ld.ghi(vd/"loi_doc.json",dict(phien_ban=2, bat_moc=True, khung={}))
    ld.ghi(vd/"moc_chu.json",{"01":[["ok",0,.5]]})
    ld.ghi(vd/"moc_loi.json",dict(phien_ban=2, khung={}))
    q = pf.KetQua("test","production")
    pf.kiem_moc(q,tmp_path,[dict(k=1)],{1:1},"production")
    assert [x["code"] for x in q.muc] == ["CUES_V2_LOW"]


def test_verified_onset():
    from tools.moc_phu_de import sua_dau_cum
    ws = [["Sóng", .4, .9, .98]]
    sua = dict(wav="a", dau=[dict(i=0, tu="sóng", t=.6)])
    assert sua_dau_cum(ws, sua, "a")[0] == ["Sóng", .6, .9, .98]
    assert ws[0][1] == .4
    with pytest.raises(ValueError):
        sua_dau_cum(ws, sua, "b")
    for change in [dict(i=-1),dict(t=.9),dict(t=.3),dict(tu="khác")]:
        with pytest.raises(ValueError):
            sua_dau_cum(ws, dict(wav="a",dau=[dict(sua["dau"][0],**change)]), "a")


def test_workflow_skills():
    rules = (ROOT/"CLAUDE.md").read_text(encoding="utf8")
    for name in ("visual-planning","visual-illustration","visual-animation","visual-composition",
                 "visual-review","sound-design","audio-review"):
        content = (ROOT/".claude/skills"/name/"SKILL.md").read_text(encoding="utf8")
        assert f"name: {name}\n" in content and name in rules

