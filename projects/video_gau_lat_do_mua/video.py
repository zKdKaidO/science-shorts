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

TEN = 'Cứ đầy là tự đổ, làm sao máy vẫn đo được cả trận mưa?'
KIEM_HINH = True  # Dự án viết tay dùng shot_plan.md. Worker có bước soát riêng.
CORE_MIN = (1, 0, 1)
CHU_DE = None
NEN = None
TU_DONG_AM = False

CHIA_CUM = {}
# Hàng: neo l/c/r (kèm @cao độ tâm nếu khác mặc định) rồi các dòng. * là từ nhấn.
MAU = 'FFC94D'
CHU = {1: ['c|Mưa cả đêm.',
     'c|Sáng ra, mình chạy tới|cái máy đo mưa,',
     'c|mở nắp xem hứng được|bao nhiêu nước.',
     'c|Ủa, nước chảy hết|xuống đất rồi.',
     'c|Thế mà máy vẫn ghi được|đêm qua mưa bao nhiêu.',
     'c|Thử làm lại|cái máy này nhé.',
     'c|Bắt đầu bằng một cái phễu|và một cái cốc thật nhỏ.'],
 2: ['c|Đầu tiên, tại sao người ta|lại đo mưa bằng mi li mét?',
     'c|Mình đặt hai cái phễu|cạnh nhau.',
     'r|Phễu có miệng rộng|gấp đôi về diện tích',
     'r|thì hứng được khoảng|*gấp đôi nước.',
     'c|Bây giờ đổ nước của mỗi phễu|ra một cái khay phẳng,',
     'c|rộng đúng bằng|miệng phễu đó.',
     'c|Nhìn ngang xem.',
     'c|Hai lớp nước cao|gần như nhau.'],
 3: ['l|Mình chọn|một cái phễu thôi.',
     'l|Chỉnh sao cho mỗi lần|cốc hứng tới vạch,',
     'l|lượng nước đó đủ phủ lên|diện tích miệng phễu',
     'l|một lớp dày|*không phẩy hai mi li mét.',
     'l|Rồi, đến vạch rồi.',
     'r|Ghi một lần.',
     'c|Khoan, mưa vẫn rơi|mà cốc bắt đầu tràn.',
     'c|Ai sẽ đứng đây suốt đêm|để đổ nước đi?'],
 4: ['l|Mình gắn cốc lên một cái trục,|lệch sang một bên,',
     'l|rồi biến nó thành|cái gàu nhỏ.',
     'l|Khi đủ nước, sức nặng bên này|làm cả gàu lật xuống.',
     'l|Nước đổ ra ngoài.',
     'c|Được rồi, chẳng cần|ai đổ hộ nữa.',
     'c|Nhưng bạn nhìn|cái giọt đang lơ lửng',
     'c|ngay trên miệng phễu ấy.',
     'c|Bây giờ nó rơi vào đâu?'],
 5: ['r|Mình nối thêm một cái gàu|giống hệt vào phía bên kia.',
     'c|Thế là có một chiếc bập bênh.|Gàu vàng vừa cúi xuống|đổ nước',
     'r|thì gàu xanh đã ngẩng lên,|nằm ngay dưới vòi.',
     'r|Giọt ban nãy|lọt vào gàu xanh.',
     'c|Đến lượt bên xanh đầy,|bên vàng lại trở về.',
     'c|Cứ thế, hai đứa|thay phiên nhau trực đêm.'],
 6: ['c|Sáng ra, cả hai bên|đều gần trống.',
     'c|Mình vẫn chưa biết chúng|vừa đổi chỗ bao nhiêu lần.',
     'l|Thêm một viên nam châm nhỏ|vào tay đòn.',
     'c|Ngay giữa đường nó đi qua,|đặt một công tắc',
     'c|có hai lá kim loại mảnh.',
     'c|Mỗi lượt nam châm lướt qua,|hai lá chạm nhau',
     'c|trong chốc lát.',
     'c|Mình nối công tắc|với bộ đếm.'],
 7: ['c|Đếm cùng mình thử nhé.',
     'c|*Một, hai, ba, bốn, năm.',
     'c|Mỗi lần là|không phẩy hai mi li mét.|Năm lần vừa tròn',
     'c|*một mi li mét mưa.',
     'c|Giờ cho thêm ba giọt nữa.',
     'c|Con số chẳng nhúc nhích.',
     'c|Ba giọt ấy|có bị mất không?',
     'l|Nhìn vào|lòng gàu vàng kìa.',
     'l|Chúng vẫn ở đó,|chỉ chưa đủ làm gàu lật.'],
 8: ['c|Nếu mưa quá to,|lúc hai gàu đổi chỗ',
     'c|vẫn có thể hụt nước.',
     'c|Còn có một chuyện|cái máy này kể được rất hay.',
     'c|Cùng năm lần lật,|dồn trong một phút',
     'c|hay rải suốt cả giờ,',
     'c|bạn thấy trận nào|mưa gấp hơn?',
     'c|Hóa ra nước đã chảy đi hết,',
     'c|mà nhìn khoảng cách|giữa những lần lật,',
     'c|mình vẫn nghe được|nhịp mưa đêm qua.']}
DAN_CHU = dat_chu(CHU, MAU)
GIU_CUM = {1: ['máy đo mưa', 'cái phễu'],
 2: ['mi li mét', 'khay phẳng'],
 3: ['tới vạch', 'mi li mét'],
 4: ['cái trục', 'miệng phễu'],
 5: ['Gàu vàng', 'gàu xanh', 'bập bênh'],
 6: ['nam châm', 'công tắc', 'bộ đếm'],
 7: ['Năm lần', 'ba giọt', 'gàu vàng'],
 8: ['năm lần lật', 'một phút', 'nhịp mưa']}
CANH = [
    (1, "Cơn mưa đi đâu", khung1, 15.583333333, False, False),
    (2, "Miệng phễu", khung2, 18.483333333, False, False),
    (3, "Cốc tràn", khung3, 17.033333333, False, False),
    (4, "Chiếc bập bênh", khung4, 17.466666667, False, False),
    (5, "Hai bên đổi việc", khung5, 17.816666667, False, False),
    (6, "Ai đếm hộ", khung6, 18.016666667, False, False),
    (7, "Đếm cùng nhau", khung7, 16.933333333, False, False),
    (8, "Dấu vết còn lại", khung8, 18.450000000, False, False),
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
CUE_AM = [{'khung': 1, 't': 0.0, 'am': 'mau:mua.wav', 'muc': -31, 'ly_do': 'Mưa đêm rồi tạnh dần khi trời sáng.'},
 {'khung': 4, 't': 7.6, 'am': 'mau:lat.wav', 'muc': -26, 'ly_do': 'Gàu vàng lật, nước đổ.'},
 {'khung': 8, 't': 0.0, 'am': 'mau:mua.wav', 'muc': -33, 'ly_do': 'Mưa to trở lại quanh máy.'}]
CHUYEN_KHUNG = None
AM_THANH = {
    "phien_ban": 2, "giong": dict(preset="ban_B", loc_click=True), "xuat_stem": True,
    "nhac": NHAC if NHAC is not None else (dict(mood=MOOD, duck_db=-12) if MOOD else None),
    "ambience": AMBIENCE,
    "sfx": dict(cue=CUE_AM, chuyen_khung=CHUYEN_KHUNG, duck_db=-3),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
