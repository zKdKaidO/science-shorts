"""Nhạc nền: (1) tự sáng tác bằng code — thuộc quyền dự án, không cần giấy phép; (2) bài trong thư viện có giấy phép.

Phương pháp của bản B (Audio Lab 01): pad răng cưa lệch tông + arpeggio pluck có delay ping-pong + sub, reverb chung;
hợp âm đổi ở CHỖ NGẮT CÂU của lời đọc (không ép theo nhịp cắt hình); mật độ lớp theo nội dung từng khung.
Không có gì của Roman được gắn cứng ở đây: hợp âm/mật độ riêng của một video nằm trong video.py của video đó.
"""
import math

import numpy as np

from .. import thu_vien_am as TV
from . import dsp
from .tai_nguyen import xac_minh

SR = dsp.SR

# Hợp âm: tên -> (nốt trầm sub, nốt pad) theo MIDI. Thêm hợp âm mới ở đây hoặc truyền "hop_am_them" trong cấu hình.
HOP_AM = {
    "Dm9": (38, [50, 57, 60, 64, 65]), "Bbmaj7": (46, [53, 57, 58, 62, 65]), "Fadd9": (41, [53, 57, 60, 65, 67]),
    "C/E": (40, [52, 55, 60, 62, 67]), "Gm9": (43, [55, 58, 62, 65, 69]), "A7sus4": (45, [52, 57, 62, 64, 67]),
    "A": (45, [52, 57, 61, 64, 69]), "F": (41, [53, 57, 60, 65, 69]), "C": (36, [52, 55, 60, 64, 67]),
    "Dm": (38, [50, 57, 62, 65, 69]), "Bb": (46, [53, 58, 62, 65, 70]), "Dsus2": (38, [50, 57, 62, 64, 69]),
    "Bbmaj7#11": (46, [53, 57, 58, 64, 65]), "Gmadd9": (43, [55, 58, 62, 67, 69]),
    "Am7": (45, [52, 55, 60, 64, 67]), "Em7": (40, [52, 55, 59, 62, 67]), "Cmaj7": (36, [52, 55, 59, 64, 67]),
    "G": (43, [55, 59, 62, 67, 71]), "Gsus2": (43, [55, 57, 62, 67, 69]), "Ebmaj7": (39, [51, 55, 58, 62, 67]),
}

# Mood nội dung -> chất liệu. mat_do = (pad, arpeggio, sub) 0..1. "thu_vien" = thư mục tâm trạng tương ứng trong thư viện.
MOOD = {
    "kham_pha":   {"tien_trinh": ["Dm9", "Bbmaj7", "Fadd9", "C/E"], "bpm": 84, "mat_do": (0.9, 0.7, 0.8),
                   "thu_vien": "tai_lieu_kham_pha", "mo_ta": "khám phá khoa học: tò mò, sáng, chuyển động nhẹ"},
    "bi_an":      {"tien_trinh": ["Dsus2", "Bbmaj7#11", "Gmadd9", "A7sus4"], "bpm": 72, "mat_do": (0.8, 0.0, 0.8),
                   "thu_vien": "cang_thang_dieu_tra", "mo_ta": "bí ẩn / câu hỏi mở: chỉ pad, không arpeggio"},
    "hao_hung":   {"tien_trinh": ["F", "C", "Dm", "Bb"], "bpm": 96, "mat_do": (1.0, 1.0, 1.0),
                   "thu_vien": "cinematic_hung_trang", "mo_ta": "hào hứng / cao trào: đầy, sáng"},
    "cang_thang": {"tien_trinh": ["Dm", "Bb", "Gm9", "A7sus4"], "bpm": 88, "mat_do": (0.9, 0.5, 1.0),
                   "thu_vien": "cang_thang_dieu_tra", "mo_ta": "căng thẳng: thứ, trầm dày, arpeggio thưa"},
    "nhe_nhang":  {"tien_trinh": ["Fadd9", "C/E", "Dm9", "Bbmaj7"], "bpm": 70, "mat_do": (0.8, 0.35, 0.6),
                   "thu_vien": "cam_xuc_nhe_nhang", "mo_ta": "nhẹ nhàng / đời sống: thưa, mềm"},
    "lich_su":    {"tien_trinh": ["Dm", "F", "C", "Gm9"], "bpm": 76, "mat_do": (0.9, 0.4, 0.7),
                   "thu_vien": "tai_lieu_kham_pha", "mo_ta": "lịch sử / tài liệu: trang nghiêm, đều"},
    "khong_gian": {"tien_trinh": ["Dsus2", "Bbmaj7#11", "Fadd9", "Gmadd9"], "bpm": 66, "mat_do": (0.95, 0.25, 0.8),
                   "thu_vien": "tai_lieu_kham_pha", "mo_ta": "không gian / vũ trụ: rộng, chậm, arpeggio rất thưa"},
}

