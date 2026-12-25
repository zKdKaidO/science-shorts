from pathlib import Path
from tools.moc_phu_de import cues_tu_moc
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8
from .captions import phu_de_theo_khung, co_phu_de

TEN = "Một túi cà phê nhấc nổi quả trứng sống bằng cách nào?"
KIEM_HINH = True  # Dự án viết tay dùng shot_plan.md. Worker có bước soát riêng.
CORE_MIN = (1, 0, 1)
CHU_DE = None  # Tùy shot plan, chọn từ core.bang_mau.CHU_DE hoặc dùng token của engine.
NEN = None  # gradient, luoi, hat, giay khi đã chọn CHU_DE
TU_DONG_AM = False

# Ghi t0/t1 hoạt hình ở đây nếu muốn chia cụm khác cách ngắt của kịch bản.
CHIA_CUM = {}
# Khung có DAN_CHU dùng hàng [neo, hiệu ứng, màu RGB, lời] theo visual-typography.
# Đặt D theo WAV + PAD, làm tròn lên theo frame. Các khung khác giữ CHIA_CUM.
DAN_CHU = {1: [['tc', 'word', 'FFBF6B', 'Mình phải chuyển|quả trứng sống này'],
     ['tc', 'word', 'FFBF6B', 'sang ô bên kia.'],
     ['tc', 'word', 'FFBF6B', 'Hai ngón tay bằng|sắt vừa kẹp vào,'],
     ['tc', 'word', 'FFBF6B', 'đã trượt khỏi vỏ trứng.'],
     ['tc', 'word', 'FFBF6B', 'Bóp mạnh thêm tí nữa,|chắc mình được ăn'],
     ['tc', 'word', 'FFBF6B', 'trứng ốp la luôn.'],
     ['tc', 'word', 'FFBF6B', 'Hay là tháo cả hai ngón ra?'],
     ['tc', 'word', 'FFBF6B', 'Mình sẽ thay chúng|bằng một quả bóng bay.'],
     ['tc', 'word', 'FFBF6B', 'Còn đây là thứ mình|sẽ đổ vào trong bóng.'],
     ['tc', 'word', 'FFBF6B', '*Cà phê xay.']],
 2: [['tl', 'word', 'FFBF6B', 'Mình luồn cái phễu|vào miệng bóng.'],
     ['tl', 'word', 'FFBF6B', 'Giờ nhìn xuyên qua|lớp cao su nhé.'],
     ['tl', 'word', 'FFBF6B', 'Mình đổ cà phê vào,|đến đây thì dừng.'],
     ['tl', 'word', 'FFBF6B', 'Sao lại chừa|một khoảng trống thế này?'],
     ['tl', 'word', 'FFBF6B', 'Thử nghiêng sang trái xem.'],
     ['tl', 'word', 'FFBF6B', 'Cà phê dồn hết về bên trái.'],
     ['tl', 'word', 'FFBF6B', 'Nghiêng sang phải,|nó lại chảy về bên phải.'],
     ['tl', 'word', 'FFBF6B', 'Lát nữa mình cần đám hạt này|*nhường chỗ'],
     ['tl', 'word', 'FFBF6B', 'cho quả trứng.']],
 3: [['tc', 'word', 'FFBF6B', 'Mình cần rút được không khí|ra khỏi quả bóng.'],
     ['tc', 'word', 'FFBF6B', 'Vậy thì cắm|một cái ống vào đây.'],
     ['tc', 'word', 'FFBF6B', 'Khoan, thế cà phê|cũng bị hút lên mất!'],
     ['tc', 'word', 'FFBF6B', 'Mình bịt đầu dưới của ống|bằng một miếng lưới mịn.'],
     ['tc', 'word', 'FFBF6B', 'Không khí đi qua được,|còn cà phê mắc lại.'],
     ['tc', 'word', 'FFBF6B', 'Giờ luồn đầu có|lưới vào miệng bóng.'],
     ['tc', 'word', 'FFBF6B', 'Siết một cái đai|ở ngoài cho thật kín.']],
 4: [['tl', 'word', 'FFBF6B', 'Đây là chỗ lúc nãy|mình tháo hai ngón tay ra.'],
     ['tl', 'word', 'FFBF6B', 'Mình bắt cái cổ ống vào đây.'],
     ['tl', 'word', 'FFBF6B', 'Thế là tay máy đi đâu,|quả bóng đi theo đấy.'],
     ['tl', 'word', 'FFBF6B', 'Đầu kia của ống|nối qua một cái van,'],
     ['tl', 'word', 'FFBF6B', 'rồi tới máy bơm hút khí.'],
     ['tl', 'word', 'FFBF6B', 'Gạt sang bên này,|cái van nối túi'],
     ['tl', 'word', 'FFBF6B', 'với không khí ngoài trời.'],
     ['tl', 'word', 'FFBF6B', 'Nhìn kỹ dưới đáy bóng nhé.'],
     ['tl', 'word', 'FFBF6B', 'Lớp cao su vẫn|*kín nguyên.'],
     ['tl', 'word', 'FFBF6B', 'Từ máy bơm xuống quả trứng,|chẳng có đường nào thông cả.']],
 5: [['tc', 'word', 'FFBF6B', 'Thử gắp nào.'],
     ['tc', 'word', 'FFBF6B', 'Mình hạ tay máy xuống.'],
     ['tc', 'word', 'FFBF6B', 'Đỉnh quả trứng đẩy|cà phê sang hai bên,'],
     ['tc', 'word', 'FFBF6B', 'tạo ra một cái hõm vừa khít.'],
     ['tc', 'word', 'FFBF6B', 'Nhấc lên thì sao?'],
     ['tc', 'word', 'FFBF6B', 'Cái hõm biến mất.'],
     ['tc', 'word', 'FFBF6B', 'Trứng vẫn nằm dưới khay.'],
     ['tc', 'word', 'FFBF6B', 'À, mình quên bật bơm.'],
     ['tc', 'word', 'FFBF6B', 'Lần này mình hút khí trước.'],
     ['tc', 'word', 'FFBF6B', 'Túi cà phê cứng ngắc,|y như gói'],
     ['tc', 'word', 'FFBF6B', 'cà phê hút chân không.'],
     ['tc', 'word', 'FFBF6B', 'Hạ xuống, nó|*chỉ chạm được'],
     ['tc', 'word', 'FFBF6B', 'mỗi đỉnh quả trứng.']],
 6: [['tl', 'word', 'FFBF6B', 'Mình làm ngược lại nhé.'],
     ['tl', 'word', 'FFBF6B', 'Mở van cho không khí vào,|túi lại mềm.'],
     ['tl', 'word', 'FFBF6B', 'Hạ xuống cho túi|ôm quả trứng trước.'],
     ['tl', 'word', 'FFBF6B', 'Giữ nguyên ở đây.'],
     ['tl', 'word', 'FFBF6B', '*Bây giờ mới hút.'],
     ['tl', 'word', 'FFBF6B', 'Những chấm xanh là|không khí đang đi qua lưới,'],
     ['tl', 'word', 'FFBF6B', 'chạy lên ống.'],
     ['tl', 'word', 'FFBF6B', 'Áp suất trong túi giảm.'],
     ['tl', 'word', 'FFBF6B', 'Không khí bên ngoài ép|lớp cao su vào đám hạt.'],
     ['tl', 'word', 'FFBF6B', 'Chúng bị ép sát nhau, khó|mà trượt qua nhau được nữa.']],
 7: [['tc', 'word', 'FFBF6B', 'Lúc nãy mình làm|cứng một cái túi tròn.'],
     ['tc', 'word', 'FFBF6B', 'Còn lần này, mình làm cứng|*cái khuôn'],
     ['tc', 'word', 'FFBF6B', 'vừa đúc theo quả trứng.'],
     ['tc', 'word', 'FFBF6B', 'Nhìn hai mép màu cam này.'],
     ['tc', 'word', 'FFBF6B', 'Chúng ép sát vào vỏ.'],
     ['tc', 'word', 'FFBF6B', 'Khi trứng có xu hướng|trượt xuống, ma sát ở hai'],
     ['tc', 'word', 'FFBF6B', 'bên giúp giữ nó lại.'],
     ['tc', 'word', 'FFBF6B', 'Nếu mép túi ôm đủ kín,|chênh lệch áp suất ở chỗ tiếp'],
     ['tc', 'word', 'FFBF6B', 'xúc còn giúp giữ trứng nữa.'],
     ['tc', 'word', 'FFBF6B', 'Thử nhấc lên nào.'],
     ['tc', 'word', 'FFBF6B', 'Thấy khoảng sáng dưới|đáy quả trứng chưa?'],
     ['tc', 'word', 'FFBF6B', 'Rồi, đưa nó sang ô bên kia.']],
 8: [['tl', 'word', 'FFBF6B', 'Đặt trứng xuống đã.'],
     ['tl', 'word', 'FFBF6B', 'Giờ muốn mở bàn tay này|thì mở cái gì?'],
     ['tl', 'word', 'FFBF6B', '*Mở van.'],
     ['tl', 'word', 'FFBF6B', 'Mình ngắt đường tới máy bơm,|cho không khí'],
     ['tl', 'word', 'FFBF6B', 'bên ngoài trở vào túi.'],
     ['tl', 'word', 'FFBF6B', 'Cà phê lại xê dịch được.'],
     ['tl', 'word', 'FFBF6B', 'Nhấc tay lên, quả trứng|nằm yên trong ô mới.'],
     ['tl', 'word', 'FFBF6B', 'Các nhà nghiên cứu|đã gắp được cả'],
     ['tl', 'word', 'FFBF6B', 'trứng sống bằng cách này.'],
     ['tl', 'word', 'FFBF6B', 'Bí quyết là|để túi mềm lúc ôm,'],
     ['tl', 'word', 'FFBF6B', 'rồi mới làm nó cứng lúc nhấc.']]}
