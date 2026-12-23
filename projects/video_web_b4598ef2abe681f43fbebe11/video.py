"""Nước triều đổi hướng, vì sao vệ tinh đo từ trường cũng nhận ra?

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

TEN = 'Nước triều đổi hướng, vì sao vệ tinh đo từ trường cũng nhận ra?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'C9B4FF', 'Mình có hai bản ghi,'],
        ['tc', 'word', 'C9B4FF', 'một bản của máy theo dõi|dòng triều ngoài biển,'],
        ['tc', 'word', 'C9B4FF', 'bản kia của một thiết|bị trên quỹ đạo cách'],
        ['tc', 'word', 'C9B4FF', 'mặt nước|*gần năm trăm cây số.'],
        ['tc', 'word', 'C9B4FF', 'Mình che tên máy thứ hai lại|*để bạn đoán.'],
    ],
    2: [
        ['tc', 'word', 'C9B4FF', 'Nó bắt được một tín hiệu|thay đổi theo nhịp triều,'],
        ['tc', 'word', 'C9B4FF', 'dù chẳng chụp ảnh|hay đo độ cao sóng nước.'],
        ['tc', 'word', 'C9B4FF', 'Thứ nó đo suốt chuyến bay là|*từ trường Trái Đất.'],
    ],
    3: [
        ['tc', 'word', 'C9B4FF', 'Thường khi nói|tới từ trường,'],
        ['tc', 'word', 'C9B4FF', 'ta nghĩ ngay|tới chiếc kim la bàn'],
        ['tc', 'word', 'C9B4FF', 'và vùng kim loại lỏng|rất sâu bên trong Trái Đất.'],
        ['tc', 'word', 'C9B4FF', 'Vậy giữa cái kim ấy|với một cốc nước biển|*có mối liên hệ nào?'],
        ['tc', 'word', 'C9B4FF', 'Mình phóng lớn|cốc nước ra.'],
        ['tc', 'word', 'C9B4FF', 'Trong đó|có rất nhiều hạt mang điện'],
        ['tc', 'word', 'C9B4FF', 'trái dấu|đang chuyển động,'],
        ['tc', 'word', 'C9B4FF', 'do các muối hòa tan|tạo thành.'],
        ['tc', 'word', 'C9B4FF', '*Nước biển dẫn được điện.'],
    ],
    4: [
        ['tc', 'word', 'C9B4FF', 'Giờ trả cốc nước|ra một eo biển rộng.'],
        ['tc', 'word', 'C9B4FF', 'Dòng triều đang kéo|cả khối nước đi,'],
        ['tc', 'word', 'C9B4FF', 'mang theo các hạt|điện tích.'],
        ['tc', 'word', 'C9B4FF', 'Khi chúng chuyển động|*cắt ngang từ trường|của Trái Đất,'],
        ['tc', 'word', 'C9B4FF', 'lực từ tác động lên hạt|dương và hạt âm theo|*hai chiều ngược nhau.'],
        ['tc', 'word', 'C9B4FF', 'Bạn nhìn|hai chấm màu này.'],
        ['tc', 'word', 'C9B4FF', 'Chúng cùng trôi|theo dòng nước,'],
        ['tc', 'word', 'C9B4FF', 'nhưng lại có xu hướng|lệch về hai bên khác nhau.'],
    ],
    5: [
        ['tc', 'word', 'C9B4FF', 'Trong vùng biển dẫn|điện có những đường'],
        ['tc', 'word', 'C9B4FF', 'cho dòng điện yếu|*chạy thành vòng.'],
        ['tc', 'word', 'C9B4FF', 'Mà quanh một dòng điện|lại xuất hiện từ trường.'],
        ['tc', 'word', 'C9B4FF', 'Vậy ngoài từ trường sẵn|có đang đi xuyên qua nước,'],
        ['tc', 'word', 'C9B4FF', 'bây giờ còn thêm một phần|từ trường nhỏ xíu do'],
        ['tc', 'word', 'C9B4FF', '*chính nước chuyển động|góp vào.'],
        ['tc', 'word', 'C9B4FF', 'Khi dòng triều đảo chiều,|phần tín hiệu ấy|*cũng thay đổi theo.'],
    ],
    6: [
        ['tc', 'word', 'C9B4FF', 'Rắc rối là máy|đo trên vệ tinh|*nhận tất cả cùng lúc.'],
        ['tc', 'word', 'C9B4FF', 'Có tín hiệu mạnh từ sâu|bên trong hành tinh,'],
        ['tc', 'word', 'C9B4FF', 'có phần do đá|trong lớp vỏ,'],
        ['tc', 'word', 'C9B4FF', 'có cả những nhiễu động|liên quan đến Mặt Trời.'],
        ['tc', 'word', 'C9B4FF', 'Mình thử đặt|một tiếng tích tắc'],
        ['tc', 'word', 'C9B4FF', 'bé xíu vào giữa|một căn phòng đông người.'],
        ['tc', 'word', 'C9B4FF', 'Muốn nghe ra nó,'],
        ['tc', 'word', 'C9B4FF', 'sẽ dễ hơn nếu ta|biết trước phải chờ|*đúng nhịp nào.'],
    ],
    7: [
        ['tc', 'word', 'C9B4FF', 'Thủy triều có những nhịp|mà người ta tính được.'],
        ['tc', 'word', 'C9B4FF', 'Nhóm nghiên cứu|dùng dữ liệu'],
        ['tc', 'word', 'C9B4FF', '*qua nhiều năm|của ba vệ tinh để tách|phần biến đổi rất yếu ấy.'],
        ['tc', 'word', 'C9B4FF', 'Có một quãng|đặc biệt thuận lợi'],
        ['tc', 'word', 'C9B4FF', 'quanh năm hai nghìn không|trăm mười bảy, khi|*Mặt Trời tương đối yên.'],
        ['tc', 'word', 'C9B4FF', 'Tiếng ồn trong căn phòng|tưởng tượng nhỏ xuống,'],
        ['tc', 'word', 'C9B4FF', 'dấu hiệu của đại dương|*dễ nhận ra hơn.'],
    ],
    8: [
        ['tc', 'word', 'C9B4FF', 'Phép đo còn phụ thuộc|vào độ dẫn điện của|*cả cột nước.'],
        ['tc', 'word', 'C9B4FF', 'Độ mặn và nhiệt độ'],
        ['tc', 'word', 'C9B4FF', 'đều có thể ảnh|hưởng đến chuyện đó.'],
        ['tc', 'word', 'C9B4FF', 'Muốn dùng nó để theo dõi|những thay đổi'],
        ['tc', 'word', 'C9B4FF', 'lâu dài dưới biển|thì còn nhiều việc phải làm.'],
        ['tc', 'word', 'C9B4FF', 'Nhưng với bản ghi|thứ hai,'],
        ['tc', 'word', 'C9B4FF', 'bạn đã biết|tại sao một chiếc máy'],
        ['tc', 'word', 'C9B4FF', 'đo từ ngoài|không gian lại nhận ra|*lúc dòng nước đổi chiều.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: []}
CANH = [
    (1, 'hai_ban_ghi', khung1, 11.316666666666666, False, False),
    (2, 'thu_no_do_la_tu_truong', khung2, 9.033333333333333, 0.2, False),
    (3, 'la_ban_va_coc_nuoc', khung3, 20.483333333333334, 0.2, False),
    (4, 'hai_hat_lech_hai_phia', khung4, 19.95, 0.2, False),
    (5, 'tu_truong_phu_doi_chieu', khung5, 19.75, 0.2, False),
    (6, 'tieng_tich_tac_trong_phong_dong', khung6, 20.25, 0.2, False),
    (7, 'nam_2017_yen_hon', khung7, 19.533333333333335, 0.2, False),
    (8, 'tra_ten_ban_ghi_thu_hai', khung8, 20.65, 0.2, False),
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
    "nhac": dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'bi_an', 4: 'bi_an', 5: 'bi_an', 6: 'bi_an', 7: 'bi_an', 8: 'bi_an'}, duck_db=-12, chuyen_giong=0, seed=1739),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'một bản của', 'swish', -38, 'bút ghi chạy'),
        _cue(1, 'bản kia', 'swish', -38, 'bản thứ hai'),
        _cue(1, 'Mình che', 'thud', -37, 'che tên'),
        _cue(2, 'chụp ảnh', 'pop', -38, 'gạch máy ảnh'),
        _cue(2, 'từ trường Trái', 'reveal', -36, 'đường từ trường hiện'),
        _cue(3, 'vùng kim loại', 'whoosh', -37, 'vào lõi'),
        _cue(3, 'cốc nước biển', 'bubble', -37, 'cốc nước'),
        _cue(3, 'dẫn được', 'glass_ping', -37, 'mạch sáng'),
        _cue(4, 'cả khối nước', 'whoosh', -38, 'dòng triều'),
        _cue(4, 'Khi chúng', 'shimmer', -37, 'từ trường xuyên qua'),
        _cue(4, 'Bạn nhìn', 'pop', -37, 'hai hạt sáng'),
        _cue(5, 'chạy thành vòng', 'swish', -37, 'dòng điện chạy'),
        _cue(5, 'nhỏ xíu', 'glass_ping', -38, 'trường phụ'),
        _cue(5, 'đảo chiều', 'swish', -36, 'đảo dòng'),
        _cue(6, 'tiếng tích', 'pop', -37, 'tích'),
        _cue(6, 'bé xíu', 'pop', -37, 'tắc'),
        _cue(6, 'đúng nhịp', 'glass_ping', -37, 'nhịp hiện ra'),
        _cue(7, 'ba vệ tinh', 'shimmer', -38, 'ba vệ tinh'),
        _cue(7, 'Có một quãng', 'swish', -37, 'thước năm trượt'),
        _cue(7, 'dễ nhận', 'glass_ping', -36, 'nhịp hiện rõ'),
        _cue(8, 'Độ mặn', 'bubble', -38, 'muối trong nước'),
        _cue(8, 'bản ghi thứ hai', 'swish', -37, 'lật thẻ'),
        _cue(8, 'đổi chiều', 'glass_ping', -35, 'vạch đổi chiều'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
