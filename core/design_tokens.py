"""DESIGN TOKENS — một chỗ duy nhất quy định chữ, màu, lề, lưới cho mọi video.

Muốn đổi phong cách cả video: sửa file này, không sửa từng cảnh.
Đơn vị: pixel của khung dọc 1080×1920 (GPU tự vẽ gấp RS lần rồi thu nhỏ, nên chữ luôn sắc nét).
"""

from .engine import F_B, F_MONO, F_SB, F_UI, H, W

# ---------------------------------------------------------------- lề an toàn 9:16
# TikTok/Reels/Shorts che phần trên (tên kênh, tab) và phần dưới (mô tả, nút bấm, phụ đề).
SAFE_L = 84
SAFE_R = W - 84
SAFE_T = 230
SAFE_B = H - 430
CX = W / 2
COL = (SAFE_R - SAFE_L) / 12          # lưới 12 cột
GAP = 24                              # khoảng cách chuẩn giữa các khối

# Ba "dải" bố cục cố định -> mọi cảnh đặt chữ ở cùng chỗ, mắt người xem không phải đi tìm
ZONE_TOP = SAFE_T + 70                # tiêu đề cảnh
ZONE_SUB = SAFE_T + 160               # dòng phụ dưới tiêu đề
ZONE_LOW = SAFE_B - 40                # chú thích / công thức phía dưới

# ---------------------------------------------------------------- thang chữ (font, cỡ, khoảng dòng)
TYPE = {
    "display": (F_B, 104, 1.05),      # một ý lớn duy nhất của cảnh
    "h1": (F_B, 68, 1.10),            # tiêu đề cảnh
    "h2": (F_SB, 48, 1.18),           # dòng phụ
    "body": (F_UI, 40, 1.30),         # câu ngắn
    "label": (F_SB, 34, 1.20),        # nhãn gắn vật thể
    "caption": (F_UI, 28, 1.30),      # ghi chú nhỏ
    "eq": (F_SB, 60, 1.15),           # công thức
    "number": (F_B, 88, 1.00),        # số liệu nổi bật
    "mono": (F_MONO, 40, 1.20),
}

# ---------------------------------------------------------------- màu (tối giản, khoa học)
INK = (242, 244, 248)                 # chữ chính
MUTED = (158, 167, 190)               # chữ phụ
FAINT = (105, 114, 140)               # đơn vị, chú thích rất nhỏ
ACCENT = (255, 190, 105)              # nhấn mạnh (hổ phách)
COOL = (128, 200, 255)                # thông tin trung tính (xanh lạnh)
GOOD = (130, 222, 168)                # "bền hơn", kết quả đúng
WARN = (255, 128, 112)                # mất mát, hụt, cảnh báo
PROTON_T = (240, 150, 95)
NEUTRON_T = (120, 178, 230)

# màu 3D (0..1, cho phép > 1 để phát sáng nhẹ qua bloom)
C_PROTON = (0.93, 0.50, 0.30)
C_NEUTRON = (0.36, 0.62, 0.88)
C_ENERGY = (1.25, 0.85, 0.40)
C_LINE = (0.55, 0.62, 0.80)

# ---------------------------------------------------------------- nhịp chuyển động (giây)
STAGGER = 0.07                        # độ lệch giữa các từ
LINE_STAGGER = 0.16                   # độ lệch giữa các dòng
ENTER = 0.55                          # thời gian chữ trượt ra khỏi mặt nạ
EXIT = 0.38                           # thời gian chữ rời khung
XFADE = 0.6                           # hoà tan giữa hai khung

# ---------------------------------------------------------------- hậu kỳ
GRAIN = 0.015          # hạt phim (tuyến tính, ~1-2/255 độ lệch chuẩn); 0 = tắt. video.py có thể đặt GRAIN riêng
# Hạt + dither đổi mỗi khung trong MP4? Đo 15/12/2026 (h264_nvenc CQ 18): đổi mỗi khung đẩy bitrate ~7 lần (≈42 Mbit/s);
# mẫu cố định giữ được gradient (dải ≤ 6 px) với bitrate ~1,6-2,4 lần. Ảnh PNG (frame) luôn đổi theo khung.
HAT_DONG = False

