"""Video: VÌ SAO GAS TRONG BẾP CÓ THỂ LÀM SẬP NHÀ.
Móc: hai vụ nổ gas tháng 11/2026 (TP HCM, Hà Nội — chỉ nêu sự kiện). Gas lỏng nở ~250 lần, nặng hơn không khí,
mùi là chất pha thêm, khoảng nồng độ cháy nổ, tia lửa < 1 mJ, cháy trong phòng kín → áp suất làm sập tường,
thử rò bằng nước xà phòng, các bước khi ngửi thấy gas, đầu báo đặt thấp.
10 khung, nhịp đọc 3,5 tiếng/giây. Kịch bản: kich_ban.txt."""
from canh_a import khung1, khung2, khung3, khung4, khung5
from canh_b import khung6, khung7, khung8, khung9, khung10

TEN = "Why Kitchen Gas Can Bring Down a House"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True
MB_CHU = False
XF = 0.5

KHUNG = [
    (1, "Móc: hai vụ nổ tháng 11", khung1, 13.6, True, False),
    (2, "Trong bình: chất lỏng nén", khung2, 11.9, XF, False),
    (3, "Nặng hơn không khí", khung3, 11.1, XF, False),
    (4, "Mùi gas là chuông báo", khung4, 12.5, XF, False),
    (5, "Khoảng nồng độ cháy nổ", khung5, 12.2, XF, False),
    (6, "Tia lửa rất nhỏ là đủ", khung6, 10.2, XF, False),
    (7, "Vì sao sập cả căn nhà", khung7, 13.1, XF, False),
    (8, "Tìm chỗ rò bằng nước xà phòng", khung8, 11.4, XF, False),
    (9, "Khi ngửi thấy mùi gas", khung9, 11.1, XF, False),
    (10, "Đầu báo đặt thấp + câu hỏi", khung10, 10.2, XF, True),
]

SFX = {
    1: [(0.0, "drone", 8.0), (3.2, "sonar"), (4.4, "sonar", 1.1), (8.8, "whoosh"), (10.4, "suck")],
    2: [(1.6, "pop"), (5.7, "click"), (5.9, "bubble"), (6.4, "bubble", 1.2), (8.4, "riser", 1.6)],
    3: [(0.8, "thud"), (2.2, "thud", 1.2), (4.0, "whoosh"), (4.6, "downlifter")],
    4: [(1.9, "sparkle"), (4.0, "pop"), (6.5, "suck"), (9.3, "monitor_beep"), (9.9, "monitor_beep", 1.2)],
    5: [(1.5, "blip"), (3.0, "blip", 1.2), (4.4, "blip", 1.4), (3.4, "count_up"), (9.0, "beats", 12.2, 70, 140)],
    6: [(1.0, "click"), (1.05, "zap"), (3.0, "click"), (3.05, "zap"), (5.0, "swish"), (6.0, "swish"),
        (7.2, "swish"), (8.6, "tape_stop")],
    7: [(0.2, "riser", 0.6), (0.4, "impact"), (0.45, "sub_drop"), (3.4, "riser", 2.8), (6.0, "glass_ping"),
        (6.6, "impact", 0.8), (6.65, "thud"), (7.2, "thud", 1.2), (7.6, "crackle")],
    8: [(0.6, "error_buzz"), (3.0, "paper"), (4.4, "paper"), (6.6, "bubble"), (7.6, "bubble", 1.2),
        (8.8, "bubble"), (10.0, "bubble", 0.9)],
    9: [(1.4, "card_flip"), (2.9, "card_flip"), (3.2, "whoosh", 0.8), (4.2, "card_flip"), (4.4, "error_buzz"),
        (7.2, "card_flip"), (9.4, "success")],
    10: [(0.0, "drone", 10.0), (2.8, "monitor_beep"), (3.3, "monitor_beep"), (3.8, "monitor_beep"),
         (5.8, "whoosh"), (7.6, "question")],
}
CUES = {}
