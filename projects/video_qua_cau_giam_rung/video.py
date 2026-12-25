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

TEN = 'Treo một quả nặng cho nó lắc, sao cả tòa nhà lại bớt lắc?'
KIEM_HINH = True  # Dự án viết tay dùng shot_plan.md. Worker có bước soát riêng.
CORE_MIN = (1, 0, 1)
CHU_DE = None
NEN = None
TU_DONG_AM = False

CHIA_CUM = {}
# Hàng: neo l/c/r (kèm @cao độ tâm nếu khác mặc định) rồi các dòng. * là từ nhấn.
MAU = 'FFD35C'
CHU = {1: ['c|Mình đặt một chấm đèn đỏ|lên nóc tòa tháp này.',
     'c|Bên dưới, mình chỉ đẩy|cái đế qua lại',
     'c|một chút thôi.',
     'c|Nhìn lên mái kìa.',
     'c|Chấm đỏ cứ quét|từ bên này sang bên kia.',
     'c|Bây giờ mình có|một quả nặng.',
     'c|Muốn mái bớt lắc, bạn sẽ|bắt vít nó thật chặt,',
     'c|hay treo|cho nó đung đưa?'],
 2: ['c|Trước khi lắp, mình kéo nhẹ|ngọn tháp sang bên',
     'c|rồi buông tay.',
     'c|Đếm xem bao lâu|nó lại quay về phía này.',
     'c|Đấy là|*nhịp lắc tự nhiên của nó.',
     'c|Bây giờ đẩy cái đế|cho khớp với nhịp ấy.',
     'c|Giống như đẩy xích đu,|mỗi lần chỉ thêm',
     'c|một chút thôi,',
     'c|vậy mà sau vài lượt,|chấm đỏ đi xa hẳn.'],
 3: ['c|Mình bắt chặt quả nặng|vào sàn trên cùng.',
     'c|Đẩy lại như cũ.',
     'c|À, có vẻ khá hơn rồi.',
     'c|Nhưng thử đổi nhịp|chậm đi một chút xem.',
     'c|Chấm đỏ lại có thể|quét một đoạn dài.',
     'c|Thêm cân nặng làm cái tháp|đổi nhịp riêng.',
     'c|Mình vừa dời cái nhịp|gây rắc rối',
     'c|sang chỗ khác.',
     'c|Thử tháo|mấy con vít ra nào.'],
 4: ['c|Vẫn quả nặng đó,|mình treo lên bằng dây.',
     'c|Khi mái tháp|bất ngờ chạy sang phải,',
     'c|quả nặng|chưa kịp chạy theo.',
     'c|Dây treo nghiêng đi.',
     'c|Bây giờ bạn nhìn vào|đầu trên của sợi dây,',
     'c|ngay chỗ buộc|vào tháp ấy.',
     'c|Quả nặng đang kéo|chỗ đó về bên trái.',
     'c|Mình vừa có thêm|*một lực kéo ngược lại.'],
 5: ['c|Nhưng lát nữa quả nặng|cũng đu sang phải.',
     'c|Nếu nó kéo sai lúc|thì sao?',
     'c|Mình thử thay|chiều dài dây.',
     'c|Dây ngắn,|quả nặng đu nhanh.',
     'c|Thả dây dài hơn,|nó đu chậm lại.',
     'c|Mình chỉnh cho nhịp riêng|của quả nặng',
     'c|gần với nhịp lắc đang|làm khổ cái tháp.',
     'c|Bây giờ hãy theo dõi|cùng lúc hai chấm này.'],
 6: ['c|Chấm đỏ trên mái|bớt đi xa,',
     'c|còn quả nặng lại đu|rất rõ so với sàn.',
     'c|Mình tận dụng chính|khoảng di chuyển ấy.',
     'c|Nối giữa quả nặng và sàn|một ống có dầu.',
     'c|Mỗi lần hai bên|xê dịch so với nhau,',
     'c|một cái pít tông ép dầu|đi qua khe hẹp.',
     'c|Dầu cản chuyển động,',
     'c|biến một phần năng lượng|dao động thành nhiệt.'],
 7: ['c|Đặt ba lần thử|cạnh nhau nhé.',
     'c|Cùng một nhịp đẩy,|đế đi xa như nhau,',
     'c|chờ cho chuyển động ổn định',
     'c|rồi mới so|hai đầu vệt đỏ.',
     'c|Ở nhịp mình vừa chỉnh,',
     'c|quả nặng được phép đung đưa|lại giúp mái lắc ít hơn.',
     'c|Đổi sang nhịp khác,|mức chênh có thể nhỏ đi.',
     'c|Thế ngoài đời, quả nặng|này to cỡ nào?'],
 8: ['c|Trong tòa tháp|một trăm lẻ một tầng',
     'c|ở Đài Bắc,',
     'c|người ta treo hẳn|một quả cầu thép màu vàng,',
     'c|nặng|*sáu trăm sáu mươi tấn.',
     'c|Bên dưới là|những bộ cản dùng dầu.',
     'c|Hôm nào gió lớn,|khách tham quan',
     'c|có thể thấy|quả cầu đang đu.',
     'c|Điều thú vị là người ta|cho nó lắc nhiều như thế,',
     'c|để những người|đứng quanh nó',
     'c|đỡ cảm thấy|mình đang lắc.']}
DAN_CHU = dat_chu(CHU, MAU)
GIU_CUM = {1: ['chấm đèn đỏ', 'cái đế'],
 2: ['ngọn tháp', 'xích đu'],
 3: ['quả nặng', 'cái tháp'],
 4: ['quả nặng', 'sợi dây'],
 5: ['quả nặng', 'chiều dài dây'],
 6: ['ống có dầu', 'pít tông'],
 7: ['vệt đỏ', 'quả nặng'],
 8: ['quả cầu', 'bộ cản']}
CANH = [
    (1, "Chấm son trên mái", khung1, 16.750000000, False, False),
    (2, "Nhịp của tháp", khung2, 17.450000000, False, False),
    (3, "Bắt vít", khung3, 18.016666667, False, False),
    (4, "Treo cùng quả nặng", khung4, 17.350000000, False, False),
    (5, "Kéo đúng lúc", khung5, 18.366666667, False, False),
    (6, "Năng lượng đi đâu", khung6, 18.933333333, False, False),
    (7, "Cùng một phép thử", khung7, 18.116666667, False, False),
    (8, "Quả cầu vàng", khung8, 20.783333333, False, False),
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
CUE_AM = [{'khung': 3, 't': 16.4, 'am': 'mau:oc.wav', 'muc': -27, 'ly_do': 'Hai con vít xoay ra khỏi bệ.'},
 {'khung': 8, 't': 10.6, 'am': 'mau:gio.wav', 'muc': -30, 'ly_do': 'Gió bắt đầu thổi qua tháp.'}]
CHUYEN_KHUNG = None
AM_THANH = {
    "phien_ban": 2, "giong": dict(preset="ban_B", loc_click=True), "xuat_stem": True,
    "nhac": NHAC if NHAC is not None else (dict(mood=MOOD, duck_db=-12) if MOOD else None),
    "ambience": AMBIENCE,
    "sfx": dict(cue=CUE_AM, chuyen_khung=CHUYEN_KHUNG, duck_db=-3),
    "master": dict(lufs=-14., tran_db=-2.6), "khep_cuoi_s": .6,
}