# ---------------------------------------------------------------- âm thanh (am_thanh.py, pipeline.py)
SFX_GAIN = 0.55        # âm lượng chung của hiệu ứng (0 = tắt)
PAD_GAIN = 0.05        # nền trầm rất nhỏ suốt video (0 = tắt)
DUCK = 0.6             # khi đang có giọng, SFX + nền giảm 60%
SFX_LEAD = 0.04        # tiếng phát sớm hơn hình 0,04 s (não thấy khớp nhất)
# âm lượng riêng từng loại; đặt None để tắt hẳn loại đó
SFX_LEVEL = {
    "pop": 0.55, "tick": 0.35, "whoosh": 0.6, "riser": 0.55, "impact": 0.9, "sub_drop": 0.8,
    "ding": 0.6, "shimmer": 0.45, "suck": 0.55, "zap": 0.45, "heartbeat": 0.9,
    # 35 âm mới (core 1.0.1): âm nền kéo dài rất nhỏ, âm nhấn vừa, âm giao diện nhỏ
    "drone": 0.10, "lab_ambience": 0.12, "electric_hum": 0.12,
    "gong": 0.55, "thud": 0.75, "stamp": 0.6, "punch": 0.6, "glass_ping": 0.45,
    "swish": 0.45, "whoosh_rev": 0.5, "downlifter": 0.45, "tape_stop": 0.5, "swoop": 0.5,
    "click": 0.35, "blip": 0.35, "typewriter": 0.35, "paper": 0.4, "scribble": 0.35, "card_flip": 0.4,
    "glitch": 0.4, "success": 0.5, "error_buzz": 0.4, "question": 0.45, "reveal": 0.5,
    "geiger": 0.35, "laser": 0.4, "sparkle": 0.4, "bubble": 0.4, "sonar": 0.4, "monitor_beep": 0.3,
    "crackle": 0.4, "warp": 0.45, "clock_tick": 0.35, "countdown_beep": 0.35, "count_up": 0.35,
    "lib": 0.5,        # mọi âm thật "lib:..."/"lib?:..." (thư viện chuẩn -14 LUFS); chỉnh riêng: (t, "lib:...", {"db": -3})
}


# ---------------------------------------------------------------- chủ đề màu (đợt 3, core/bang_mau.py)
# video.py đặt CHU_DE = "tin_tuc" (8 chủ đề trong bang_mau.CHU_DE); không đặt = bảng cũ ở trên, video cũ không đổi.
# NEN = "gradient" | "luoi" | "hat" | "giay": nền có chiều sâu tự vẽ mỗi khung (chỉ khi có CHU_DE); None = nền cũ.
CHU_DE = None
NEN = None
ANH_SANG = None        # bộ đèn mặc định của video (core/anh_sang.py BO_DEN), video.py đặt ANH_SANG = "studio"…
_GOC = dict(INK=INK, MUTED=MUTED, FAINT=FAINT, ACCENT=ACCENT, COOL=COOL, GOOD=GOOD, WARN=WARN)
_THEO_CHU_DE = dict(INK="chu", MUTED="chu_phu", FAINT="mo", ACCENT="nhan_chinh", COOL="nhan_phu", GOOD="tot", WARN="xau")


def ap_dung_chu_de(ten, nen=None):
    """Đổi màu token theo chủ đề (None = trả về bảng cũ) và xoá cache ảnh thẻ chữ để thẻ vẽ lại đúng màu.
    Code đọc `design_tokens.INK` lúc chạy sẽ thấy màu mới; tên đã `from ... import INK` trước đó giữ màu cũ,
    nên video mới lấy màu bằng `bang_mau.mau("chu")`."""
    global CHU_DE, NEN
    from . import bang_mau, the_chu, typography
    bang_mau.dat(ten)
    CHU_DE, NEN = ten, (nen if ten else None)
    g = globals()
    for k, v in _GOC.items():
        g[k] = tuple(bang_mau.mau(_THEO_CHU_DE[k])) if ten else v
    for mod in (the_chu, typography):
        for f in vars(mod).values():
            if hasattr(f, "cache_clear"):
                f.cache_clear()
