"""Xử lý giọng đọc (clone hay giọng thu) — chỉ EQ nhẹ + nén nhẹ, không đổi mô hình giọng.

Preset "ban_B" = thông số bản B (Audio Lab 01) người dùng đã nghe duyệt trên video_kinh_roman. Đây là điểm khởi đầu,
không phải chuẩn bắt buộc: mỗi project có thể chỉnh từng thông số hoặc tắt hẳn (`"giong": None`).
"""
from . import dsp

PRESET = {
    # căn cứ đo (Audio Lab 01): giọng clone tối (3,2–6,4 kHz thấp hơn vùng 100–200 Hz ~27 dB), dày 200–400 Hz
    "ban_B": {
        "hpf_hz": 75,                                 # bỏ ầm dưới 75 Hz
        "eq": [("peak", 260, 1.0, -2.0),              # bớt đục
               ("peak", 3200, 0.9, 3.0),              # presence: rõ phụ âm trên loa điện thoại
               ("highshelf", 7000, 0.7, 1.5)],        # chút "không khí"
        "nen": {"nguong_db": -26.0, "ti_le": 2.0, "attack": 0.010, "release": 0.16},
        "muc_lufs": -16.0,                            # mức tham chiếu của giọng trong bản trộn (trước master)
    },
    # giữ nguyên chất giọng, chỉ đặt mức (dùng cho giọng thu thật đã xử lý sẵn)
    "tu_nhien": {"hpf_hz": 60, "eq": [], "nen": None, "muc_lufs": -16.0},
}

GIOI_HAN = {"eq_db": 6.0, "ti_le": 4.0}          # chặn cấu hình quá tay (giọng chói / méo / bẹt)


def cau_hinh(cfg):
    """None/"tat" -> tắt; tên preset; hoặc dict {"preset": "ban_B", ...ghi đè}."""
    if cfg in (None, False, "tat"):
        return None
    if isinstance(cfg, str):
        if cfg not in PRESET:
            raise ValueError("Preset giọng '{}' không có (có: {})".format(cfg, ", ".join(PRESET)))
        return dict(PRESET[cfg])
    c = dict(PRESET[cfg.get("preset", "ban_B")])
    c.update({k: v for k, v in cfg.items() if k != "preset"})
    return c


def kiem_tra(c):
    """Lỗi cấu hình dễ làm hỏng giọng -> ValueError."""
    if c is None:
        return
    for kind, f0, q, g in c.get("eq") or []:
        if abs(g) > GIOI_HAN["eq_db"]:
            raise ValueError("EQ giọng {} dB ở {} Hz quá mạnh (giới hạn ±{} dB)".format(g, f0, GIOI_HAN["eq_db"]))
    n = c.get("nen")
    if n and n.get("ti_le", 2.0) > GIOI_HAN["ti_le"]:
        raise ValueError("Tỉ lệ nén giọng {} quá cao (giới hạn {}:1) — không dùng nén để tăng độ to".format(
            n["ti_le"], GIOI_HAN["ti_le"]))


def xu_ly(voice, cfg):
    """voice (n, 2) -> (giọng đã xử lý, thông tin). cfg None -> chỉ đặt mức -16 LUFS (giữ nguyên chất giọng)."""
    c = cau_hinh(cfg)
    kiem_tra(c)
    info = {"preset": None if c is None else (cfg if isinstance(cfg, str) else cfg.get("preset", "ban_B")),
            "nen_giam_max_db": 0.0}
    y = voice
    if c is not None:
        if c.get("hpf_hz"):
            y = dsp.hpf(y, c["hpf_hz"], 2)
        for kind, f0, q, g in c.get("eq") or []:
            y = dsp.eq(y, kind, f0, q, g)
        if c.get("nen"):
            y, info["nen_giam_max_db"] = dsp.nen(y, **c["nen"])
    muc = -16.0 if c is None else c.get("muc_lufs", -16.0)
    y, info["lufs_vao"] = dsp.chuan_do_to(y, muc)
    info["muc_lufs"] = muc
    return y, info
