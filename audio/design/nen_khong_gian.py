"""Ambience — lớp "không khí" rất nhỏ tạo cảm giác không gian, không phải nhạc.

Loại tự sinh (không cần giấy phép):
  "khong_gian"  nhiễu dải 180–1400 Hz, biên độ đổi rất chậm (bản B: vũ trụ / thiên văn)
  "phong"       room tone ấm 80–600 Hz (phòng thí nghiệm, trong nhà)
  "gio"         gió nhẹ 300–2500 Hz, dao động chậm hơn (ngoài trời)
  "song_bien"   sóng vỡ xa, bọt xô bờ trễ hơn tiếng trầm, không lặp bản thu
Hoặc âm thư viện CC0: "lib:moi_truong_thanh_pho/rain_thunder_mp3_01" (lặp nối mềm cho đủ dài).
"""
import numpy as np

from .. import thu_vien_am as TV
from . import dsp
from .tai_nguyen import xac_minh

SR = dsp.SR

LOAI = {
    "khong_gian": {"hp": 180, "lp": 1400, "lfo": (0.045, 0.11), "seed": 160000},
    "phong": {"hp": 80, "lp": 600, "lfo": (0.03, 0.07), "seed": 2207},
    "gio": {"hp": 300, "lp": 2500, "lfo": (0.08, 0.17), "seed": 3101},
    "song_bien": {"hp": 75, "lp": 570, "seed": 8831},
}
MAC_DINH = {"loai": "khong_gian", "muc_lufs": -44.0, "duck_db": -4.0, "fade_vao": 1.5, "fade_ra": 2.5}


def cau_hinh(cfg):
    if cfg in (None, False):
        return None
    if isinstance(cfg, str):
        cfg = {"loai": cfg}
    c = dict(MAC_DINH)
    c.update(cfg)
    return c


def tu_sinh(loai, n):
    p = LOAI[loai]
    rng = np.random.default_rng(p["seed"])
    x = rng.standard_normal((n, 2)).astype(np.float32)
    x = dsp.lpf(dsp.hpf(x, p["hp"], 2), p["lp"], 2)
    t = np.arange(n) / SR
    if loai == "song_bien":
        # The continuous phase avoids discontinuities at wave boundaries.
        phase = (2*np.pi/4.56*t + .42*np.sin(.95*t) + .8*np.sin(.38*t))[:,None]
        x *= .23 + .77*((1+np.sin(phase))*.5)**2
        foam = rng.standard_normal((n, 2)).astype(np.float32)
        foam = dsp.lpf(dsp.hpf(foam, 650, 2), 4800, 2)
        x += foam*(.024+.118*((1+np.sin(phase-.8))*.5)**3)
        return x.astype(np.float32)
    f1, f2 = p["lfo"]
    lfo = 0.65 + 0.35 * np.sin(2 * np.pi * f1 * t + 1.0) * np.sin(2 * np.pi * f2 * t)
    return (x * lfo[:, None]).astype(np.float32)


def lam_ambience(cfg, n):
    """(ambience (n, 2) trước ducking | None, thông tin)."""
    c = cau_hinh(cfg)
    if c is None:
        return None, {"loai": None}
    loai = c["loai"]
    if TV.la_ten_lib(loai):
        m = TV.tim_sfx(loai)
        xac_minh(m)
        TV.DA_DUNG[m["id"]] = m
        x = TV._lap(TV._doc_muc(m["file"]), n, m)
        info = {"loai": loai, "id": m["id"]}
    elif loai in LOAI:
        x = tu_sinh(loai, n)
        info = {"loai": loai, "nguon": "tu_sinh"}
    else:
        raise ValueError("Ambience '{}' không có (tự sinh: {}; hoặc 'lib:<nhóm>/<tên>')".format(loai, ", ".join(LOAI)))
    x, _ = dsp.chuan_do_to(x, c["muc_lufs"])
    x = x * dsp.fade(n, c["fade_vao"], c["fade_ra"])
    return x.astype(np.float32), info
