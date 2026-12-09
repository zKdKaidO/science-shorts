"""Video: XĂNG E10 — chuyện gì xảy ra trong bình xăng.
Phân cực, etanol kéo ẩm, tách lớp nước, ống hút ở đáy, lắc xe, đếm phân tử khí khi cháy,
năng lượng mỗi lít, octan / làm mát / cháy kiệt, cảm giác thật khi chạy E10.
11 khung, nhịp đọc 3,5 tiếng/giây (thời lượng = số tiếng / 3,5 + 0,5 s). Kịch bản: kich_ban.txt."""
from canh_a import khung1, khung2, khung3, khung4, khung5, khung6
from canh_b import khung7, khung8, khung9, khung10, khung11

TEN = "E10 Gasoline: What Changes in Your Tank"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True
MB_CHU = False
XF = 0.5

KHUNG = [
    (1, "Văn bản E10", khung1, 13.4, True, False),
    (2, "Hai phân tử rất khác nhau", khung2, 14.2, XF, False),
    (3, "Phân cực và không phân cực", khung3, 13.4, XF, False),
    (4, "Etanol kéo hơi ẩm vào bình", khung4, 13.9, XF, False),
    (5, "Quá ngưỡng: tách lớp", khung5, 13.1, XF, False),
    (6, "Ống hút xăng nằm ở đáy", khung6, 13.6, XF, False),
    (7, "Lắc xe: nước dạt đi tạm thời", khung7, 12.5, XF, False),
    (8, "Đếm phân tử khí", khung8, 13.6, XF, False),
    (9, "Năng lượng mỗi lít", khung9, 15.1, XF, False),
    (10, "Octan, làm mát, cháy kiệt", khung10, 14.5, XF, False),
    (11, "Cảm giác thật + câu hỏi", khung11, 12.5, XF, True),
]

SFX = {
    1: [(0.1, "paper"), (0.5, "ticks", 3.0, 6), (1.8, "scribble"), (3.0, "stamp"), (3.05, "thud"),
        (4.6, "scribble"), (6.1, "ticks", 7.0, 10), (8.4, "pop"), (8.6, "sparkle"), (10.8, "question")],
    2: [(0.2, "drone", 2.4), (2.6, "swoop"), (6.4, "shimmer"), (7.3, "shimmer", 1.2), (8.4, "whoosh"),
        (8.7, "pop"), (11.5, "click")],
    3: [(0.8, "suck"), (2.9, "shimmer", 1.2), (3.6, "blip"), (5.0, "blip", 1.3), (5.9, "whoosh_rev"),
        (6.8, "ding"), (8.6, "swoop"), (10.6, "ding", 1.2)],
    4: [(0.5, "swoop"), (2.7, "sparkle"), (3.0, "sparkle", 1.2), (4.7, "whoosh"), (5.0, "whoosh", 0.8),
        (6.5, "bubble"), (9.3, "swish"), (10.8, "whoosh_rev")],
    5: [(0.3, "count_up"), (3.0, "glitch"), (4.0, "shimmer"), (6.4, "downlifter"), (9.0, "thud"),
        (10.0, "whoosh_rev")],
    6: [(0.6, "sonar"), (3.4, "crackle"), (6.4, "suck"), (8.1, "error_buzz"), (8.8, "error_buzz", 1.2),
        (9.9, "whoosh"), (11.2, "success")],
    7: [(0.6, "swoop"), (2.8, "bubble"), (5.2, "downlifter"), (7.8, "tape_stop"), (9.0, "bubble", 1.2),
        (10.2, "bubble"), (10.6, "bubble", 0.8)],
    8: [(0.3, "question"), (7.9, "impact"), (8.0, "whoosh"), (8.2, "ticks", 8.9, 6), (10.7, "impact", 1.1),
        (10.9, "ticks", 11.7, 12), (12.1, "stamp"), (12.15, "thud")],
    9: [(0.3, "whoosh"), (3.0, "sparkle"), (6.6, "riser", 1.4), (8.2, "riser", 1.2), (9.4, "downlifter"),
        (10.4, "pop"), (11.3, "count_up"), (12.6, "blip")],
    10: [(0.3, "electric_hum", 4.5), (1.6, "punch"), (1.62, "impact", 0.9), (4.0, "zap"), (4.05, "whoosh"),
         (5.0, "whoosh_rev"), (5.6, "sparkle"), (8.3, "whoosh"), (11.6, "success")],
    11: [(0.0, "drone", 12.0), (8.9, "swish"), (9.2, "whoosh"), (10.4, "question"), (11.2, "gong")],
}
CUES = {}
