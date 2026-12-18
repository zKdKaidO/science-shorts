"""Video: SA MẠC KHÔ NHẤT THẾ GIỚI BỖNG PHỦ KÍN HOA (Atacama 2026).
Kể theo một nhân vật: hạt giống ngủ dưới cát. Ảnh thật (Landsat, ISS, ảnh hoa CC) cho phần có thật,
hình vẽ code cho cơ chế (mưa El Niño, mặt cắt đất, lá giữ nước, ngân hàng hạt). Kịch bản: script.txt;
nguồn: assets/CREDIT.txt. Chuẩn bị tư liệu: chuan_bi_tu_lieu.py."""
from pathlib import Path

from .scenes.scene_01 import PD1, khung1
from .scenes.scene_02 import PD2, khung2
from .scenes.scene_03 import PD3, khung3
from .scenes.scene_04 import PD4, khung4
from .scenes.scene_05 import PD5, khung5
from .scenes.scene_06 import PD6, khung6

TEN = "Sa mac kho nhat the gioi bong phu kin hoa"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = False
MB_CHU = False
XF = 5 / 60

KHUNG = [
    (1, "Nơi khô nhất lại nở hoa", khung1, 10.01, True, False),
    (2, "Một trận mưa hiếm", khung2, 12.34, XF, False),
    (3, "Hạt giống ngủ dưới cát", khung3, 12.31, XF, False),
    (4, "Cuộc chạy đua", khung4, 13.16, XF, False),
    (5, "Những hạt ngủ lâu nhất", khung5, 17.11, XF, False),
    (6, "Sa mạc đang chờ", khung6, 15.79, XF, True),
]

_ROOT = Path(__file__).resolve().parent
from tools.moc_phu_de import cues_tu_moc  # noqa: E402

PD = {1: PD1, 2: PD2, 3: PD3, 4: PD4, 5: PD5, 6: PD6}
try:
    CUES = cues_tu_moc(_ROOT / "voice", PD)
except FileNotFoundError:
    CUES = {}


def fx(n, t, am, muc, ly_do, can="dinh"):
    return dict(khung=n, t_hh=t, am=am, muc=muc, ly_do=ly_do, can=can, lech_dinh=0)


AM_THANH = dict(
    phien_ban=2, giong="ban_B",
    nhac=dict(mood={1: "bi_an", 2: "cang_thang", 3: "bi_an", 4: "kham_pha",
                    5: "kham_pha", 6: "nhe_nhang"},
              duck_db=-12, muc_db=-1.5),
    ambience=None,
    sfx=dict(duck_db=-4, cue=[
        fx(1, .05, "lib:moi_truong_thanh_pho/wind_gust_01", -30, "Gió sa mạc mở đầu", "dau"),
        fx(1, 2.75, "lib:chuyen_canh/cinematic_woosh_sfx_01", -28, "Sang ảnh vệ tinh"),
        fx(1, 4.3, "swish", -30, "Thanh trượt trước/sau"),
        fx(1, 5.6, "sparkle", -29, "Khoanh sườn đồi ngả tím"),
        fx(1, 6.35, "reveal", -29, "Thảm hoa thật hiện ra"),
        fx(2, 1.6, "lib:moi_truong_thanh_pho/water_droplets_01", -30, "Vài giọt rơi vào cốc", "dau"),
        fx(2, 2.95, "whoosh", -29, "Sang biển Thái Bình Dương"),
        fx(2, 6.0, "shimmer", -30, "Biển ấm lên"),
        fx(2, 8.2, "lib:moi_truong_thanh_pho/thunder_ogg_01", -27, "Mây đen vào bờ, sấm"),
        fx(2, 8.6, "lib:moi_truong_thanh_pho/rain_thunder_mp3_01", -29, "Mưa lớn", "dau"),
        fx(2, 10.4, "whoosh", -30, "Dòng lũ chảy"),
        fx(3, 1.2, "lib:chuyen_canh/swoosh_mp3_01", -29, "Chui xuống lòng đất"),
        fx(3, 1.6, "pop", -30, "Nhãn hạt giống"),
        fx(3, 7.1, "lib:hoi_hop/clock_ticking_01", -30, "Năm tháng trôi", "dau"),
        fx(3, 9.0, "lib:moi_truong_thanh_pho/water_droplets_01", -29, "Nước ngấm xuống", "dau"),
        fx(3, 10.6, "pop", -28, "Hạt nứt"),
        fx(3, 11.0, "sparkle", -30, "Mầm nhú"),
        fx(4, .1, "riser", -32, "Cuộc chạy đua bắt đầu", "dau"),
        fx(4, 1.5, "pop", -29, "Mọc"),
        fx(4, 2.6, "sparkle", -28, "Nở hoa"),
        fx(4, 4.4, "pop", -29, "Hạt rơi"),
        fx(4, 5.75, "lib:chuyen_canh/glassy_transition_01", -29, "Ảnh hoa thật"),
        fx(4, 7.0, "whoosh", -30, "Sang mặt cắt lá"),
        fx(4, 8.1, "lib:chu_ui/soft_ui_button_01", -28, "Lông mịn"),
        fx(4, 9.3, "lib:chu_ui/soft_ui_button_01", -28, "Lớp sáp"),
        fx(4, 10.75, "ding", -30, "Giữ chặt giọt nước"),
        fx(5, 1.6, "whoosh", -30, "Sang sơ đồ"),
        fx(5, 2.95, "ding", -29, "Chấm mới sáng lên"),
        fx(5, 4.6, "lib:chuyen_canh/swoosh_mp3_01", -30, "Sang dòng thời gian"),
        fx(5, 7.2, "whoosh_rev", -28, "Tua ngược về 1997"),
        fx(5, 8.3, "glass_ping", -29, "Mốc 1997"),
        fx(5, 11.9, "lib:tin_tuc_tai_lieu/page_flipping_wav_01", -30, "Sang nhặt hạt"),
        fx(5, 13.0, "lib:hai_huoc_nhe/snapcracklepop_wav_01", -32, "Hạt rơi vào tay"),
        fx(5, 14.3, "glass_ping", -30, "Lọ hạt lên kệ"),
        fx(5, 14.9, "glass_ping", -31, "Lọ hạt lên kệ"),
        fx(6, .1, "lib:moi_truong_thanh_pho/wind_gust_01", -31, "Hoa tàn, gió khô", "dau"),
        fx(6, 1.1, "pop", -30, "Hạt mới rơi xuống"),
        fx(6, 5.7, "lib:chu_ui/soft_ui_button_01", -28, "Câu hỏi 1"),
        fx(6, 9.9, "lib:chu_ui/soft_ui_button_01", -28, "Câu hỏi 2"),
        fx(6, 11.8, "lib:chuyen_canh/space_swoosh_brighter_01", -29, "Kéo lên quỹ đạo"),
        fx(6, 15.0, "gong", -29, "Khép video"),
    ]),
    xuat_stem=True,
    master=dict(lufs=-14., tran_db=-2.3), khep_cuoi_s=.6)
