from pathlib import Path
from tools.moc_phu_de import cues_tu_moc
from .captions import phu_de_theo_khung, co_phu_de, dat_chu
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8

TEN = 'Nồi cơm sôi từ lâu, sao bây giờ mới nhảy nút?'
KIEM_HINH = True  # Dự án viết tay dùng shot_plan.md. Worker có bước soát riêng.
CORE_MIN = (1, 0, 1)
CHU_DE = None
NEN = None
TU_DONG_AM = False

CHIA_CUM = {}
# Hàng: neo l/c/r (kèm @cao độ tâm nếu khác mặc định) rồi các dòng. * là từ nhấn.
MAU = 'FFC46B'
CHU = {1: ['l|Sáng nay nhà có|một người ăn.',
     'r|Chiều nay có thêm|năm người.',
     'c|Mình vẫn dùng cái nồi này,',
     'c|vẫn gạt đúng|một cái nút xuống.',
     'c|Chẳng ai nói với nồi|là hôm nay nấu mấy bát gạo.',
     'c|Vậy mà lát nữa,|*nó sẽ tự bật lên.',
     'c|Thử làm cho mình một cái nút|biết chọn đúng lúc như thế nhé.'],
 2: ['l|Cách dễ nhất là|gắn một cái đồng hồ.',
     'l|Nấu thử một mẻ, thấy ngon|thì ghi lại số phút.',
     'c|Lần sau cứ thế mà ngắt.',
     'r|Nhưng lần sau mình|đổ nhiều nước hơn,',
     'r|nước lại lạnh hơn.',
     'c|Vẫn cái mâm nhiệt ấy,',
     'c|riêng chuyện đun cho nước sôi|đã mất thêm một lúc.',
     'c|Đồng hồ vẫn|cứ đếm như cũ.'],
 3: ['c|Bỏ đồng hồ đi.',
     'l|Mình áp một đầu đo nhiệt độ|vào đáy nồi.',
     'l|Khi nước vừa sôi,|cho nút nhảy lên.',
     'c|Thử mở nắp xem nào.',
     'c|Ơ, gạo vẫn còn|*ngập nước.',
     'c|Nếu phải đợi thêm,|thì thêm bao lâu?',
     'l|Nhìn cái đầu đo này nhé.',
     'c|Có một đoạn nó|gần như đứng im,',
     'c|dù mâm nhiệt|vẫn đang nóng.'],
 4: ['l|Trong lúc sôi, một phần nước|chui vào hạt gạo,',
     'l|làm hạt gạo nở ra.',
     'l|Một phần khác|đi lên thành hơi.',
     'c|Để biến nước thành hơi|cũng cần rất nhiều năng lượng.',
     'c|Chừng nào quanh đáy|vẫn còn nước lỏng đang sôi,',
     'c|nhiệt độ ở đó|khó tăng nhanh.',
     'c|Giờ nhìn xuống khe giữa|mấy hạt gạo dưới cùng.'],
 5: ['l|Nước tự do ở đây|đã gần cạn.',
     'l|Mâm nhiệt vẫn truyền nhiệt,',
     'l|nhưng giờ đáy nồi|nóng lên nhanh hơn hẳn.',
     'c|Đúng cái khúc ngoặt này|là dấu hiệu mình cần.',
     'c|Chỉ còn một việc.',
     'c|Làm thế nào để một miếng|kim loại nóng lên ở dưới đáy',
     'c|có thể đẩy được cái nút|tận phía ngoài kia?'],
 6: ['l|Mình nối nút|với một cái cần.',
     'l|Gắn lò xo để cứ thả tay|là nút bật lên.',
     'c|Muốn giữ nút ở dưới,|mình dùng một viên nam châm.',
     'c|Khi bạn ấn nút,|nam châm áp sát',
     'c|vào một miếng|vật liệu đặc biệt',
     'c|tì ngay dưới đáy nồi.',
     'c|Lúc còn nguội, hai bên|hút nhau đủ mạnh',
     'c|để giữ được lò xo.'],
 7: ['c|Cho nồi nóng dần lên.',
     'c|Nước sôi rồi,|nam châm vẫn giữ.',
     'c|Đợi đến khi nước tự do|sát đáy gần cạn,',
     'c|nhiệt độ đáy vượt qua|một ngưỡng đã chọn.',
     'c|Lúc này, chính miếng|vật liệu kia',
     'c|bị nam châm|hút yếu hẳn đi.',
     'c|Lò xo thắng.|*Tạch!',
     'c|Cần bật về,|ngắt đường cấp điện',
     'c|cho chế độ nấu mạnh.'],
 8: ['c|Quay lại hai bữa cơm nhé.',
     'c|Nồi ít và nồi nhiều|có thể bật nút',
     'c|ở hai thời điểm khác nhau.',
     'c|Giờ bạn cũng đoán được|vì sao lỡ cho quá ít nước,',
     'c|nồi vẫn nhảy|dù cơm còn sượng.',
     'c|Cái nồi cơ này có|một cách rất khéo',
     'c|để biết chuyện gì|đang xảy ra ở đáy.',
     'c|Còn cho bao nhiêu nước|thì nó vẫn trông vào mình.']}
