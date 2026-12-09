"""Video: TỪ HẠT NHÂN ĐẾN DÒNG ĐIỆN — lò phản ứng nước áp lực (PWR) và kiến thức Vật lí 12.
12 khung, nhịp đọc 3,5 tiếng/giây (thời lượng = số tiếng / 3,5 + 0,5 s). Kịch bản: kich_ban.txt."""
from canh_a import khung1, khung2, khung3, khung4, khung5, khung6
from canh_b import khung7, khung8, khung9, khung10, khung11, khung12

TEN = "From Nucleus to Electricity — PWR"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True          # thẻ chữ tự gắn tiếng (pop, swish, stamp...)
MB_CHU = False
XF = 0.5

KHUNG = [
    # số, tên,                                   hàm,     thời lượng, vào, ra
    (1, "Mở đầu: chiếc ấm khổng lồ", khung1, 11.1, True, False),
    (2, "Dòng năng lượng", khung2, 11.1, XF, False),
    (3, "Phân hạch", khung3, 14.8, XF, False),
    (4, "Khối lượng thành nhiệt", khung4, 13.6, XF, False),
    (5, "Phản ứng dây chuyền, thanh điều khiển", khung5, 15.1, XF, False),
    (6, "Nước làm chậm nơtron", khung6, 13.1, XF, False),
    (7, "Vòng sơ cấp: nóng mà không sôi", khung7, 15.1, XF, False),
    (8, "Bộ sinh hơi", khung8, 15.9, XF, False),
    (9, "Tua bin", khung9, 13.1, XF, False),
    (10, "Máy phát điện", khung10, 15.4, XF, False),
    (11, "Bình ngưng và hiệu suất", khung11, 13.1, XF, False),
    (12, "Toàn cảnh và kết", khung12, 16.2, XF, True),
]

# Hiệu ứng âm thanh viết tay (giây hoạt hình gốc). Thẻ chữ đã tự có tiếng (TU_DONG_AM).
SFX = {
    1: [(0.2, "drone", 10.5), (0.3, "whoosh", 1.2), (2.6, "question"), (6.6, "bubble"), (8.6, "swoop"),
        (9.6, "reveal")],
    2: [(1.7, "laser"), (3.4, "sparkle"), (4.4, "bubble"), (5.4, "riser", 1.0), (6.4, "electric_hum", 1.6),
        (8.0, "ding")],
    3: [(0.3, "swoop"), (1.8, "card_flip"), (3.6, "whoosh", 0.9), (5.4, "laser"), (7.9, "crackle"),
        (8.7, "impact", 1.0), (8.75, "sub_drop", 1.0), (10.6, "zap"), (12.0, "thud"), (12.9, "glass_ping")],
    4: [(0.3, "shimmer", 1.4), (1.0, "crackle"), (4.4, "scribble"), (6.4, "whoosh", 0.9), (11.2, "thud"),
        (12.8, "gong")],
    5: [(0.5, "pop"), (1.3, "pop", 1.15), (2.1, "pop", 1.3), (2.9, "pop", 1.5), (4.0, "swish"), (6.6, "monitor_beep"),
        (10.0, "whoosh", 0.9), (12.9, "thud"), (13.3, "downlifter", 1.5)],
    6: [(2.0, "laser")] + [(t, "blip", 1.3 - 0.15 * i) for i, t in enumerate((4.0, 5.0, 6.0, 7.2))]
       + [(8.9, "glass_ping"), (10.0, "bubble")],
    7: [(0.3, "electric_hum", 4.0), (1.9, "ticks", 4.2, 9.0), (6.9, "ticks", 8.0, 12.0), (8.3, "swish"),
        (9.0, "riser", 4.5), (13.6, "ding")],
    8: [(0.3, "bubble"), (4.3, "shimmer", 1.4), (8.3, "bubble"), (9.0, "bubble"), (11.7, "success")],
    9: [(0.3, "swoop"), (1.7, "riser", 6.0), (7.7, "count_up"), (10.3, "click")],
    10: [(0.3, "electric_hum", 14.0), (4.3, "blip"), (7.7, "zap"), (10.9, "ding")],
    11: [(0.3, "whoosh", 0.9), (1.0, "bubble"), (3.0, "bubble"), (6.9, "downlifter", 1.5), (9.4, "click"),
         (11.6, "glass_ping")],
    12: [(0.3, "swoop"), (2.6, "swish"), (3.7, "swish"), (5.2, "swish"), (7.0, "whoosh", 1.2), (9.9, "error_buzz"),
         (10.6, "success")] + [(11.45 + 0.85 * i, "pop", 1.0 + 0.1 * i) for i in range(5)]
        + [(15.0, "gong")],
}
CUES = {}
