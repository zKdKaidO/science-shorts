"""Video: ĐIỆN MẶT TRỜI TRÊN MÁI — VÌ SAO ĐƯỢC HỖ TRỢ TIỀN?
Móc: Hải Phòng, Quảng Ninh hỗ trợ 2–6 triệu đồng/hộ lắp điện mặt trời tự dùng từ 1/1/2027 (chỉ nêu sự kiện).
Máy phát (cảm ứng điện từ), cơ cấu nguồn điện Việt Nam 10 tháng 2025 (EVN), pin quang điện không quay,
El Niño góp phần nóng + ít mưa (hè 2023 hồ về mực nước chết), đỉnh phụ tải dời sang tối → pin lưu trữ.
6 khung, nhịp đọc 3,5 tiếng/giây. Kịch bản: script.txt."""
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = "Solar on Your Roof: Why Get Paid?"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True
MB_CHU = False
XF = 0.5

KHUNG = [
    (1, "Móc: tiền cho mái nhà", khung1, 14.2, True, False),
    (2, "Mọi nhà máy đều quay máy phát", khung2, 18.8, XF, False),
    (3, "Điện Việt Nam từ đâu", khung3, 19.9, XF, False),
    (4, "Pin mặt trời không quay", khung4, 16.5, XF, False),
    (5, "Nóng hơn, ít nước hơn", khung5, 18.8, XF, False),
    (6, "Trữ nắng trưa cho buổi tối", khung6, 19.6, XF, True),
]

SFX = {
    1: [(0.3, "whoosh"), (2.6, "card_flip"), (3.15, "card_flip"), (3.7, "card_flip"), (4.25, "card_flip"),
        (4.8, "card_flip"), (7.8, "count_up"), (8.4, "ding"), (10.9, "question")],
    2: [(1.0, "electric_hum", 9.0), (2.4, "zap"), (11.0, "whoosh"), (11.4, "bubble"), (13.2, "swoop"),
        (17.1, "swish")],
    3: [(3.0, "thud"), (6.0, "pop"), (8.4, "pop", 1.1), (12.0, "pop", 1.2), (14.0, "pop", 1.3), (16.6, "reveal"),
        (18.0, "whoosh")],
    4: [(0.4, "whoosh"), (2.6, "swoop"), (4.0, "sparkle"), (5.6, "sparkle"), (6.6, "shimmer"), (10.4, "swish"),
        (11.4, "zap"), (12.6, "click")],
    5: [(0.3, "warp"), (4.4, "whoosh"), (5.6, "pop"), (7.2, "downlifter"), (9.2, "stamp"), (11.0, "error_buzz"),
        (14.2, "tape_stop"), (15.7, "thud"), (16.5, "thud"), (17.3, "thud")],
    6: [(0.3, "swish"), (2.6, "pop"), (5.8, "pop"), (11.8, "sonar"), (14.8, "count_up"), (15.0, "success"),
        (16.0, "shimmer")],
}
CUES = {}
