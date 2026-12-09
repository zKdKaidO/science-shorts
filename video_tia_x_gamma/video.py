"""Video: TIA X VÀ TIA GAMMA — vị trí trên thang sóng, cách sinh ra, tính chất, X-quang / CT / soi hành lí,
ứng dụng gamma, che chắn và an toàn bức xạ. Nối tiếp video_song_dien_tu.
14 khung, nhịp đọc 3,5 tiếng/giây (thời lượng = số tiếng / 3,5 + 0,5 s). Kịch bản: kich_ban.txt."""
from canh_a import khung1, khung2, khung3, khung4, khung5, khung6, khung7
from canh_b import khung8, khung9, khung10, khung11, khung12, khung13, khung14

TEN = "X-rays and Gamma Rays"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True          # thẻ chữ tự gắn tiếng (pop, swish, stamp...)
MB_CHU = False
XF = 0.5

KHUNG = [
    # số, tên,                               hàm,     thời lượng, vào, ra
    (1, "Mở đầu: bàn tay năm 1895", khung1, 12.5, True, False),
    (2, "Vị trí trên thang sóng", khung2, 12.5, XF, False),
    (3, "Tia X sinh ra thế nào", khung3, 13.4, XF, False),
    (4, "99 % thành nhiệt", khung4, 12.2, XF, False),
    (5, "Tia gamma đến từ hạt nhân", khung5, 12.8, XF, False),
    (6, "Không mang điện, đi thẳng", khung6, 13.9, XF, False),
    (7, "Tính chất chung", khung7, 11.6, XF, False),
    (8, "Vì sao X-quang thấy xương", khung8, 10.8, XF, False),
    (9, "Chụp CT", khung9, 11.6, XF, False),
    (10, "Soi hành lí ở sân bay", khung10, 10.8, XF, False),
    (11, "Ứng dụng của tia gamma", khung11, 13.6, XF, False),
    (12, "Chặn bằng gì?", khung12, 11.6, XF, False),
    (13, "An toàn bức xạ", khung13, 10.8, XF, False),
    (14, "Tổng kết + câu hỏi", khung14, 13.1, XF, True),
]

# Hiệu ứng âm thanh viết tay (giây hoạt hình gốc), dạng (t, tên, *tham số). Thẻ chữ đã tự có tiếng (TU_DONG_AM).
SFX = {
    1: [(0.0, "drone", 1.6), (1.3, "warp"), (2.95, "zap"), (6.2, "glass_ping"), (8.2, "whoosh_rev"),
        (10.6, "reveal"), (10.65, "sub_drop", 0.8)],
    2: [(0.6, "swoop"), (2.4, "blip"), (3.0, "blip", 1.2), (4.0, "sparkle", 0.8), (8.4, "blip", 1.4),
        (9.6, "riser", 1.4)],
    3: [(0.2, "electric_hum", 13.0), (3.0, "crackle"), (6.0, "count_up"), (7.0, "zap"), (8.4, "zap"),
        (9.9, "impact", 0.8), (10.1, "sparkle", 1.2)],
    4: [(0.4, "crackle"), (3.4, "riser", 1.2), (8.4, "bubble"), (9.8, "whoosh_rev"), (10.4, "electric_hum", 1.8)],
    5: [(0.2, "geiger"), (3.3, "pop", 1.3), (4.0, "heartbeat"), (5.2, "heartbeat"), (6.4, "heartbeat"),
        (8.7, "laser"), (8.75, "impact", 0.7)],
    6: [(2.5, "electric_hum", 4.0), (3.4, "swish"), (4.3, "swish", 1.2), (5.2, "laser"), (10.2, "laser", 1.2),
        (11.6, "ding")],
    7: [(0.8, "whoosh", 1.0), (3.4, "thud"), (4.4, "paper"), (5.8, "shimmer", 1.0), (7.6, "crackle"),
        (9.0, "error_buzz")],
    8: [(0.6, "whoosh", 0.8), (3.8, "thud"), (6.6, "whoosh_rev"), (7.6, "reveal")],
    9: [(0.3, "swoop"), (3.0, "electric_hum", 5.8), (3.2, "ticks", 8.6, 5), (7.2, "monitor_beep"),
        (9.0, "monitor_beep", 1.2)],
    10: [(0.2, "ticks", 2.8, 3), (2.6, "whoosh", 0.8), (3.0, "thud"), (7.6, "monitor_beep"), (8.0, "error_buzz")],
    11: [(2.0, "laser"), (3.2, "laser", 1.1), (5.0, "shimmer", 1.2), (7.6, "whoosh", 0.6), (8.4, "sparkle"),
         (10.9, "whoosh", 0.6), (11.6, "sonar"), (12.6, "blip")],
    12: [(0.6, "whoosh", 0.8), (1.0, "thud"), (4.0, "glass_ping"), (6.6, "thud"), (9.6, "sub_drop", 1.0)],
    13: [(0.6, "thud"), (6.8, "card_flip"), (7.0, "countdown_beep"), (7.9, "card_flip"), (9.0, "card_flip"),
         (9.6, "success")],
    14: [(0.2, "swoop"), (6.8, "question"), (7.4, "whoosh", 0.8), (9.6, "tape_stop"), (10.2, "clock_tick"),
         (11.2, "clock_tick"), (12.4, "gong")],
}
CUES = {}
