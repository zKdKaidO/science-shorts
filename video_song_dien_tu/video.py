"""Video: CÁC LOẠI SÓNG ĐIỆN TỪ — tính chất (sóng ngang, cùng pha, chân không, đổi môi trường) và thang sóng.
13 khung, nhịp đọc 3,5 tiếng/giây (thời lượng = số tiếng / 3,5 + 0,5 s). Kịch bản: kich_ban.txt."""
from canh_a import khung1, khung2, khung3, khung4, khung5, khung6
from canh_b import khung7, khung8, khung9, khung10, khung11, khung12, khung13

TEN = "Electromagnetic Waves — One Wave, Many Jobs"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True          # thẻ chữ tự gắn tiếng (pop, swish, stamp...)
MB_CHU = False
XF = 0.5

KHUNG = [
    # số, tên,                                   hàm,     thời lượng, vào, ra
    (1, "Mở đầu: cùng một loại sóng", khung1, 10.5, True, False),
    (2, "Sóng ngang: E ⊥ B ⊥ v", khung2, 13.9, XF, False),
    (3, "E và B cùng pha", khung3, 8.8, XF, False),
    (4, "Chân không, không khí, nước", khung4, 16.5, XF, False),
    (5, "Đổi môi trường: f giữ, λ đổi", khung5, 11.9, XF, False),
    (6, "Thang sóng điện từ", khung6, 11.6, XF, False),
    (7, "Sóng trung", khung7, 14.2, XF, False),
    (8, "Sóng ngắn", khung8, 13.4, XF, False),
    (9, "Sóng cực ngắn", khung9, 11.9, XF, False),
    (10, "Vi ba", khung10, 16.5, XF, False),
    (11, "Hồng ngoại", khung11, 13.1, XF, False),
    (12, "Tử ngoại", khung12, 14.5, XF, False),
    (13, "Tổng kết", khung13, 11.6, XF, True),
]

# Hiệu ứng âm thanh viết tay (giây hoạt hình gốc). Thẻ chữ đã tự có tiếng (TU_DONG_AM).
SFX = {
    1: [(0.2, "drone", 10.0), (0.3, "blip"), (0.9, "monitor_beep"), (1.7, "click"), (2.9, "shimmer", 1.2),
        (5.4, "suck"), (6.6, "whoosh", 1.0), (9.4, "reveal")],
    2: [(0.3, "warp"), (2.0, "electric_hum", 3.5), (6.3, "tape_stop"), (6.4, "pop"), (7.8, "pop", 1.15),
        (10.8, "pop", 1.3), (11.5, "impact", 1.0), (11.55, "sub_drop", 1.0)],
    3: [(0.2, "whoosh_rev"), (0.6, "heartbeat"), (2.2, "ding"), (4.4, "blip"), (6.6, "impact"), (6.65, "gong")],
    4: [(0.3, "lab_ambience", 5.5), (0.6, "ticks", 3.2, 6), (1.6, "suck"), (3.4, "laser"), (6.3, "swoop"),
        (7.0, "whoosh", 1.2), (14.9, "downlifter", 1.2)],
    5: [(0.3, "question"), (4.0, "ticks", 11.5, 2), (6.6, "success"), (9.4, "scribble")],
    6: [(0.3, "swoop"), (1.0, "riser", 9.0), (2.9, "sparkle"), (9.0, "count_up"), (10.0, "ding")],
    7: [(0.2, "crackle"), (0.6, "sonar"), (4.4, "zap"), (5.6, "zap"), (6.8, "zap"), (8.6, "whoosh_rev"),
        (8.9, "drone", 5.0), (9.4, "sonar"), (11.9, "success")],
    8: [(0.2, "crackle")] + [(2.2 + 6.8 * (i + 1) / 12, "blip", 1.0 + 0.04 * i) for i in range(12)]
       + [(10.0, "pop"), (10.9, "pop", 1.15), (11.7, "pop", 1.3)],
    9: [(0.2, "laser"), (1.6, "laser"), (3.1, "laser"), (3.0, "sparkle"), (5.0, "swoop"), (6.0, "blip"),
        (6.7, "blip", 1.2), (7.4, "blip", 1.4), (9.3, "error_buzz")],
    10: [(0.2, "electric_hum", 8.0), (5.0, "scribble"), (8.4, "warp"), (8.6, "ticks", 12.0, 6),
         (9.9, "crackle"), (12.2, "swoop"), (12.4, "sonar"), (13.7, "ding")],
    11: [(0.2, "clock_tick"), (2.0, "shimmer", 1.4), (7.2, "glitch"), (7.4, "reveal"), (8.3, "electric_hum", 2.0),
         (10.6, "click"), (11.6, "monitor_beep")],
    12: [(0.3, "riser", 2.6), (2.9, "impact"), (3.6, "electric_hum", 6.5), (5.4, "crackle"), (6.6, "sparkle"),
         (9.7, "error_buzz"), (10.5, "whoosh", 1.0), (11.0, "zap"), (11.4, "gong")],
    13: [(0.2, "swoop")] + [(1.0 + 0.35 * i, "pop", 1.0 + 0.08 * i) for i in range(6)]
        + [(7.7, "question"), (8.6, "question"), (9.1, "riser", 1.5), (10.6, "success")],
}
CUES = {}
