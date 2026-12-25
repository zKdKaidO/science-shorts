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

TEN = 'Đục một lỗ trên bìa, sao hoa văn trên vải lại đổi?'
KIEM_HINH = True  # Dự án viết tay dùng shot_plan.md. Worker có bước soát riêng.
CORE_MIN = (1, 0, 1)
CHU_DE = None
NEN = None
TU_DONG_AM = False

CHIA_CUM = {}
# Hàng: neo l/c/r (kèm @cao độ tâm nếu khác mặc định) rồi các dòng. * là từ nhấn.
MAU = 'FFD76A'
CHU = {1: ['c|Mình vừa mất cả buổi để dệt|một trái tim bé bằng',
     'c|hai ngón tay.',
     'c|Đẹp đấy.',
     'c|Giờ khách muốn có thêm|một trăm trái giống hệt,',
     'c|chạy vòng quanh mép khăn.',
     'c|Mà mình lại quên mất|ở hàng đầu tiên,',
     'c|mình đã nhấc|những sợi nào lên.',
     'c|Thử làm cho cái khung dệt này|nhớ hộ mình nhé.'],
 2: ['c|Đây là mấy sợi đỏ|căng dọc.',
     'c|Mình nhấc sợi ở giữa lên,',
     'l|luồn sợi màu kem chạy ngang|qua khe vừa mở rồi hạ xuống.',
     'c|Nhìn từ trên, ngay chỗ|hai sợi gặp nhau,',
     'c|sợi đỏ nằm trên|nên bạn thấy màu đỏ.',
     'c|Thử để sợi đỏ|nằm dưới xem.',
     'c|Chỗ ấy lại thành màu kem.',
     'c|Thế là mình|*vẽ được bằng chỉ.'],
 3: ['c|Mình kẻ trái tim|ra giấy ô vuông.',
     'c|Cứ một hàng trên giấy,|mình lấy một miếng bìa.',
     'c|Ở cái khung nhỏ này, muốn|sợi đỏ nào được nhấc lên',
     'c|thì mình đục một lỗ|ở chỗ tương ứng.',
     'c|Cầm tấm bìa|là mình nhớ rồi.',
     'c|Nhưng nếu vẫn phải|nhìn từng lỗ',
     'c|để nhấc từng sợi,|chắc đến Tết mới xong.'],
 4: ['c|Để cái máy tự sờ thử|tấm bìa nhé.',
     'c|Mỗi vị trí đặt|một chiếc kim nằm ngang.',
     'c|Đẩy bìa tới.',
     'c|Nơi nào có lỗ, kim lọt qua,|vẫn đứng nguyên.',
     'c|Nơi nào bìa còn kín,|kim bị đẩy lùi.',
     'c|Bây giờ nối mỗi kim|với một cái móc.',
     'c|Và đây mới là|chỗ thú vị.',
     'c|Mình chỉ cần nâng|*một thanh ngang thôi.'],
 5: ['c|Cái móc nào bị kim|đẩy lệch sang bên',
     'c|thì thanh ngang đi qua|mà chẳng chạm vào.',
     'c|Những móc còn đứng thẳng|được thanh ngang',
     'c|nhấc lên cùng một lúc.',
     'c|Mỗi móc kéo theo|sợi đỏ của nó.',
     'c|Đúng cái khe|mình cần đây rồi.',
     'c|Cho con thoi mang|chỉ màu kem chạy ngang.',
     'c|Dập sợi vừa luồn vào|sát hàng trước.'],
 6: ['c|Hạ thanh xuống,|rút tấm bìa ra.',
     'c|Đến hàng tiếp theo|thì thay một tấm khác.',
     'c|Mình xâu các tấm|theo đúng thứ tự,',
     'c|nối tấm cuối với tấm đầu',
     'c|rồi buộc một sợi dây xanh|làm dấu.',
     'c|Mỗi lần con thoi đi qua,|bộ thẻ lại tiến một bước.',
     'c|Khi sợi dây xanh quay về,',
     'c|nhìn xuống mép khăn xem.'],
 7: ['c|Một trái tim|vừa hiện ra.',
     'c|Mình không thay sợi,',
     'c|cũng chẳng động vào|cái móc nào cả.',
     'c|Chỉ lấy tấm bìa ứng với hàng|có cái hõm ở giữa',
     'c|hai nửa trái tim.',
     'c|Ngay chỗ lẽ ra để kín,|mình đục thêm một lỗ.',
     'c|Bạn thử đoán xem trái tim|tiếp theo sẽ khác ở đâu.',
     'c|Cho máy chạy thêm|một vòng nhé.'],
 8: ['c|Thấy cái chấm đỏ trong hõm|trái tim thứ hai chưa?',
     'c|Lần theo sợi đỏ ấy|lên trên,',
     'c|gặp đúng cái móc mà lần trước|bị đẩy ra ngoài.',
     'c|Chỉ một lỗ nhỏ|đã đổi được cách đan.',
     'c|Với chiếc máy dệt|dùng thẻ đục lỗ này,',
     'c|muốn cất mẫu khăn lại|cho năm sau,',
     'c|mình chỉ cần tháo|cả dây thẻ xuống,',
     'c|treo lên tường.']}
DAN_CHU = dat_chu(CHU, MAU)
GIU_CUM = {1: ['trái tim', 'khung dệt'],
 2: ['sợi đỏ', 'màu kem'],
 3: ['miếng bìa', 'một lỗ'],
 4: ['kim', 'thanh ngang'],
 5: ['con thoi', 'sợi đỏ'],
 6: ['dây xanh', 'mép khăn'],
 7: ['trái tim', 'một lỗ'],
 8: ['chấm đỏ', 'thẻ đục lỗ']}
CANH = [
    (1, "Trái tim thứ hai", khung1, 16.933333333, False, False),
    (2, "Ai nằm trên", khung2, 17.350000000, False, False),
    (3, "Một hàng trên giấy", khung3, 17.050000000, False, False),
    (4, "Chiếc kim dò", khung4, 17.266666667, False, False),
    (5, "Thanh nâng", khung5, 18.116666667, False, False),
    (6, "Khép vòng", khung6, 17.466666667, False, False),
    (7, "Thử sửa một lỗ", khung7, 17.316666667, False, False),
    (8, "Bộ nhớ treo bên cạnh", khung8, 18.066666667, False, False),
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
CUE_AM = [{'khung': 5, 't': 13.2, 'am': 'mau:thoi.wav', 'muc': -28, 'ly_do': 'Con thoi chạy ngang qua khe.'},
 {'khung': 5, 't': 15.6, 'am': 'mau:dap.wav', 'muc': -27, 'ly_do': 'Dập sợi vào mép vải.'},
 {'khung': 7, 't': 11.4, 'am': 'mau:duc.wav', 'muc': -25, 'ly_do': 'Đục thêm một lỗ giữa hõm tim.'}]
CHUYEN_KHUNG = None
AM_THANH = {
    "phien_ban": 2, "giong": dict(preset="ban_B", loc_click=True), "xuat_stem": True,
    "nhac": NHAC if NHAC is not None else (dict(mood=MOOD, duck_db=-12) if MOOD else None),
    "ambience": AMBIENCE,
    "sfx": dict(cue=CUE_AM, chuyen_khung=CHUYEN_KHUNG, duck_db=-3),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
