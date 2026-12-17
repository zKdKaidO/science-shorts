"""Không cần GPU, file giọng, thư viện cá nhân hay kết nối mạng."""
import hashlib
import numpy as np
import pytest
from scipy.io import wavfile
from audio.design import dsp, giong, nhac, sfx, tron, nen_khong_gian, tai_nguyen
from audio.design.moc import BoMoc
from tools import loi_doc as ld, moc_phu_de as mp, nhip_doc as pace

SR = 48000
rows = [dict(k=1, frames=120, D=2, reference=2)]


def test_opt_in():
    for cfg in (None, {}, False, {"phien_ban": 1}):
        assert not tron.bat(cfg)
    assert tron.bat(dict(phien_ban=2))
    with pytest.raises(ValueError):
        tron.kiem_cau_hinh(dict(phien_ban=2, x=0))


def test_dsp():
    x = np.zeros((SR, 2), np.float32)
    x[9000:32000] = .25
    x[15000] = 2
    y, reduction = dsp.limiter(x, -2.)
    assert reduction < -3 and dsp.true_peak_db(y) < -1.95
    gain = dsp.duck_gain(x, -12)
    assert gain[20000] < .4 and gain[0] > .95 and gain[-1] > gain[20000]
    assert dsp.duck_gain(x[:800], -3).shape == (800, 1)
    for cfg in (dict(eq=[("peak", 400, 1, 7)]), dict(nen=dict(ti_le=5))):
        with pytest.raises(ValueError):
            giong.xu_ly(x, cfg)


def test_bus(tmp_path):
    cfg = dict(phien_ban=2, ambience="gio", nhac="lich_su",
               sfx=dict(cue=[dict(t=.98, am="ding", ly_do="điểm nhấn")]))
    two = [dict(k=k, frames=60, D=1) for k in (1, 2)]
    z, layers, bc = tron.dung_timeline(two, tmp_path, cfg, "unit")
    assert np.isfinite(z).all() and z.shape == (96000, 2)
    assert np.any(layers["sfx"][48000:]) and bc["ranh_gioi_mau"] == [0, 48000, 96000]
    assert bc["true_peak_dbtp"] <= -2 and bc["cue"][0]["bat_dau_mau"] == 47040
    assert np.any(layers["amb"]) and np.any(layers["music"])
    assert (nen_khong_gian.tu_sinh("gio", SR) == nen_khong_gian.tu_sinh("gio", SR)).all()
    z, layers, _ = tron.dung_timeline(two, tmp_path, cfg, "unit", dung_sfx=False)
    assert not z.any() and list(layers) == ["voice"]


def test_sfx_levels():
    x = np.full((SR, 2), .05)
    for db, state in [(-90, "lặng"), (-51, "lời nhỏ/nhiễu"), (-26, "lời rõ mức")]:
        c = dict(bat_dau=.2, ket_thuc=.5, t=.3, am="test")
        notes = sfx.kiem_lan_loi([c], x, np.full_like(x, 10**(db/20)))
        assert c["phan_loai"] == state and notes
        assert ("nguy cơ" in notes[0]) == (db == -26)


def test_dict(tmp_path):
    a, b = tmp_path/"a", tmp_path/"b"
    a.write_text("James = Giêm\nJames Webb = Giêm Uép | toc=1.06 | loai=ten_rieng | ngon_ngu=en", encoding="utf8")
    b.write_text("James Webb = James Webb", encoding="utf8")
    from tools.chuan_hoa_vb import doc_phien_am
    assert doc_phien_am(a)["James Webb"] == "Giêm Uép"
    assert ld.tach("James Webb", ld.tu_dien(a))["cum"][0]["ngon_ngu"] == "en"
    r = ld.tach("James Webb, {James Webb|Giêm Uép|toc=1.1} và 2 kg.", ld.tu_dien(a,b))
    assert r["tts"].startswith("James Webb, Giêm Uép và hai") and r["cum"][1]["toc"] == 1.1
    assert r["hien_thi"] == "James Webb, James Webb và 2 kg."
    with pytest.raises(ValueError):
        ld.kiem_chu("Giêm Uép", r)


