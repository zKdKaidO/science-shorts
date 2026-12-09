"""Video: LỰC TỪ vs LỰC LORENTZ — phân biệt, lực từ lên dây, quy tắc nắm tay phải / bàn tay trái, lực Lorentz.
14 khung, nhịp đọc 3,5 tiếng/giây (thời lượng = số tiếng / 3,5 + 0,5 s). Kịch bản: kich_ban.txt."""
from canh_a import khung1, khung2, khung3, khung4, khung5, khung6, khung7
from canh_b import khung8, khung9, khung10, khung11, khung12, khung13, khung14

TEN = "Magnetic Force vs Lorentz Force"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True          # thẻ chữ tự gắn tiếng (pop, swish, stamp...)
MB_CHU = False
XF = 0.5

KHUNG = [
    # số, tên,                                   hàm,     thời lượng, vào, ra
    (1, "Mở đầu: hai cái tên, một nguồn gốc", khung1, 12.8, True, False),
    (2, "Từ trường tác dụng lên ai?", khung2, 13.9, XF, False),
    (3, "Lực từ: điểm đặt và phương", khung3, 11.6, XF, False),
    (4, "Độ lớn lực từ và góc θ", khung4, 11.4, XF, False),
    (5, "Nắm tay phải: dây thẳng", khung5, 12.8, XF, False),
    (6, "Nắm tay phải: ống dây", khung6, 10.2, XF, False),
    (7, "Quy tắc bàn tay trái", khung7, 13.1, XF, False),
    (8, "Hai dây song song", khung8, 12.5, XF, False),
    (9, "Phóng to vào trong dây: lực Lorentz", khung9, 15.1, XF, False),
    (10, "Lực Lorentz: độ lớn và chiều", khung10, 13.9, XF, False),
    (11, "Không sinh công, chỉ bẻ hướng", khung11, 11.1, XF, False),
    (12, "Ứng dụng", khung12, 13.6, XF, False),
    (13, "Khi nào dùng cái nào?", khung13, 15.4, XF, False),
    (14, "Câu hỏi cuối", khung14, 10.2, XF, True),
]

# Hiệu ứng âm thanh viết tay (giây hoạt hình gốc), dạng (t, tên, *tham số). Thẻ chữ đã tự có tiếng (TU_DONG_AM).
SFX = {
    1: [(0.1, "whoosh", 0.6), (0.3, "thud"), (1.7, "whoosh", 0.6), (1.9, "electric_hum", 1.5), (3.4, "whoosh", 0.6),
        (3.6, "shimmer", 1.6), (6.0, "swoop"), (10.5, "impact", 1.0), (10.55, "sub_drop", 1.0), (11.3, "question")],
    2: [(1.0, "tick"), (1.6, "tick", 1.1), (2.2, "tick", 1.2), (3.6, "swoop"), (6.4, "whoosh_rev"),
        (7.6, "swish"), (10.2, "swoop")],
    3: [(0.2, "thud"), (2.6, "click"), (3.2, "swish"), (6.4, "pop"), (8.6, "click"), (9.4, "click")],
    4: [(0.8, "count_up"), (2.2, "count_up"), (3.6, "count_up"), (5.3, "ticks", 7.0, 4),
        (8.4, "ticks", 9.8, 4), (9.8, "ding")],
    5: [(0.6, "electric_hum", 2.5), (3.6, "swoop"), (6.3, "click"), (9.2, "shimmer", 1.4), (9.6, "blip")],
    6: [(0.2, "electric_hum", 6.0), (1.4, "swoop"), (3.0, "click"), (7.4, "pop"), (7.8, "pop", 1.15)],
    7: [(0.6, "swoop"), (3.4, "click"), (6.6, "click"), (9.6, "click"), (10.3, "impact", 1.0), (11.0, "swish")],
    8: [(4.0, "swish"), (7.0, "swish"), (8.6, "suck"), (10.4, "stamp")],
    9: [(0.4, "warp"), (1.2, "lab_ambience", 4.0), (6.3, "sparkle", 1.0), (7.6, "impact", 0.8), (11.7, "riser", 1.6),
        (13.3, "ding")],
    10: [(0.2, "whoosh", 0.6), (1.0, "pop"), (4.6, "swoop"), (8.0, "pop", 1.2), (10.3, "glitch"), (11.4, "swoop")],
    11: [(0.3, "drone", 10.0), (0.6, "blip")] + [(0.6 + 2 * 3.14159265 / 1.55 * k, "tick", 1.0 + 0.1 * k)
                                                   for k in range(1, 3)] + [(8.2, "reveal")],
    12: [(0.3, "whoosh", 0.8), (3.6, "shimmer", 2.0), (6.6, "whoosh", 0.6), (6.9, "laser"), (8.2, "laser"),
         (10.6, "whoosh", 0.6)] + [(10.9 + 0.55 * k, "thud") for k in range(5)],
    13: [(1.8, "card_flip"), (3.4, "card_flip"), (5.6, "card_flip"), (8.4, "whoosh_rev"), (10.8, "pop"),
         (11.6, "ding")],
    14: [(0.2, "question"), (1.6, "clock_tick"), (2.6, "clock_tick"), (3.6, "clock_tick"), (4.6, "clock_tick"),
         (5.6, "tape_stop"), (6.2, "question"), (8.0, "pop")],
}
CUES = {}