MAC_DINH = {
    "nguon": "tu_tao",          # "tu_tao" | "thu_vien"
    "mood": "kham_pha",         # một mood cho cả video, hoặc {khung: mood}
    "hop_am": None,             # None = tự đặt theo chỗ ngắt câu; hoặc [(mốc, "tên hợp âm"), ...]
    "mat_do": None,             # {khung: (pad, arp, sub)} ghi đè mức theo mood
    "bpm": None,                # None = theo mood (mood của khung đầu)
    "chuyen_giong": 0,          # dịch cao độ (nửa cung), để các video không giống hệt nhau
    "muc_db": -1.5,             # chỉnh mức nhạc sau khi trộn ba lớp (bản B: -1,5 dB)
    "duck_db": -12.0,           # hạ thêm khi có giọng
    "duck": {"nguong_db": -46.0, "attack": 0.05, "release": 0.6},
    "fade_vao": 0.25, "fade_ra": 2.5,
    "hop_am_min_s": 2.0, "hop_am_max_s": 6.5,
    "seed": 1912,
    "lang": [],                 # khoảng lặng: [{"tu": mốc, "den": mốc, "db": -30}]
    "neu_thieu": "loi",         # thư viện không có bài hợp lệ: "loi" (dừng) | "tu_tao" | "tat"
}


def cau_hinh(cfg):
    if cfg in (None, False):
        return None
    if isinstance(cfg, str):
        cfg = {"mood": cfg}
    c = dict(MAC_DINH)
    c.update(cfg)
    if (c["bpm"] is not None and not 1 <= c["bpm"] <= 600) or not c["mood"] or c["hop_am_max_s"] <= 0:
        raise ValueError("Cần mood, BPM 1..600 và hop_am_max_s dương")
    if c["neu_thieu"] not in ("loi", "tu_tao", "tat"):
        raise ValueError("Sai nhac.neu_thieu")
    for m in ([c["mood"]] if isinstance(c["mood"], str) else list(c["mood"].values())):
        if m not in MOOD:
            raise ValueError("Mood nhạc '{}' không có (có: {})".format(m, ", ".join(MOOD)))
    return c


def mood_khung(c, k):
    return c["mood"] if isinstance(c["mood"], str) else c["mood"].get(k, next(iter(c["mood"].values())))


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def _saw(f, n, pha0=0.0):
    ph = (pha0 + np.arange(n) * f / SR) % 1.0
    return (2 * ph - 1).astype(np.float32)


def _pad_doan(notes, n, rng):
    x = np.zeros((n, 2), np.float32)
    for m in notes:
        for cent, pan in ((-7, -0.5), (0, 0.0), (7, 0.5)):
            s = _saw(hz(m) * 2 ** (cent / 1200), n, rng.random())
            x[:, 0] += s * (1 - max(pan, 0)) * 0.6
            x[:, 1] += s * (1 + min(pan, 0)) * 0.6
    return x / len(notes)


