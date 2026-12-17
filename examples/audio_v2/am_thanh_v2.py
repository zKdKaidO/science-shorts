"""Thiết kế âm thanh bản B (Audio Lab 01, người dùng đã nghiệm thu) cho video_kinh_roman, viết theo API v2.

Đây là dữ liệu RIÊNG của Roman (hợp âm, mật độ, 23 cue) — không nằm trong pipeline chung.
Chỉ dùng đối chiếu trong project thử có mốc Roman. Không tự bật cho dự án khác.
"""


def _tu(k, chu, lan=1, cuoi=False, lech=0.0):
    return {"khung": k, "tu": chu, "lan": lan, "cuoi": cuoi, "lech": lech}


# hợp âm đổi ở chỗ ngắt câu của lời đọc (mốc theo voice/moc_chu.json)
HOP_AM = [
    ({"t": 0.0}, "Dm9"), (_tu(1, "Kính"), "Bbmaj7"), (_tu(1, "Trong", 2), "Fadd9"), (_tu(1, "ta"), "C/E"),
    ({"ranh_gioi": 2}, "Dm9"), (_tu(2, "Nó"), "Bbmaj7"), (_tu(2, "nghĩa"), "Gm9"), (_tu(2, "từ"), "A7sus4"),
    (_tu(2, "năm", 2), "A"),
    ({"ranh_gioi": 3}, "F"), (_tu(3, "Ra"), "C"), (_tu(3, "Nhưng"), "Dm"), (_tu(3, "Ví"), "Bb"), (_tu(3, "ánh", 2), "Gm9"),
    ({"ranh_gioi": 4}, "Dsus2"), (_tu(4, "Giống"), "Bbmaj7#11"), (_tu(4, "Muốn"), "Gmadd9"), (_tu(4, "nào"), "A7sus4"),
    ({"ranh_gioi": 5}, "Dm"), (_tu(5, "Chúng"), "F"), (_tu(5, "Bà"), "C"), (_tu(5, "Đo"), "Bb"),
    ({"ranh_gioi": 6}, "Bb"), (_tu(6, "Hubble"), "C"), (_tu(6, "Còn"), "Dm"), (_tu(6, "Nó"), "Gm9"), (_tu(6, "chỉnh"), "C"),
    ({"ranh_gioi": 7}, "Bbmaj7"), (_tu(7, "Mỗi"), "Fadd9"), (_tu(7, "Vậy"), "Gm9"), (_tu(7, "ngôi"), "Bb"),
    (_tu(7, "vũ"), "Fadd9"),
]
# (pad, arpeggio, sub) theo nội dung; K4 là câu hỏi "mờ vì yếu hay vì xa" -> chỉ pad
MAT_DO = {1: (0.85, 0.45, 0.7), 2: (1.0, 0.8, 0.9), 3: (0.9, 0.7, 0.7), 4: (0.8, 0.0, 0.8),
          5: (0.9, 0.75, 0.8), 6: (1.0, 1.0, 1.0), 7: (0.95, 0.7, 0.9)}

CUE = [
    {"t": 0.0, "am": "lib:hoi_hop/ambient_hits_ambient_01", "muc": -24, "ly_do": "mở video: cú chạm trầm mềm"},
    {"t": 4.51, "am": "count_up", "muc": -27, "ly_do": "bộ đếm 9.253.867 ngôi sao chạy trên hình"},
    dict(_tu(1, "10", lech=-0.05), am="lib:dung_sai/gem_sparkle_01", muc=-23, ly_do="'10 triệu ngôi sao'"),
    dict(_tu(2, "160", lech=-0.10), am="lib:hoi_hop/dramatic_camera_zoom_01", muc=-26, ly_do="'160.000 năm ánh sáng' -> zoom xa"),
    dict(_tu(3, "thật", cuoi=True), am="lib:riser_drop/cymbal_reversed_glassy_01", muc=-29, can="cuoi",
         ly_do="cymbal ngược dồn vào 'đổi độ sáng thật'"),
    dict(_tu(3, "tụt", lech=-0.05), am="downlifter", muc=-27, ly_do="'ánh sáng lại tụt xuống'"),
    {"khung": 4, "t": 6.49, "am": "click", "muc": -28, "ly_do": "bóng đèn bật (mốc hình)"},
    dict(_tu(4, "tư", cuoi=True, lech=0.02), am="glass_ping", muc=-27, ly_do="'một phần tư' -> chốt ý"),
    {"khung": 5, "t": 0.03, "am": "paper", "muc": -29, "ly_do": "năm 1912 -> giấy tờ (mốc hình)"},
    {"khung": 5, "t": 5.95, "am": "heartbeat", "muc": -26, "ly_do": "sao Cepheid phồng/co (khớp hình)"},
    {"khung": 5, "t": 7.38, "am": "heartbeat", "muc": -26, "ly_do": "sao Cepheid phồng/co"},
    {"khung": 5, "t": 8.97, "am": "heartbeat", "muc": -26, "ly_do": "sao Cepheid phồng/co"},
    dict(_tu(5, "cách", cuoi=True, lech=0.05), am="ding", muc=-27, ly_do="'...tính ra khoảng cách.' -> chốt"),
    dict(_tu(6, "tiên", lech=-0.04), am="lib:hoi_hop/cinematic_hit_bass_01", muc=-25,
         ly_do="Tiên Nữ là thiên hà khác: cú nhấn lớn nhất"),
    dict(_tu(6, "1%", cuoi=True, lech=0.02), am="glass_ping", muc=-26, ly_do="'sai số chỉ 1%'"),
    dict(_tu(7, "100", lech=-0.10), am="lib:chuyen_canh/woosh_01", muc=-27, ly_do="'rộng gấp 100 lần' -> mở rộng"),
    dict(_tu(7, "vũ", lech=-0.03), am="lib:hoi_hop/ambient_hits_ambient_01", muc=-24, ly_do="kết: khép vòng với mở đầu"),
]

AM_THANH = {
    "phien_ban": 2,
    "giong": "ban_B",
    "nhac": {"nguon": "tu_tao", "mood": {1: "kham_pha", 2: "kham_pha", 3: "kham_pha", 4: "bi_an", 5: "kham_pha",
                                         6: "hao_hung", 7: "kham_pha"},
             "bpm": 84, "hop_am": HOP_AM, "mat_do": MAT_DO, "muc_db": -1.5, "seed": 1912},
    "ambience": {"loai": "khong_gian", "muc_lufs": -44.0, "duck_db": -4.0},
    "sfx": {"cue": CUE,
            "chuyen_khung": {"muc": -26, "rieng": {2: {"muc": -25},
                                                  7: {"am": "lib:riser_drop/reverse_crash_wav_01", "muc": -27,
                                                      "can": "cuoi", "ly_do": "'đo ra xa hơn nữa' -> dồn vào K7"}}},
            "toi_da_10s": 4},
    "master": {"lufs": -14.0, "tran_db": -2.0},
    "khep_cuoi_s": 0.6,
}