GIU_CUM = {1: ['quả bóng bay', 'quả trứng', 'trứng sống', 'hai ngón', 'cà phê'], 2: ['quả trứng', 'lớp cao su', 'miệng bóng', 'đám hạt', 'bên phải', 'bên trái', 'cái phễu', 'khoảng trống', 'cà phê'], 3: ['miệng bóng', 'đầu dưới', 'miếng lưới', 'cà phê'], 4: ['quả trứng', 'máy bơm', 'tay máy', 'lớp cao su', 'cổ ống', 'cái van', 'hai ngón'], 5: ['quả trứng', 'tay máy', 'hút chân không', 'cà phê'], 6: ['quả trứng', 'lớp cao su', 'đám hạt', 'bên ngoài', 'áp suất'], 7: ['quả trứng', 'chênh lệch', 'áp suất'], 8: ['quả trứng', 'trứng sống', 'máy bơm', 'bên ngoài', 'đường tới', 'cà phê']}
CANH = [
    (1, "Tháo hai ngón kẹp", khung1, 18.850000000, False, False),
    (2, "Làm chiếc túi mềm", khung2, 19.533333333, False, False),
    (3, "Lắp ống và lưới", khung3, 18.600000000, False, False),
    (4, "Từ bóng bay thành đầu gắp", khung4, 22.583333333, False, False),
    (5, "Thiếu một bước", khung5, 19.983333333, False, False),
    (6, "Ôm trước rồi mới hút", khung6, 20.650000000, False, False),
    (7, "Giữ khuôn", khung7, 24.716666667, False, False),
    (8, "Mở bàn tay bằng van", khung8, 20.683333333, False, False),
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
CUE_AM = []
CHUYEN_KHUNG = None
AM_THANH = {
    "phien_ban": 2, "giong": dict(preset="ban_B",loc_click=True), "xuat_stem": True,
    "nhac": NHAC if NHAC is not None else (dict(mood=MOOD, duck_db=-12) if MOOD else None),
    "ambience": AMBIENCE,
    "sfx": dict(cue=CUE_AM, chuyen_khung=CHUYEN_KHUNG, duck_db=-3),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}

