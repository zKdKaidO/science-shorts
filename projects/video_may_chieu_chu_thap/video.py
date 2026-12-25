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

TEN = 'Vì sao máy chiếu phải che đèn đúng lúc phim chạy?'
KIEM_HINH = True  # Dự án viết tay dùng shot_plan.md. Worker có bước soát riêng.
CORE_MIN = (1, 0, 1)
CHU_DE = None
NEN = None
TU_DONG_AM = False

CHIA_CUM = {}
# Hàng: neo l/c/r (kèm @cao độ tâm nếu khác mặc định) rồi các dòng. * là từ nhấn.
MAU = 'FFD166'
CHU = {1: ['c|Mình vẽ một quả bóng đỏ,',
     'c|chấm lên nó một|*chấm trắng.',
     'l|Sang ô thứ hai, mình vẽ|quả bóng thấp hơn một chút.',
     'l|Cứ thế, cho đến khi nó|chạm đất rồi nảy lên.',
     'c|Bây giờ chỉ cần chiếu đèn|qua dải phim này,',
     'c|kéo thật nhanh là bóng|sẽ nảy trên tường.',
     'c|Bạn nhìn thấy|chấm trắng đâu không?'],
 2: ['c|Chấm trắng biến thành|một vệt dài rồi.',
     'c|Mình dừng tay.',
     'c|Đây,|*rõ mồn một.',
     'l|Thử kéo đúng một ô, dừng lại,|kéo tiếp một ô, lại dừng.',
     'l|Quả bóng bắt đầu rơi|từng nấc.',
     'c|Muốn cho nó nảy thật mượt,|mỗi giây mình phải làm',
     'c|động tác này tới|*hai mươi bốn lần.',
     'c|Tay mình chịu thua.'],
 3: ['l|Mình có một động cơ.',
     'l|Tiếc là trục của nó|cứ quay đều,',
     'l|trong khi mình cần|lúc đi, lúc nghỉ.',
     'c|Thử gắn một cái chốt gần mép|chiếc đĩa đang quay.',
     'r|Bên cạnh, đặt thêm|một bánh xe xẻ bốn rãnh',
     'r|như hình chữ thập.',
     'c|Chờ nhé.',
     'c|Chốt vừa chui vào|một cái rãnh rồi kìa.'],
 4: ['l|Chốt đi tiếp,|kéo bánh chữ thập quay được',
     'l|*một phần tư vòng|rồi tự trượt ra ngoài.',
     'l|Trong lúc chốt đi vòng về,|mặt tròn của đĩa',
     'l|áp vào một hõm trên bánh,|giữ nó đứng yên.',
     'c|Mình nối bánh này|với trục có răng',
     'c|vừa khít mấy lỗ|bên mép phim.',
     'c|Chỉnh sao cho một bước|kéo đúng một ô.'],
 5: ['c|Cho máy chạy lại nào.',
     'c|Quả bóng đã nảy lên|thật rồi.',
     'l|Nhưng nhìn kỹ|phía dưới chấm trắng,',
     'l|vẫn còn một cái đuôi mờ mờ.',
     'c|Mình quay chậm đúng lúc|cái chốt đẩy bánh xe.',
     'c|Ô trên chưa ra hết,|ô dưới đã vào được một nửa.',
     'c|Và suốt quãng đường ấy,',
     'c|đèn vẫn đang|chiếu lên tường.'],
 6: ['c|Mỗi lần đổi hình, nếu mình|lấy tay che đèn đi thì sao?',
     'c|Bức tường tối sầm|một lát,',
     'c|nhưng cái đuôi|cũng biến mất.',
     'l|Mình thay bàn tay bằng|một cánh chắn quay cùng máy.',
     'l|Khoan, lắp lệch rồi.',
     'c|Nó che mất lúc hình|đang đẹp nhất,',
     'c|còn lúc phim trượt|thì lại mở.',
     'r|Xoay cánh đi một chút.'],
 7: ['c|Bây giờ, chốt vào rãnh thì|cánh vừa che kín.',
     'c|Phim nằm yên,|ánh sáng mới lọt qua.',
     'l|Còn một chuyện nữa.',
     'l|Cứ sáng rồi tối như thế,|màn ảnh dễ nhấp nháy.',
     'l|Có loại máy|dùng thêm một cánh,',
     'l|ngắt sáng thêm một lần|ngay khi hình vẫn',
     'l|đang đứng yên.',
     'c|Vậy là cùng một hình|được chiếu sáng',
     'c|*hai lần.'],
 8: ['c|Một giây vẫn chỉ có|hai mươi bốn hình khác nhau,',
     'c|nhưng có tới bốn mươi tám|lần sáng.',
     'l|Giờ bạn thử tìm|chấm trắng lúc đầu xem.',
     'l|Nó đi xuống, chạm đất,|rồi bật lên cùng quả bóng.',
     'c|Ở trong máy chiếu,|cuộn phim vẫn chạy.',
     'c|Còn ở cái ô nhỏ trước đèn,',
     'c|cứ mỗi lần bạn thấy rõ|quả bóng,',
     'c|tấm phim lại|đang đứng yên.']}
DAN_CHU = dat_chu(CHU, MAU)
GIU_CUM = {1: ['quả bóng', 'chấm trắng', 'dải phim'],
 2: ['Chấm trắng', 'một ô', 'hai mươi bốn lần'],
 3: ['động cơ', 'bốn rãnh', 'chữ thập'],
 4: ['chữ thập', 'một phần tư vòng', 'một ô'],
 5: ['Quả bóng', 'chấm trắng'],
 6: ['cánh chắn'],
 7: ['ánh sáng', 'nhấp nháy'],
 8: ['hai mươi bốn hình', 'bốn mươi tám', 'chấm trắng', 'cuộn phim']}
CANH = [
    (1, "Một chấm trắng", khung1, 17.583333333, False, False),
    (2, "Bàn tay đứng lại", khung2, 16.900000000, False, False),
    (3, "Một chiếc chốt", khung3, 15.666666667, False, False),
    (4, "Một phần tư vòng", khung4, 17.666666667, False, False),
    (5, "Vẫn còn một vệt", khung5, 17.033333333, False, False),
    (6, "Một khoảnh khắc tối", khung6, 17.266666667, False, False),
    (7, "Hai lần sáng", khung7, 18.266666667, False, False),
    (8, "Đường nảy", khung8, 19.416666667, False, False),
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
CUE_AM = [{'khung': 3, 't': 13.05, 'am': 'mau:chot.wav', 'muc': -29, 'ly_do': 'Chốt chạm miệng rãnh.'},
 {'khung': 5,
  't': 0.15,
  'am': 'mau:may_phim.wav',
  'muc': -32,
  'ly_do': 'Máy chạy lại, tiếng phim giật từng ô.'},
 {'khung': 8,
  't': 11.4,
  'am': 'mau:may_phim.wav',
  'muc': -33,
  'ly_do': 'Trở về cuộn phim đang chạy trong máy.'}]
CHUYEN_KHUNG = None
AM_THANH = {
    "phien_ban": 2, "giong": dict(preset="ban_B", loc_click=True), "xuat_stem": True,
    "nhac": NHAC if NHAC is not None else (dict(mood=MOOD, duck_db=-12) if MOOD else None),
    "ambience": AMBIENCE,
    "sfx": dict(cue=CUE_AM, chuyen_khung=CHUYEN_KHUNG, duck_db=-3),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
