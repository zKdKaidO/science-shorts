"""Video: ĐỐT THAN SƯỞI TRONG PHÒNG KÍN — KHÍ CO GIẾT NGƯỜI THẾ NÀO, MÁY BÁO CO HOẠT ĐỘNG RA SAO?
Móc: ca ngộ độc CO do sưởi than mùa rét 2026 (Bạch Mai, Hà Tĩnh). Than cháy thiếu ô-xi sinh CO; CO chiếm chỗ
ô-xi trên hemoglobin; người ngủ không tỉnh; nhóm nguy cơ, nguồn CO khác; cảm biến điện hoá; việc cần làm.
Cảnh thật Wikimedia Commons (assets/CREDIT.txt) + phòng ngủ 3D. Kịch bản: kich_ban.txt."""
from canh_a import khung1, khung2, khung3, khung4
from canh_b import khung5, khung6, khung7
import sys
from pathlib import Path

import canh_a
import canh_b

TEN = "Carbon Monoxide: The Silent Killer in a Closed Room"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True
MB_CHU = False
XF = 0.35

KHUNG = [
    (1, "Không bao giờ tỉnh dậy", khung1, 18.8, True, False),
    (2, "Lửa thiếu ô-xi", khung2, 16.2, XF, False),
    (3, "Kẻ chiếm chỗ trong máu", khung3, 16.2, XF, False),
    (4, "Vì sao người ngủ không tỉnh", khung4, 17.9, XF, False),
    (5, "Ai nguy hiểm nhất, CO còn từ đâu", khung5, 15.6, XF, False),
    (6, "Bên trong máy báo CO", khung6, 16.5, XF, False),
    (7, "Sưởi sao cho an toàn", khung7, 16.5, XF, True),
]


def _t(ds, i):
    return ds[i][1]


A, B = canh_a, canh_b
SFX = {
    1: [(0.0, "drone", 16.0), (_t(A.PD1, 1), "whoosh"), (_t(A.PD1, 3), "whoosh"), (_t(A.PD1, 5), "whoosh"),
        (_t(A.PD1, 7), "sub_drop"), (_t(A.PD1, 7), "impact"), (_t(A.PD1, 8), "whoosh"), (_t(A.PD1, 9), "question")],
    2: [(0.2, "crackle"), (_t(A.PD2, 1), "pop"), (_t(A.PD2, 3), "swoop"), (_t(A.PD2, 4), "downlifter"),
        (_t(A.PD2, 6), "glitch"), (_t(A.PD2, 7), "drone", 5.0)],
    3: [(0.3, "bubble"), (_t(A.PD3, 1), "swoop"), (_t(A.PD3, 2), "blip"), (_t(A.PD3, 3) + 0.2, "click"),
        (_t(A.PD3, 4), "click"), (_t(A.PD3, 5), "click"), (_t(A.PD3, 6), "click"), (_t(A.PD3, 7), "beats",
                                                                                   _t(A.PD3, 9) + 2, 70, 95)],
    4: [(0.3, "beats", 6.0, 60, 54), (_t(A.PD4, 5), "drone", 5.0), (_t(A.PD4, 8), "whoosh"),
        (_t(A.PD4, 10), "sub_drop")],
    5: [(_t(B.PD5, 0), "blip"), (_t(B.PD5, 0) + 0.7, "blip"), (_t(B.PD5, 1), "blip"), (_t(B.PD5, 1) + 0.6, "blip"),
        (_t(B.PD5, 4) - 0.3, "whoosh"), (_t(B.PD5, 5) - 0.3, "whoosh"), (_t(B.PD5, 8), "thud")],
    6: [(0.2, "swish"), (_t(B.PD6, 2), "whoosh"), (_t(B.PD6, 3), "swoop"), (_t(B.PD6, 5), "electric_hum", 3.0),
        (_t(B.PD6, 7), "count_up"), (_t(B.PD6, 8), "monitor_beep"), (_t(B.PD6, 8) + 0.5, "monitor_beep"),
        (_t(B.PD6, 8) + 1.0, "monitor_beep")],
    7: [(_t(B.PD7, 2), "pop"), (_t(B.PD7, 5) + 0.6, "error_buzz"), (_t(B.PD7, 9), "whoosh"),
        (_t(B.PD7, 11), "success")],
}

_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(_ROOT.parent))
try:
    from cong_cu.moc_phu_de import cues_tu_moc  # noqa: E402
    CUES = cues_tu_moc(_ROOT / "voice", {1: A.PD1, 2: A.PD2, 3: A.PD3, 4: A.PD4, 5: B.PD5, 6: B.PD6, 7: B.PD7})
except FileNotFoundError:
    CUES = {}