DAN_CHU = dat_chu(CHU, MAU)
GIU_CUM = {1: ['cái nút', 'bát gạo'],
 2: ['đồng hồ', 'mâm nhiệt'],
 3: ['đầu đo', 'ngập nước'],
 4: ['hạt gạo', 'nước lỏng'],
 5: ['đáy nồi', 'khúc ngoặt'],
 6: ['lò xo', 'nam châm'],
 7: ['nam châm', 'lò xo'],
 8: ['hai thời điểm', 'cơm còn sượng']}
CANH = [
    (1, "Nồi cơm biết đếm", khung1, 16.233333333, False, False),
    (2, "Báo thức quá sớm", khung2, 17.050000000, False, False),
    (3, "Vừa thấy sôi", khung3, 16.016666667, False, False),
    (4, "Nước đi đâu", khung4, 17.483333333, False, False),
    (5, "Khúc ngoặt ở đáy", khung5, 16.166666667, False, False),
    (6, "Trò kéo co", khung6, 16.950000000, False, False),
    (7, "Ai nhả tay", khung7, 17.350000000, False, False),
    (8, "Hai bữa cơm", khung8, 18.133333333, False, False),
]
GOC = Path(__file__).parent
CUM = phu_de_theo_khung(GOC, CANH, CHIA_CUM)
if DAN_CHU:
    # Whole-scene validation spans are superseded by the actual cards below.
    CHIA_CUM = {k: v for k, v in CHIA_CUM.items() if k not in DAN_CHU}
    from core.chu_dong import bind, layout
    from tools import loi_doc
    marks = loi_doc.nhip_chu(GOC / "voice")
    cards = {}
    for k, _, _, D, *_ in CANH:
        if k in DAN_CHU:
            words = " ".join(text for text, _, _ in CUM[k])
            cards[k] = layout(words, DAN_CHU[k], D, marks.get(f"{k:02d}", ()), keep=GIU_CUM.get(k, ()))
            CUM[k] = [(card.text, card.start, card.end) for card in cards[k]]
    if set(cards) != set(DAN_CHU):
        raise ValueError("DAN_CHU có số khung ngoài CANH")
# Mốc trong cards đã theo thời gian thực. Chỉ ánh xạ phần còn lại.
legacy = {k: v for k, v in CUM.items() if k not in DAN_CHU}
CUES = cues_tu_moc(GOC / "voice", legacy) if legacy else {}
KHUNG = [(k, ten, bind(fn, cards[k]) if k in DAN_CHU else co_phu_de(fn, CUM[k]), D, vao, ra)
         for k, ten, fn, D, vao, ra in CANH]

# Điền sau khi lập kế hoạch. Sau alignment, kiểm từng mốc theo giây thực.
MOOD = None
NHAC = None  # Ghi đè bằng dict(nguon="thu_vien", file=..., neu_thieu="loi") nếu có quyền.
AMBIENCE = None
CUE_AM = [{'khung': 3, 't': 4.62, 'am': 'mau:tach.wav', 'muc': -27, 'ly_do': 'Nút bật thử khi nước vừa sôi.'},
 {'khung': 4, 't': 0.2, 'am': 'mau:soi.wav', 'muc': -33, 'ly_do': 'Nước đang sôi quanh hạt gạo.'},
 {'khung': 7, 't': 13.2, 'am': 'mau:tach.wav', 'muc': -24, 'ly_do': 'Lò xo tách nam châm, cần bật về.'}]
CHUYEN_KHUNG = None
AM_THANH = {
    "phien_ban": 2, "giong": dict(preset="ban_B", loc_click=True), "xuat_stem": True,
    "nhac": NHAC if NHAC is not None else (dict(mood=MOOD, duck_db=-12) if MOOD else None),
    "ambience": AMBIENCE,
    "sfx": dict(cue=CUE_AM, chuyen_khung=CHUYEN_KHUNG, duck_db=-3),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
