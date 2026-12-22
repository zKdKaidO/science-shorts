"""Một nghìn tám trăm độ mà vẫn quá nguội, hành tinh ấy giấu gì?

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

TEN = 'Một nghìn tám trăm độ mà vẫn quá nguội, hành tinh ấy giấu gì?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FFB454', 'Một hành tinh có phía|ban ngày nóng tới khoảng|*một nghìn tám trăm độ C.'],
        ['tc', 'word', 'FFB454', 'Đá ở đó có thể|*chảy thành dung nham.'],
    ],
    2: [
        ['tc', 'word', 'FFB454', 'Nếu mình đưa cho bạn|hai mảnh giấy,'],
        ['tc', 'word', 'FFB454', 'một mảnh ghi|*nóng quá,'],
        ['tc', 'word', 'FFB454', 'một mảnh ghi|*nguội quá,'],
        ['tc', 'word', 'FFB454', 'bạn dán mảnh nào|lên bức hình này?'],
        ['tc', 'word', 'FFB454', 'Với nhóm quan sát|bằng kính Webb,'],
        ['tc', 'word', 'FFB454', 'con số ấy lại|*thấp hơn hẳn dự đoán.'],
    ],
    3: [
        ['tc', 'word', 'FFB454', 'Nhưng đo nhiệt độ|từ xa thế nào?'],
        ['tc', 'word', 'FFB454', 'Hãy nhìn hai đốm đèn,|một chiếc rất sáng'],
        ['tc', 'word', 'FFB454', 'và một chiếc leo lét|đặt sát bên.'],
        ['tc', 'word', 'FFB454', 'Mình lùi hai chiếc ra xa|đến khi mắt bạn'],
        ['tc', 'word', 'FFB454', 'chỉ còn phân biệt được|*một đốm duy nhất.'],
        ['tc', 'word', 'FFB454', 'Giờ làm sao đo riêng'],
        ['tc', 'word', 'FFB454', 'phần ánh sáng yếu mà|*không cần tắt|chiếc đèn lớn?'],
    ],
    4: [
        ['tc', 'word', 'FFB454', 'Mình đưa chiếc đèn nhỏ|đi vòng ra sau đèn lớn.'],
        ['tc', 'word', 'FFB454', 'Máy đo báo tổng ánh sáng|*giảm đi một chút.'],
        ['tc', 'word', 'FFB454', 'Phần vừa mất chính là đóng|góp của đèn nhỏ lúc trước.'],
        ['tc', 'word', 'FFB454', 'Với hành tinh này,'],
        ['tc', 'word', 'FFB454', 'ta chỉ cần chờ đúng|đoạn quỹ đạo đưa nó|*ra sau ngôi sao.'],
        ['tc', 'word', 'FFB454', 'Ngay trước khi bị che,'],
        ['tc', 'word', 'FFB454', 'phần hướng về phía|chúng ta là phía|*được sao chiếu sáng.'],
    ],
    5: [
        ['tc', 'word', 'FFB454', 'Kính Webb đo phần|ánh sáng bị hụt'],
        ['tc', 'word', 'FFB454', 'đi ở nhiều bước|sóng hồng ngoại gần.'],
        ['tc', 'word', 'FFB454', 'Vật nóng phát|ra bức xạ,'],
        ['tc', 'word', 'FFB454', 'nên từ lượng nhận|được người ta'],
        ['tc', 'word', 'FFB454', 'ước tính phía ban ngày|trông nóng tới đâu.'],
        ['tc', 'word', 'FFB454', 'Đáp án là khoảng|*một nghìn tám trăm độ.'],
        ['tc', 'word', 'FFB454', 'Còn nếu đó chỉ là một bề mặt|đá trần phơi mình sát sao,'],
        ['tc', 'word', 'FFB454', 'chẳng có khí quyển|chở nhiệt đi, dự tính|*gần hai nghìn bảy trăm độ.'],
    ],
    6: [
        ['tc', 'word', 'FFB454', '*Gần chín trăm độ|chênh lệch.'],
        ['tc', 'word', 'FFB454', 'Mình thử bọc hành tinh bằng|*một lớp khí đủ dày.'],
        ['tc', 'word', 'FFB454', 'Ở bên sáng,|khí nhận nhiệt.'],
        ['tc', 'word', 'FFB454', 'Những luồng gió có thể|đưa một phần năng lượng'],
        ['tc', 'word', 'FFB454', 'vòng sang bên tối,|giống cách quạt đưa'],
        ['tc', 'word', 'FFB454', 'hơi nóng từ một góc bếp|đi khắp phòng.'],
        ['tc', 'word', 'FFB454', 'Cùng nhận ngần ấy|ánh sáng từ sao,'],
        ['tc', 'word', 'FFB454', 'phía ban ngày|bây giờ có cách'],
        ['tc', 'word', 'FFB454', '*chia bớt nhiệt|cho nơi khác.'],
    ],
    7: [
        ['tc', 'word', 'FFB454', 'Lớp khí ấy còn nằm ngay trên|đường ánh sáng đi tới kính.'],
        ['tc', 'word', 'FFB454', 'Có những khí|*hấp thụ bớt bức xạ|ở một số bước sóng.'],
        ['tc', 'word', 'FFB454', 'Mây sáng,|nếu có,'],
        ['tc', 'word', 'FFB454', 'cũng có thể phản xạ bớt|ánh sao ngay từ đầu.'],
        ['tc', 'word', 'FFB454', 'Vì thế cần|*so cả dải tín hiệu|với nhiều mô hình.'],
        ['tc', 'word', 'FFB454', 'Chênh lệch nhiệt độ|một mình nó'],
        ['tc', 'word', 'FFB454', '*chưa chỉ ra|trên trời hành tinh ấy|đang có loại mây nào.'],
    ],
    8: [
        ['tc', 'word', 'FFB454', 'Ghép những quan sát lại,|nhóm nghiên cứu'],
        ['tc', 'word', 'FFB454', 'thấy có bằng chứng|mạnh ủng hộ một|*bầu khí quyển dày.'],
        ['tc', 'word', 'FFB454', 'Bây giờ mình|mới biết đặt'],
        ['tc', 'word', 'FFB454', 'hai tấm giấy|lúc đầu vào đâu.'],
        ['tc', 'word', 'FFB454', 'Tấm nóng quá nằm|cạnh nhiệt độ ta|*ước tính từ ánh sáng.'],
        ['tc', 'word', 'FFB454', 'Còn tấm nguội quá nằm|*giữa hai con số.'],
        ['tc', 'word', 'FFB454', 'Chính khoảng cách ấy|gợi ra thứ có thể'],
        ['tc', 'word', 'FFB454', 'đang bao quanh một thế giới|mà ta chưa nhìn tách nổi.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: []}
CANH = [
    (1, 'hanh_tinh_dung_nham', khung1, 7.25, False, False),
    (2, 'hai_manh_giay', khung2, 11.716666666666667, 0.2, False),
    (3, 'hai_dom_den_nhap_lai', khung3, 16.916666666666668, 0.2, False),
    (4, 'den_nho_ra_sau_den_lon', khung4, 19.383333333333333, 0.2, False),
    (5, 'pho_va_hai_con_so', khung5, 20.816666666666666, 0.2, False),
    (6, 'lop_khi_mang_nhiet', khung6, 20.066666666666666, 0.2, False),
    (7, 'khi_va_may_chan_tia', khung7, 19.783333333333335, 0.2, False),
    (8, 'dan_hai_manh_giay', khung8, 21.216666666666665, 0.2, False),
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
    "nhac": dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'bi_an', 4: 'bi_an', 5: 'bi_an', 6: 'bi_an', 7: 'bi_an', 8: 'bi_an'}, duck_db=-12, chuyen_giong=0, seed=1813),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'Đá ở đó', 'crackle', -37, 'đá nứt'),
        _cue(2, 'một mảnh ghi nóng', 'pop', -37, 'giấy thứ nhất'),
        _cue(2, 'một mảnh ghi nguội', 'pop', -37, 'giấy thứ hai'),
        _cue(2, 'Với nhóm', 'reveal', -37, 'gương Webb'),
        _cue(3, 'hai đốm đèn', 'pop', -37, 'đèn bật'),
        _cue(3, 'Mình lùi', 'whoosh', -37, 'lùi xa'),
        _cue(3, 'Giờ làm sao', 'glass_ping', -38, 'câu hỏi'),
        _cue(4, 'vòng ra sau', 'swish', -37, 'đèn đi vòng'),
        _cue(4, 'Phần vừa mất', 'glass_ping', -37, 'bậc hụt'),
        _cue(4, 'Ngay trước', 'shimmer', -37, 'mặt sáng'),
        _cue(5, 'nhiều bước sóng', 'shimmer', -37, 'dải phổ'),
        _cue(5, 'Đáp án', 'thud', -37, 'vạch đo'),
        _cue(5, 'gần hai nghìn bảy', 'reveal', -36, 'vạch dự tính'),
        _cue(6, 'Mình thử bọc', 'whoosh', -37, 'lớp khí khép'),
        _cue(6, 'cách quạt', 'swish', -38, 'quạt'),
        _cue(6, 'chia bớt', 'glass_ping', -37, 'nhiệt chia đều'),
        _cue(7, 'hấp thụ', 'swish', -38, 'tia mờ đi'),
        _cue(7, 'Mây sáng', 'pop', -37, 'mây hiện'),
        _cue(7, 'so cả dải', 'shimmer', -37, 'các đường dự tính'),
        _cue(8, 'Tấm nóng', 'pop', -37, 'dán giấy'),
        _cue(8, 'Còn tấm nguội', 'pop', -37, 'dán giấy'),
        _cue(8, 'Chính khoảng', 'glass_ping', -35, 'khoảng giữa sáng'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
