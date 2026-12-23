"""Cánh bướm còn cách hoa một khe, hạt phấn đã đi qua bằng cách nào?

Thiết kế từng khung ở shot_plan.md. Mốc hình và chữ lấy từ WAV đã duyệt trong voice/.
"""
from pathlib import Path
from core.chu_dong import bind, layout
from tools import loi_doc
from .kit import at
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8

TEN = 'Cánh bướm còn cách hoa một khe, hạt phấn đã đi qua bằng cách nào?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FFE04D', 'Con bướm này chuẩn|bị đậu xuống hoa.'],
        ['tc', 'word', 'FFE04D', 'Mình dừng hình ngay|trước lúc cánh nó'],
        ['tc', 'word', 'FFE04D', 'quệt qua đầu nhị. Có|*một khe rất nhỏ|ở giữa,'],
        ['tc', 'word', 'FFE04D', 'bạn vẫn thấy|một vệt sáng lọt qua.'],
    ],
    2: [
        ['tc', 'word', 'FFE04D', 'Nếu đúng lúc ấy trên|người con bướm đã có|*thêm một hạt phấn'],
        ['tc', 'word', 'FFE04D', 'từ bông hoa này,|liệu mình có bỏ'],
        ['tc', 'word', 'FFE04D', 'sót mất một lần nó|chạm vào hoa không?'],
    ],
    3: [
        ['tc', 'word', 'FFE04D', 'Mình lấy|một chiếc thước nhựa,'],
        ['tc', 'word', 'FFE04D', 'chà lên vải khô rồi đưa|lại gần vài mẩu giấy vụn.'],
        ['tc', 'word', 'FFE04D', 'Bạn cúi xuống|ngang mặt bàn xem.'],
        ['tc', 'word', 'FFE04D', 'Đầu giấy bắt đầu|dựng lên,'],
        ['tc', 'word', 'FFE04D', 'có mẩu|*bật hẳn lên|dính vào thước.'],
        ['tc', 'word', 'FFE04D', 'Chiếc thước còn|*chưa kịp chạm giấy.'],
        ['tc', 'word', 'FFE04D', 'Vậy cái gì đã đi|qua khe hở và kéo'],
        ['tc', 'word', 'FFE04D', 'một mẩu giấy ra khỏi|chỗ nằm của nó?'],
    ],
    4: [
        ['tc', 'word', 'FFE04D', 'Khi hai bề mặt tiếp|xúc rồi tách ra, một ít'],
        ['tc', 'word', 'FFE04D', 'điện tích có thể chuyển|từ bên này sang bên kia.'],
        ['tc', 'word', 'FFE04D', 'Quanh chiếc thước|đã nhiễm điện|*có điện trường.'],
        ['tc', 'word', 'FFE04D', 'Ngay cả khi mẩu giấy|ban đầu trung hòa,'],
        ['tc', 'word', 'FFE04D', 'điện tích bên|trong nó vẫn có thể|*xê dịch một chút.'],
        ['tc', 'word', 'FFE04D', 'Phía gần thước bị hút mạnh|hơn phần ở xa bị đẩy,'],
        ['tc', 'word', 'FFE04D', 'thế là cả mẩu giấy|nhích lên.'],
    ],
    5: [
        ['tc', 'word', 'FFE04D', 'Ra vườn thì chẳng|ai cầm vải chạy'],
        ['tc', 'word', 'FFE04D', 'theo chà lên|cánh bướm cả.'],
        ['tc', 'word', 'FFE04D', 'Nhưng một con bướm|sau khi bay có thể'],
        ['tc', 'word', 'FFE04D', '*mang sẵn điện tích|trên người.'],
        ['tc', 'word', 'FFE04D', 'Mình chưa|vội kết luận,'],
        ['tc', 'word', 'FFE04D', 'vì một cái thước to như thế|kéo được giấy chưa chắc'],
        ['tc', 'word', 'FFE04D', 'có nghĩa một con bướm|nhỏ kéo được phấn.'],
        ['tc', 'word', 'FFE04D', '*Cần đo xem|mỗi con thực sự mang|theo bao nhiêu điện tích.'],
    ],
    6: [
        ['tc', 'word', 'FFE04D', 'Một nhóm ở Đại học|Bristol đã khảo sát'],
        ['tc', 'word', 'FFE04D', 'hai trăm sáu mươi chín|con bướm ngày'],
        ['tc', 'word', 'FFE04D', 'và bướm đêm thuộc|mười một loài.'],
        ['tc', 'word', 'FFE04D', 'Mức điện tích đo được khác|nhau giữa các loài.'],
        ['tc', 'word', 'FFE04D', 'Khi xét tác dụng|của điện trường lên'],
        ['tc', 'word', 'FFE04D', 'những hạt phấn rất nhẹ,|họ thấy lực hút'],
        ['tc', 'word', 'FFE04D', 'có thể đủ để đưa phấn|qua một khoảng không|*cỡ vài milimét,'],
        ['tc', 'word', 'FFE04D', 'trong một số|trường hợp còn xa hơn.'],
    ],
    7: [
        ['tc', 'word', 'FFE04D', 'Quay lại vệt sáng|giữa cánh và hoa.'],
        ['tc', 'word', 'FFE04D', '*Khoảng cách|ở đây quan trọng lắm.'],
        ['tc', 'word', 'FFE04D', 'Đưa chiếc thước của mình|lên cao thêm một đoạn thôi,'],
        ['tc', 'word', 'FFE04D', 'tờ giấy|*nằm im trở lại.'],
        ['tc', 'word', 'FFE04D', 'Với hạt phấn, còn phải|xem nó đang bám chặt'],
        ['tc', 'word', 'FFE04D', 'đến đâu và luồng khí|từ cánh quạt qua thế nào.'],
        ['tc', 'word', 'FFE04D', 'Chỉ nhìn phim một hạt|phấn bay lên chưa đủ'],
        ['tc', 'word', 'FFE04D', 'để biết riêng lực|điện đã góp bao nhiêu.'],
    ],
    8: [
        ['tc', 'word', 'FFE04D', 'Hạt phấn lên|được người con bướm'],
        ['tc', 'word', 'FFE04D', 'rồi vẫn còn một chặng nữa,'],
        ['tc', 'word', 'FFE04D', 'tới đúng phần nhận phấn|của một bông hoa thích hợp.'],
        ['tc', 'word', 'FFE04D', 'Nhưng câu hỏi ở đầu phim|thì ta đã trả lời được.'],
        ['tc', 'word', 'FFE04D', '*Mình có thể chẳng bỏ lỡ|lần chạm nào cả.'],
        ['tc', 'word', 'FFE04D', 'Trong quãng đường ngắn cuối|cùng giữa hoa và bướm,'],
        ['tc', 'word', 'FFE04D', '*chính hạt phấn|có khả năng đi trước để chạm|vào vị khách của mình.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: [], 6: ['hai trăm', 'sáu mươi chín'], 7: [], 8: []}
CANH = [
    (1, 'dung_hinh', khung1, 9.583333333333334, False, False),
    (2, 'hat_da_qua', khung2, 8.683333333333334, 0.2, False),
    (3, 'thuoc_va_giay', khung3, 17.933333333333334, 0.2, False),
    (4, 'dien_tich_xe_dich', khung4, 20.166666666666668, 0.2, False),
    (5, 'do_dien_tich', khung5, 19.133333333333333, 0.2, False),
    (6, 'hai_tram_sau_chin', khung6, 20.7, 0.2, False),
    (7, 'khoang_cach', khung7, 20.166666666666668, 0.2, False),
    (8, 'hat_phan_di_truoc', khung8, 19.983333333333334, 0.2, False),
]
LOI = {int(k): " ".join(v["hien_thi"].split()) for k, v in loi_doc.doc(GOC / "voice" / "loi_doc.json")["khung"].items()}
MOC = loi_doc.nhip_chu(GOC / "voice")
cards = {k: layout(LOI[k], DAN_CHU[k], D, MOC.get(f"{k:02d}", ()), keep=GIU_CUM[k]) for k, _, _, D, *_ in CANH}
CUES = {}
KHUNG = [(k, ten, bind(fn, cards[k]), D, vao, ra) for k, ten, fn, D, vao, ra in CANH]


def _cue(k, moc, am, muc, ly_do):
    return dict(khung=k, t_hh=round(at(k, moc) if isinstance(moc, str) else moc, 3), am=am, muc=muc, ly_do=ly_do)


AM_THANH = {
    "phien_ban": 2, "giong": dict(preset="ban_B", loc_click=True),
    "nhac": dict(mood={1: 'nhe_nhang', 2: 'nhe_nhang', 3: 'nhe_nhang', 4: 'nhe_nhang', 5: 'nhe_nhang', 6: 'nhe_nhang', 7: 'nhe_nhang', 8: 'nhe_nhang'}, duck_db=-12, chuyen_giong=0, seed=1332),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'dừng hình', 'pop', -35, 'hình dừng lại'),
        _cue(1, 'vệt sáng', 'glass_ping', -37, 'khe sáng lên'),
        _cue(2, 'thêm một hạt', 'shimmer', -37, 'hạt phấn sáng lên'),
        _cue(2, 'bỏ sót', 'pop', -37, 'dấu hỏi hiện'),
        _cue(3, 'chà lên vải', 'swish', -35, 'thước cọ vải'),
        _cue(3, 'bật hẳn', 'pop', -35, 'mẩu giấy bật lên'),
        _cue(3, 'cái gì đã', 'reveal', -38, 'khe hở sáng lên'),
        _cue(4, 'tách ra', 'swish', -36, 'vải rời thước'),
        _cue(4, 'có điện trường', 'shimmer', -38, 'điện trường hiện'),
        _cue(4, 'cả mẩu giấy', 'pop', -36, 'giấy nhích lên'),
        _cue(5, 'Mình chưa', 'thud', -37, 'hai bên chưa bằng'),
        _cue(5, 'Cần đo', 'reveal', -37, 'vòng đo hiện'),
        _cue(5, 'bao nhiêu điện', 'glass_ping', -37, 'kim nhích'),
        _cue(6, 'hai trăm sáu', 'shimmer', -37, 'đàn bướm hiện'),
        _cue(6, 'lực hút có', 'swish', -37, 'hạt phấn vượt khe'),
        _cue(6, 'xa hơn', 'pop', -38, 'vạch xa hơn sáng'),
        _cue(7, 'lên cao', 'swish', -36, 'thước nhấc lên'),
        _cue(7, 'nằm im', 'thud', -38, 'giấy rơi xuống'),
        _cue(7, 'luồng khí', 'whoosh', -38, 'gió từ cánh'),
        _cue(8, 'ở đầu phim', 'reveal', -37, 'trở lại hình dừng'),
        _cue(8, 'chính hạt phấn', 'swish', -36, 'hạt phấn rời nhị'),
        _cue(8, 'chạm vào vị', 'glass_ping', -35, 'hạt chạm bướm'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