@pytest.mark.parametrize("s", ["{Tên|A", "Tên|A", "{Tên}", "{Tên|A|toc=nan}", "{Tên|A|sai=1}", "{Tên||toc=1}"])
def test_malformed(s):
    with pytest.raises(ValueError):
        ld.tach(s)


@pytest.fixture
def voice(tmp_path):
    w = tmp_path/"khung_01.wav"
    x = np.zeros(2*SR, np.int16)
    x[30000:51000] = np.sin(np.arange(21000)*2*np.pi*150/SR)*8400
    wavfile.write(w, SR, x)
    l = ld.tach("Kính {James Webb|Giêm U ét|toc=1.06} mới")
    key = hashlib.sha256(l["tts"].encode()).hexdigest()
    l.update(wav=ld.bam(w), nguon="ai", key=key)
    words = [["Kính", .1, .3, 1], ["Giêm", .62, .8, .98], ["U", .8, .9, .95],
             ["ét", .9, 1.08, 1], ["mới", 1.4, 1.6, 1]]
    r = ld.can(l, words, w)
    for name, obj in [("loi_doc", l), ("moc_loi", r)]:
        ld.ghi(tmp_path/(name+".json"), dict(phien_ban=2, khung={"01": obj}))
    ld.ghi(tmp_path/"moc_chu.json", {"01": [q[:3] for q in words]})
    ld.ghi(tmp_path/".cache_voice.json", {"1": dict(wav=l["wav"], key=key)})
    return tmp_path, w, dict(wav=l["wav"], bien={"0": [24000, 57600]})


def test_cues(voice):
    d, w, cfg = voice
    assert BoMoc(rows, d).tim_tu(1, "James Webb", cuoi=True) == 1.08
    assert mp.cues_tu_moc(d, {1: [("Kính", 0, .6), ("James Webb", .6, 1.2)]})[1] == [(.57,.6)]
    w.write_bytes(b"bad")
    with pytest.raises(ValueError):
        BoMoc(rows, d)
    with pytest.raises(ValueError):
        mp.cues_tu_moc(d, {})
    with pytest.raises(ValueError):
        pace.xu_ly(d, 1, cfg)


def test_low(voice):
    d, w, cfg = voice
    l = ld.doc(d/"loi_doc.json")["khung"]["01"]
    r = ld.can(l, [["Kính", .1, .3, .8], ["Web", .5, .8, .2]], w)
    assert r["tin_cay"] == "thap" and len(r["hien_thi"]) == 1
    ld.ghi(d/"moc_loi.json", dict(phien_ban=2, khung={"01": r}))
    with pytest.warns(UserWarning):
        assert not ld.moc(d)
    with pytest.raises(ValueError):
        pace.xu_ly(d, 1, cfg)


def test_stretch(voice):
    d, w, cfg = voice
    original = w.read_bytes()
    x = wavfile.read(w)[1]
    assert pace.xu_ly(d, 1, cfg)
    y = wavfile.read(w)[1]
    assert abs(len(x)-len(y)-1902) < 240
    assert np.array_equal(x[:24000],y[:24000]) and np.array_equal(x[57600:],y[-38400:])
    ts = ld.moc(d)["01"]
    assert ts[0][1] == .1 and .60 < ts[1][1] < .62
    assert ts[2][1] == pytest.approx(1.4-(len(x)-len(y))/SR)
    assert ld.doc(d/"moc_chu.json")["01"][-1][1] == ts[-1][1]
    assert ld.doc(d/".cache_voice.json")["1"]["wav"] == ld.bam(w)
    assert next((d/"goc_truoc_nhip").glob("*/khung_01.wav")).read_bytes() == original
    h = ld.bam(w)
    assert not pace.xu_ly(d, 1, cfg) and ld.bam(w) == h
    with pytest.raises(ValueError):
        pace.xu_ly(d, 1, dict(cfg, bien={"0": [24500,57600]}))
    assert ld.bam(w) == h


