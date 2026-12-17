"""Thay các khung kỹ thuật theo shot_plan.md. Mỗi lớp nền có thể tắt riêng."""
from pathlib import Path
from tools.moc_phu_de import cues_tu_moc
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .captions import phu_de_theo_khung, co_phu_de

TEN = "TÊN VIDEO MẪU"
CORE_MIN = (1, 0, 1)
CHU_DE = None  # Tùy shot plan, chọn từ core.bang_mau.CHU_DE hoặc dùng token của engine.
NEN = None  # gradient, luoi, hat, giay khi đã chọn CHU_DE
TU_DONG_AM = False

# Ghi t0/t1 hoạt hình ở đây nếu muốn chia cụm khác cách ngắt của kịch bản.
CHIA_CUM = {}
CANH = [
    (1, "Sóng ngang", khung1, 4., False, False),
    (2, "Hình khối", khung2, 4., False, False),
]
GOC = Path(__file__).parent
CUM = phu_de_theo_khung(GOC, CANH, CHIA_CUM)
CUES = cues_tu_moc(GOC / "voice", CUM)
KHUNG = [(k, ten, co_phu_de(fn, CUM[k]), D, vao, ra) for k, ten, fn, D, vao, ra in CANH]

# Điền sau khi lập kế hoạch. Sau alignment, kiểm từng mốc theo giây thực.
MOOD = None
NHAC = None  # Ghi đè bằng dict(nguon="thu_vien", file=..., neu_thieu="loi") nếu có quyền.
AMBIENCE = None
CUE_AM = []
CHUYEN_KHUNG = None
AM_THANH = {
    "phien_ban": 2, "giong": "ban_B",
    "nhac": NHAC if NHAC is not None else (dict(mood=MOOD, duck_db=-12) if MOOD else None),
    "ambience": AMBIENCE,
    "sfx": dict(cue=CUE_AM, chuyen_khung=CHUYEN_KHUNG, duck_db=-3),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}