def ke_hoach_hop_am(c, bo):
    """[(giây video, tên hợp âm)]. Có "hop_am" thì dùng (mốc giải bằng BoMoc); không thì tự đặt:
    đổi ở đầu mỗi khung và ở chỗ ngắt câu, giữ mỗi hợp âm trong [hop_am_min_s, hop_am_max_s]."""
    if c.get("hop_am"):
        ds = [(0.0 if m == 0 else bo.giay(m), ten) for m, ten in c["hop_am"]]
        ds.sort(key=lambda x: x[0])
        return ds
    moc = []
    for k in bo.thu_tu:
        moc.append((bo.bat_dau[k], k, True))
        moc += [(t, k, False) for t in bo.cho_ngat_cau(k)]
    moc.sort()
    chon = []
    for t, k, dau_khung in moc:
        if chon and t - chon[-1][0] < c["hop_am_min_s"] and not dau_khung:
            continue
        if chon and t - chon[-1][0] < 0.8:            # đầu khung quá sát mốc trước -> thay mốc trước
            chon.pop()
        chon.append((t, k))
    # chèn thêm mốc nếu một hợp âm kéo quá dài
    day = []
    for (t, k), (t2, _) in zip(chon, chon[1:] + [(bo.tong, None)]):
        day.append((t, k))
        so = int((t2 - t) // c["hop_am_max_s"])
        for j in range(1, so + 1):
            day.append((t + (t2 - t) * j / (so + 1), k))
    out, chi_so = [], {}
    for t, k in day:
        md = mood_khung(c, k)
        tt = MOOD[md]["tien_trinh"]
        i = chi_so.get(md, 0)
        out.append((t, tt[i % len(tt)]))
        chi_so[md] = i + 1
    return out


def _mat_do_theo_thoi_gian(c, bo, t):
    out = np.zeros((len(t), 3), np.float32)
    for k in bo.thu_tu:
        a = bo.bat_dau[k]
        b = a + bo.rows[k]["D"]
        md = (c.get("mat_do") or {}).get(k, MOOD[mood_khung(c, k)]["mat_do"])
        w = np.clip((t - a + 0.6) / 1.2, 0, 1) * np.clip((b - t + 0.6) / 1.2, 0, 1)
        out += w[:, None] * np.array(md, np.float32)
    return out


def sang_tac(c, bo, n):
    """Nhạc tự sinh (n, 2) cho cả video, trước ducking. Trả (nhạc, thông tin)."""
    rng = np.random.default_rng(c["seed"])
    tong = n / SR
    t = np.arange(n) / SR
    bang = dict(HOP_AM, **(c.get("hop_am_them") or {}))
    bpm = c["bpm"] or MOOD[mood_khung(c, bo.thu_tu[0])]["bpm"]
    not8 = 60.0 / bpm / 2
    dich = int(c.get("chuyen_giong", 0))
    pad = np.zeros((n, 2), np.float32)
    sub = np.zeros((n, 2), np.float32)
    arp = np.zeros((n, 2), np.float32)
    kh = ke_hoach_hop_am(c, bo)
    moc = kh + [(tong, None)]
    tat_dan = 1.6
    for (a, ten), (b, _) in zip(moc, moc[1:]):
        if ten not in bang:
            raise ValueError("Hợp âm '{}' chưa có trong HOP_AM (thêm bằng 'hop_am_them')".format(ten))
        bass, notes = bang[ten]
        bass, notes = bass + dich, [x + dich for x in notes]
        if a < 0 or a >= tong:
            raise ValueError("Mốc hợp âm ngoài timeline")
        i0 = int(a * SR)
        i1 = min(n, int((b + tat_dan) * SR))
        m = i1 - i0
        if m <= 0:
            continue
        tt = np.arange(m) / SR
        env = np.minimum(1, tt / 0.9) * np.clip(1 - (tt - (b - a)) / tat_dan, 0, 1)
        pad[i0:i1] += _pad_doan(notes, m, rng) * env[:, None]
        s = np.sin(2 * np.pi * hz(bass) * tt) + 0.25 * np.sin(2 * np.pi * 2 * hz(bass) * tt)
        sub[i0:i1] += (s * env)[:, None].astype(np.float32)
        thu_tu = [notes[0] + 12, notes[2] + 12, notes[3] + 12, notes[4] + 12, notes[3] + 12, notes[2] + 12]
        k = 0
        tn = a
        while tn < b - 0.05:
            mm = thu_tu[k % len(thu_tu)]
            j0 = int(tn * SR)
            L = min(int(1.2 * SR), n - j0)
            if L > 0:
                q = np.arange(L) / SR
                f = hz(mm)
                tone = (np.sin(2 * np.pi * f * q) + 0.45 * np.sin(2 * np.pi * 2 * f * q) * np.exp(-q / 0.12)
                        + 0.2 * np.sin(2 * np.pi * 3 * f * q) * np.exp(-q / 0.06))
                e = np.minimum(1, q / 0.004) * np.exp(-q / 0.42)
                pan = 0.35 * math.sin(k * 1.7)
                vel = 0.8 + 0.2 * ((k * 5) % 3) / 2
                s = (tone * e * vel).astype(np.float32)
                arp[j0:j0 + L, 0] += s * (1 - max(pan, 0))
                arp[j0:j0 + L, 1] += s * (1 + min(pan, 0))
            k += 1
            tn += not8
    pad = dsp.lpf(dsp.hpf(pad, 110, 2), 1900, 4)
    sub = dsp.lpf(sub, 160, 2)
    arp = dsp.lpf(dsp.hpf(arp, 250, 2), 4200, 2)
    dl = int(3 * not8 * SR)                                   # delay ping-pong móc chấm
    wet = np.zeros_like(arp)
    for lap in range(1, 5):
        sh = np.zeros_like(arp)
        if dl * lap < len(arp):
            sh[dl * lap:] = arp[:-dl * lap]
        wet += (sh[:, ::-1] if lap % 2 else sh) * 0.38 ** lap
    arp = arp + dsp.lpf(wet, 3000, 2) * 0.6
    md = _mat_do_theo_thoi_gian(c, bo, t)
    pad *= md[:, 0:1]
    arp *= md[:, 1:2]
    sub *= md[:, 2:3]
    pad, _ = dsp.chuan_do_to(pad, -26)
    arp, _ = dsp.chuan_do_to(arp, -29)
    sub, _ = dsp.chuan_do_to(sub, -31)
    mix, _ = dsp.reverb(pad + arp + sub, dsp.ir(3.0, 2.2, 5200), 0.35)
    mix = mix * dsp.fade(n, c["fade_vao"], c["fade_ra"], tong)
    mix = mix * 10 ** (c["muc_db"] / 20)
    return mix.astype(np.float32), {"nguon": "tu_tao", "bpm": bpm, "hop_am": [[round(a, 3), ten] for a, ten in kh]}


def tu_thu_vien(c, bo, n, seed):
    """Bài trong thư viện có giấy phép (qua thu_vien_am: chỉ bài có trong muc_luc.json + giay_phep.csv)."""
    md = mood_khung(c, bo.thu_tu[0])
    cfg = {"tam_trang": c.get("tam_trang") or MOOD[md]["thu_vien"], "file": c.get("file"),
           "muc": c.get("muc_lufs", -20), "duck_khi_co_voice": 0, "fade": c["fade_ra"],
           "doi_khung_db": c.get("doi_khung_db", -3)}
    ranh = [0] + [int(round(bo.bat_dau[k] * SR)) for k in bo.thu_tu[1:]] + [n]
    if cfg["fade"] <= 0:
        raise ValueError("fade_ra của nhạc thư viện phải dương")
    xac_minh(TV.chon_nhac(cfg, n / SR, seed))
    x, bai = TV.nhac_nen(cfg, ranh, seed)
    # thư viện tính mức theo -16 LUFS giọng như nhạc tự tạo: muc_lufs -20 ~ thấp hơn giọng 4 LU trước ducking
    return x[:n], {"nguon": "thu_vien", "bai": bai["file"], "id": bai["id"], "tam_trang": cfg["tam_trang"]}


def lam_nhac(cfg, bo, n, seed):
    """Nhạc (n, 2) trước ducking hoặc None. Trả (nhạc|None, thông tin)."""
    c = cau_hinh(cfg)
    if c is None:
        return None, {"nguon": None}
    if c["nguon"] == "thu_vien":
        try:
            return tu_thu_vien(c, bo, n, seed)
        except ValueError as e:
            if c["neu_thieu"] == "tu_tao":
                x, info = sang_tac(c, bo, n)
                info["ghi_chu"] = "thư viện thiếu bài ({}) -> nhạc tự tạo".format(e)
                return x, info
            if c["neu_thieu"] == "tat":
                return None, {"nguon": None, "ghi_chu": "thư viện thiếu bài ({}) -> không nhạc".format(e)}
            raise ValueError("Nhạc nền: {}. Đặt 'neu_thieu': 'tu_tao' | 'tat', hoặc nhập bài có giấy phép.".format(e))
    if c["nguon"] != "tu_tao":
        raise ValueError("nhac.nguon phải là 'tu_tao' hoặc 'thu_vien'")
    return sang_tac(c, bo, n)


def duong_lang(c, bo, n):
    """Độ lợi (n, 1) cho các khoảng lặng nhạc (fade 0,4 s hai đầu)."""
    g = np.ones(n, np.float32)
    if not c or not c.get("lang"):
        return g[:, None]
    t = np.arange(n) / SR
    for L in c["lang"]:
        a, b = bo.giay(L["tu"]), bo.giay(L["den"])
        sau = 1 - 10 ** (L.get("db", -40) / 20)
        w = np.clip((t - a + 0.4) / 0.4, 0, 1) * np.clip((b - t + 0.4) / 0.4, 0, 1)
        g *= 1 - sau * w
    return g[:, None]