def test_reject(voice):
    d, w, cfg = voice
    with pytest.raises(ValueError):
        pace.keo(wavfile.read(w)[1], 31000, 57600, 1.06)
    ld.ghi(d/".cache_voice.json", {"1": {"key":"other","wav":cfg["wav"]}})
    with pytest.raises(ValueError):
        pace.xu_ly(d, 1, cfg)
    assert ld.bam(w) == cfg["wav"]


def test_legacy(tmp_path):
    ld.ghi(tmp_path/"moc_chu.json", {"01":[["nhìn",0,.3], ["sao",.6,.8]]})
    assert BoMoc(rows, tmp_path).tim_tu(1,"sao") == .6
    assert mp.cues_tu_moc(tmp_path, {1:[("nhìn",0,.5),("sao",.5,1)]}) == {1:[(.55,.5)]}


@pytest.mark.parametrize("cfg", [dict(sfx={"cue":[{"am":"lib:none/no","t":.2}]}),
                                 dict(ambience="lib:none/no"), dict(nhac=dict(nguon="thu_vien",file="absent"))])
def test_assets(tmp_path,cfg):
    with pytest.raises(ValueError):
        tai_nguyen.kiem(dict(cfg, phien_ban=2), rows, {}, tmp_path)


def test_fallback(tmp_path):
    c = dict(nguon="thu_vien",file="absent",neu_thieu="tat")
    assert tai_nguyen.kiem(dict(nhac=c,phien_ban=2), rows, {}, tmp_path)
    assert nhac.lam_nhac(c,BoMoc(rows),96000,"demo")[0] is None
    with pytest.raises(ValueError):
        nhac.cau_hinh(dict(bpm=-1))



def test_library(tmp_path, monkeypatch):
    from audio import thu_vien_am as tv
    m = dict(id="x", file="tone.wav", nhom="lofi_chill", ten="tone", do_dai=2, lufs=-23)
    wavfile.write(tmp_path/m["file"], SR, np.full((SR*2,2), 2000, np.int16))
    monkeypatch.setattr(tv, "GOC", tmp_path)
    monkeypatch.setattr(tv, "DA_DUNG", {})
    monkeypatch.setattr(tv, "muc_luc", lambda: {"nhac": {"x":m}})
    monkeypatch.setattr(tv, "giay_phep", lambda: {})
    cfg = dict(nguon="thu_vien", file="tone")
    with pytest.raises(ValueError):
        nhac.lam_nhac(cfg, BoMoc(rows), SR, "demo")
    monkeypatch.setattr(tv, "giay_phep", lambda: {"x":dict(ten_file="tone.wav",giay_phep="test")})
    y, info = nhac.lam_nhac(cfg, BoMoc(rows), SR, "demo")
    assert np.any(y) and info["id"] == "x" and tv.DA_DUNG["x"] == m
    tv._doc_muc.cache_clear()


def test_multi():
    spans = [(48000,96000,45000),(144000,192000,44000)]
    assert pace.doi_giay(2.5, spans) == pytest.approx(2.5-3000/SR)
    assert pace.doi_giay(3.5, spans) == pytest.approx(3.5-5000/SR)
    assert pace.doi_giay(5., spans) == pytest.approx(5-7000/SR)


def test_pending(voice):
    d, w, cfg = voice
    (d/"moc_loi.json").unlink()
    meta = ld.doc(d/"loi_doc.json")
    ld.ghi(d/"loi_doc.json",dict(meta,bat_moc=True))
    with pytest.warns(UserWarning):
        assert not mp.cues_tu_moc(d,{1:[("Kính",0,.5),("James Webb",.5,1)]})


