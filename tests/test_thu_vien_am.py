"""Thư viện âm thanh: lọc giấy phép, chuẩn hoá độ to, BPM, gọi lib:, nhạc nền, ghi nguồn (thư viện tạm)."""
import csv
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from audio import thu_vien_am as tv  # noqa: E402

SR = tv.SR


def _nap_nhap():
    spec = importlib.util.spec_from_file_location("am_thanh_nhap", ROOT / "tools" / "am_thanh_nhap.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


@pytest.fixture()
def thu_vien(tmp_path, monkeypatch):
    goc = tmp_path / "thu_vien"
    monkeypatch.setattr(tv, "GOC", goc)
    monkeypatch.setattr(tv, "MUC_LUC", goc / "muc_luc.json")
    monkeypatch.setattr(tv, "GIAY_PHEP", goc / "giay_phep.csv")
    tv.muc_luc.cache_clear(); tv._doc_muc.cache_clear(); tv.DA_DUNG.clear()
    nhap = _nap_nhap()
    monkeypatch.setattr(nhap, "NHAP", goc / "_nhap")
    rng = np.random.default_rng(1)
    t = np.arange(int(0.8 * SR)) / SR
    nhieu = np.convolve(rng.standard_normal(len(t)), np.ones(12) / 12, 'same')       # nhiễu đã lọc thấp, không chói
    zap = (0.3 * np.sin(2 * np.pi * 900 * t) * np.exp(-t * 6) + 0.15 * nhieu)
    zap = np.concatenate([np.zeros(SR // 4), zap, np.zeros(SR // 3)])          # có khoảng lặng hai đầu

    def dat(rel, x, meta=None):
        p = goc / "_nhap" / rel
        tv.ghi_wav(p, np.column_stack([x, x]))
        if meta is not None:
            p.with_suffix(p.suffix + ".json").write_text(json.dumps(meta), encoding="utf-8")
        return p

    cc0 = "http://creativecommons.org/publicdomain/zero/1.0/"
    for i in range(3):
        dat("freesound/dien_tu_truong/10{}_electric_zap.wav".format(i), zap * (0.5 + i * 0.3),
            dict(url="https://freesound.org/s/10{}/".format(i), tac_gia="ai_do", giay_phep=cc0, ngay_tai="2026-12-15",
                 ten_goc="Electric zap {}".format(i), nhom="dien_tu_truong"))
    dat("freesound/y_te/200_heartbeat.wav", zap, dict(url="u", tac_gia="x", giay_phep="http://creativecommons.org/licenses/by-nc/4.0/", ngay_tai="2026-12-15"))
    dat("freesound/y_te/201_beep.wav", zap, dict(url="u", tac_gia="x", giay_phep="http://creativecommons.org/licenses/by/4.0/", ngay_tai="2026-12-15", ten_goc="Beep"))
    dat("freesound/y_te/202_khong_json.wav", zap)
    dat("freesound/cong_nghe/300_static_hiss.wav", 0.2 * rng.standard_normal(SR),               # nhiễu trắng 1 s: chói
        dict(url="u", tac_gia="x", giay_phep="http://creativecommons.org/publicdomain/zero/1.0/", ngay_tai="2026-12-15", ten_goc="Static hiss"))
    dat("freesound/hai_huoc_nhe/301_bruh.wav", zap,
        dict(url="u", tac_gia="x", giay_phep="http://creativecommons.org/publicdomain/zero/1.0/", ngay_tai="2026-12-15", ten_goc="Bruh sound effect"))
    dat("youtube/bai_hat.wav", zap, dict(tac_gia="x", ngay_tai="2026-12-15", dong_giay_phep="Bạn có thể dùng bản nhạc này"))
    # nhạc 40 s, nhịp 120 BPM, mỗi 8 s lặp lại y hệt
    tt = np.arange(8 * SR) / SR
    o = np.zeros(8 * SR)
    for b in range(16):
        k = int(b * 0.5 * SR); n = int(0.12 * SR)
        o[k:k + n] += np.sin(2 * np.pi * 70 * np.arange(n) / SR) * np.exp(-np.arange(n) / SR * 30) * 0.6
    o += 0.08 * np.sin(2 * np.pi * 220 * tt) * (1 + 0.5 * np.sin(2 * np.pi * tt / 8))
    nhac = dat("pixabay/nhac/calm_study_piano.wav", np.tile(o, 5), dict(url="https://pixabay.com/x", tac_gia="y", ngay_tai="2026-12-15"))
    nhac.with_name(nhac.stem + "_chung_nhan.png").write_bytes(b"\x89PNG")
    monkeypatch.setattr(sys, "argv", ["x"])
    nhap.main()
    tv.muc_luc.cache_clear()
    return goc, nhap


def test_loc_giay_phep_va_chuan_hoa(thu_vien):
    goc, _ = thu_vien
    ml = tv.muc_luc()
    assert sorted(m["ten"] for m in ml["sfx"].values()) == ["electric_zap_01", "electric_zap_02", "electric_zap_03"]
    for m in ml["sfx"].values():
        x = tv.doc(goc / m["file"])
        assert abs(tv.lufs_tuc_thoi_max(x) - (-14.0)) < 0.3 or tv.dinh_db(x) > -1.2     # -14 LUFS hoặc chạm trần đỉnh
        assert tv.dinh_db(x) <= -0.9
        assert m["do_dai"] < 1.0                                                          # đã cắt khoảng lặng
        assert abs(x[0]).max() < 1e-3 and abs(x[-1]).max() < 1e-3                         # fade hai đầu
    loai = {r["file"]: r["ly_do"] for r in csv.DictReader((goc / "bi_loai.csv").open(encoding="utf-8"))}
    assert "bị cấm" in loai["freesound/y_te/200_heartbeat.wav"]
    assert "CC-BY" in loai["freesound/y_te/201_beep.wav"]
    assert "thiếu" in loai["freesound/y_te/202_khong_json.wav"]
    assert "chói" in loai["freesound/cong_nghe/300_static_hiss.wav"]
    assert "meme" in loai["freesound/hai_huoc_nhe/301_bruh.wav"]
    assert {m["nhom"] for m in ml["sfx"].values()} == {"khoa_hoc_vu_tru"}          # thư mục nhóm cũ -> nhóm mới
    assert "ảnh chụp" in loai["youtube/bai_hat.wav"]
    gp = tv.giay_phep()
    assert len(gp) == 4 and all(r["can_ghi_nguon"] == "không" for r in gp.values())
    assert (goc / "giay_phep" / "pixabay").exists()


def test_nhac_bpm_lap_do_to(thu_vien):
    goc, _ = thu_vien
    (m,) = tv.muc_luc()["nhac"].values()
    assert m["nhom"] == "lofi_chill"
    assert abs(m["bpm"] - 120) < 3
    assert m["lap"] is not None and abs((m["lap"][1] - m["lap"][0]) % 8) < 0.1
    assert abs(tv.lufs_tich_hop(tv.doc(goc / m["file"])) - (-23)) < 0.5


def test_goi_lib_tat_dinh_va_ghi_nguon(thu_vien, tmp_path):
    a = tv.tim_sfx("lib?:dien_tu_truong", "video_x", "2", "1.0")
    assert a == tv.tim_sfx("lib?:dien_tu_truong", "video_x", "2", "1.0")
    chon = {tv.tim_sfx("lib?:dien_tu_truong", "video_x", "2", str(t))["ten"] for t in range(12)}
    assert len(chon) > 1                                       # đổi mốc thì đổi âm, đỡ lặp
    assert tv.tim_sfx("lib:dien_tu_truong/electric_zap_02")["ten"] == "electric_zap_02"     # tên nhóm cũ vẫn gọi được
    assert tv.tim_sfx("lib:khoa_hoc_vu_tru/electric_zap_02")["ten"] == "electric_zap_02"
    assert tv.tim_sfx("lib?:khoa_hoc_vu_tru", "video_x", "2", "1.0") == a
    with pytest.raises(ValueError):
        tv.tim_sfx("lib?:tien_bac_kinh_te")
    ranh = [0, 5 * SR, 12 * SR, 70 * SR]                         # dài hơn bài 40 s -> phải lặp
    bed, m = tv.nhac_nen({"tam_trang": "nhe_nhang_hoc_tap"}, ranh, "video_x")
    assert bed.shape == (70 * SR, 2) and abs(bed[0]).max() < 1e-3 and abs(bed[-1]).max() < 1e-3
    assert np.abs(bed[60 * SR:61 * SR]).max() > 0.01            # đoạn lặp vẫn có tiếng
    td = tmp_path / "title.txt"
    td.write_text("Tiêu đề\n", encoding="utf-8")
    assert tv.them_ghi_nguon(td) == []                           # CC0, Pixabay: không cần ghi nguồn
    tv.DA_DUNG["cb_1"] = {}
    tv.GIAY_PHEP.write_text(tv.GIAY_PHEP.read_text(encoding="utf-8") + "cb_1,f,CC-BY,u,tg,CC BY 4.0,2026-12-15,có,\"Bài X của tg, CC BY\",tat_ca\n", encoding="utf-8")
    assert tv.them_ghi_nguon(td) == ["Bài X của tg, CC BY"]
    assert tv.them_ghi_nguon(td) == []                           # không thêm lặp
    assert td.read_text(encoding="utf-8").count("Bài X") == 1


def test_lufs_chuan():
    """Sóng sin 1 kHz biên độ 0 dBFS ở một kênh = -3,01 LUFS (ITU-R BS.1770)."""
    t = np.arange(3 * SR) / SR
    x = np.column_stack([np.sin(2 * np.pi * 997 * t), np.zeros_like(t)])
    assert abs(tv.lufs_tich_hop(x) - (-3.01)) < 0.1


def test_pipeline_tron_lib_va_nhac(thu_vien, tmp_path):
    """prepare_audio thật: SFX lib?: + nhạc nền có ducking, video cũ (không NHAC) không đổi đường đi."""
    import types
    from core import pipeline
    from audio import am_thanh
    goc, _ = thu_vien
    d = tmp_path / "video_thu"; (d / "voice").mkdir(parents=True)
    tt = np.arange(int(2.0 * SR)) / SR
    giong = 0.3 * np.sin(2 * np.pi * 200 * tt) * (tt > 0.5)                     # "giọng" bắt đầu từ 0,5 s
    tv.ghi_wav(d / "voice" / "khung_01.wav", np.column_stack([giong, giong]))
    (d / "title.txt").write_text("Thử\n", encoding="utf-8")
    cfg = types.SimpleNamespace(KHUNG=[(1, "a", lambda *a: None, 2.0, True, False), (2, "b", lambda *a: None, 3.0, False, True)],
                                SFX={1: [(0.2, "lib?:dien_tu_truong")], 2: [(0.5, "lib:dien_tu_truong/electric_zap_01")]},
                                TU_DONG_AM=False, NHAC={"tam_trang": "nhe_nhang_hoc_tap", "muc": -20})
    pipeline.configure(cfg, d)
    rows = pipeline.plan()
    out = tmp_path / "build"
    pipeline.prepare_audio(rows, out, True)
    a1, a2 = am_thanh.read_audio(out / "am_khung_01.wav"), am_thanh.read_audio(out / "am_khung_02.wav")
    assert np.abs(a1[int(0.2 * SR):int(0.45 * SR)]).max() > 0.05                # SFX thư viện vang lên
    assert set(tv.DA_DUNG) >= {"fs100"} and len(tv.DA_DUNG) >= 2                 # sfx + bài nhạc được ghi nhận
    nhac_im = np.abs(a2[int(1.5 * SR):int(2.5 * SR)]).mean()                     # khung 2 không có giọng
    assert nhac_im > 0.005
    cfg.NHAC = None
    pipeline.configure(cfg, d)
    pipeline.prepare_audio(pipeline.plan(), out, True)                          # không NHAC: chạy như cũ
    pipeline.NHAC = None
