"""Vệ tinh đo hơn hai trăm bước sóng, sao vẫn phải ra biển múc nước?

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

TEN = 'Vệ tinh đo hơn hai trăm bước sóng, sao vẫn phải ra biển múc nước?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', '6FF2B0', 'Đằng trước mũi tàu|có một vệt nước xanh.'],
        ['tc', 'word', '6FF2B0', 'Mình mượn|chai nước của bạn,'],
        ['tc', 'word', '6FF2B0', 'định cúi xuống lấy|một mẫu thì trên tàu|*có người nhìn đồng hồ.'],
    ],
    2: [
        ['tc', 'word', '6FF2B0', 'Cùng một chỗ ấy,'],
        ['tc', 'word', '6FF2B0', 'lấy bây giờ hay chờ thêm|một lát có gì khác nhau?'],
        ['tc', 'word', '6FF2B0', 'Có đấy.|Hôm nay ta có|*hẹn với một chiếc máy ảnh'],
        ['tc', 'word', '6FF2B0', 'đang bay cách mặt|biển hàng trăm cây số.'],
    ],
    3: [
        ['tc', 'word', '6FF2B0', 'Chiếc máy này nằm trên|vệ tinh PACE của NASA.'],
        ['tc', 'word', '6FF2B0', 'Nếu chụp bằng máy ảnh|quen thuộc,'],
        ['tc', 'word', '6FF2B0', 'bạn thường bắt đầu|với ba nhóm tín hiệu đỏ,'],
        ['tc', 'word', '6FF2B0', 'lục và lam.'],
        ['tc', 'word', '6FF2B0', 'Thiết bị quan sát màu đại|dương trên vệ tinh đo ở|*hơn hai trăm bước sóng,'],
        ['tc', 'word', '6FF2B0', 'còn đi cả vào những vùng|mắt mình không thấy.'],
        ['tc', 'word', '6FF2B0', 'Mình sẽ trải chúng ra thành|*một hàng phím đàn|thật dài.'],
    ],
    4: [
        ['tc', 'word', '6FF2B0', 'Mỗi phím cao|hay thấp cho biết'],
        ['tc', 'word', '6FF2B0', 'máy nhận được|*nhiều hay ít ánh sáng|ở bước sóng tương ứng.'],
        ['tc', 'word', '6FF2B0', 'Trong nước có những sinh|vật phù du li ti sử'],
        ['tc', 'word', '6FF2B0', 'dụng ánh sáng|để quang hợp.'],
        ['tc', 'word', '6FF2B0', 'Các sắc tố của chúng|*lấy đi một số phần'],
        ['tc', 'word', '6FF2B0', 'ánh sáng mạnh|hơn những phần khác.'],
        ['tc', 'word', '6FF2B0', 'Đặt hai mẫu xanh gần|giống nhau cạnh nhau,'],
        ['tc', 'word', '6FF2B0', 'hàng phím vẫn có thể lộ|ra vài chỗ khác biệt.'],
    ],
    5: [
        ['tc', 'word', '6FF2B0', 'Nhưng một hạt bùn lơ lửng|cũng làm đổi hướng ánh sáng.'],
        ['tc', 'word', '6FF2B0', 'Chất hữu cơ hòa tan có thể|hấp thụ một phần khác.'],
        ['tc', 'word', '6FF2B0', 'Chưa hết, trước khi ánh|sáng từ biển tới được máy,'],
        ['tc', 'word', '6FF2B0', 'nó còn phải đi qua|*một lớp khí quyển|có cả bụi và hơi nước.'],
        ['tc', 'word', '6FF2B0', 'Có ánh sáng đi thẳng|từ không khí vào máy mà|*chưa hề chạm mặt biển.'],
        ['tc', 'word', '6FF2B0', 'Đoạn nào trên hàng|phím là của nước đây?'],
    ],
    6: [
        ['tc', 'word', '6FF2B0', 'Đến lượt con tàu.'],
        ['tc', 'word', '6FF2B0', 'Khi vệ tinh bay qua,'],
        ['tc', 'word', '6FF2B0', 'nhóm dưới biển|có thể đo ánh sáng|*ngay ở gần mặt nước'],
        ['tc', 'word', '6FF2B0', 'rồi so với kết quả|đã xử lý từ trên cao.'],
        ['tc', 'word', '6FF2B0', 'Nếu cách tính bỏ ảnh hưởng|của khí quyển làm đúng việc,'],
        ['tc', 'word', '6FF2B0', 'hai bên phải kể|được những câu chuyện|*phù hợp với nhau.'],
        ['tc', 'word', '6FF2B0', 'Đợi lâu quá,|dòng chảy có thể'],
        ['tc', 'word', '6FF2B0', 'đã đưa một khối nước|khác tới đúng chỗ này.'],
    ],
    7: [
        ['tc', 'word', '6FF2B0', 'Còn chai nước giải quyết|nửa sau của bài toán.'],
        ['tc', 'word', '6FF2B0', 'Ta mang mẫu đi xem|*bên trong có những gì,'],
        ['tc', 'word', '6FF2B0', 'rồi kiểm tra cách suy từ màu|ra thành phần của nước.'],
        ['tc', 'word', '6FF2B0', 'Trên hành trình|quanh châu Phi,'],
        ['tc', 'word', '6FF2B0', 'nhóm khảo sát đã có|*những điểm đo|lúc vệ tinh đi qua,'],
        ['tc', 'word', '6FF2B0', 'đồng thời lấy mẫu|dọc đường tàu chạy.'],
        ['tc', 'word', '6FF2B0', 'Một vài điểm riêng lẻ khó|đại diện cho cả đại dương.'],
    ],
    8: [
        ['tc', 'word', '6FF2B0', 'Lúc đầu mình cứ|tưởng đã có vệ tinh'],
        ['tc', 'word', '6FF2B0', 'thì mang tàu ra đây|làm gì cho phí công.'],
        ['tc', 'word', '6FF2B0', 'Chai nước|của mình chỉ kể'],
        ['tc', 'word', '6FF2B0', 'được chuyện của|*đúng nơi, đúng lúc|lấy mẫu.'],
        ['tc', 'word', '6FF2B0', 'Nếu đã kiểm xem cách đọc|màu đáng tin đến đâu,'],
        ['tc', 'word', '6FF2B0', 'chiếc máy trên trời|mới giúp ta theo dõi'],
        ['tc', 'word', '6FF2B0', 'cả những vùng biển con tàu|*chưa ghé.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: []}
CANH = [
    (1, 'cui_xuong_lay_mau', khung1, 8.283333333333333, False, False),
    (2, 'hen_voi_may_anh_tren_cao', khung2, 10.133333333333333, 0.2, False),
    (3, 'hang_phim_buoc_song', khung3, 20.316666666666666, 0.2, False),
    (4, 'sac_to_lay_bot_anh_sang', khung4, 20.5, 0.2, False),
    (5, 'qua_lop_khi_quyen', khung5, 20.8, 0.2, False),
    (6, 'do_cung_luc', khung6, 19.966666666666665, 0.2, False),
    (7, 'chai_nuoc_va_ban_do', khung7, 20.233333333333334, 0.2, False),
    (8, 'vung_bien_tau_chua_ghe', khung8, 17.283333333333335, 0.2, False),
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
    "nhac": dict(mood={1: 'nhe_nhang', 2: 'nhe_nhang', 3: 'nhe_nhang', 4: 'nhe_nhang', 5: 'nhe_nhang', 6: 'nhe_nhang', 7: 'nhe_nhang', 8: 'nhe_nhang'}, duck_db=-12, chuyen_giong=0, seed=1702),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'Mình mượn', 'pop', -37, 'chai hiện ra'),
        _cue(1, 'nhìn đồng hồ', 'glass_ping', -37, 'dừng lại'),
        _cue(2, 'Hôm nay', 'whoosh', -37, 'kéo lên cao'),
        _cue(2, 'đang bay', 'shimmer', -37, 'vệt quét'),
        _cue(3, 'ba nhóm', 'pop', -37, 'ba ô màu'),
        _cue(3, 'hơn hai trăm', 'shimmer', -36, 'phím mở ra'),
        _cue(3, 'Mình sẽ trải', 'swish', -37, 'hàng phím trải dài'),
        _cue(4, 'Trong nước có', 'bubble', -37, 'phù du trôi vào'),
        _cue(4, 'lấy đi', 'swish', -38, 'phím tụt'),
        _cue(4, 'lộ ra', 'glass_ping', -37, 'chỗ khác biệt'),
        _cue(5, 'một hạt bùn', 'pop', -38, 'hạt bùn'),
        _cue(5, 'Chưa hết', 'whoosh', -38, 'lên lớp khí'),
        _cue(5, 'Đoạn nào', 'glass_ping', -37, 'hàng phím lẫn'),
        _cue(6, 'Đến lượt', 'pop', -37, 'tàu vào'),
        _cue(6, 'hai bên phải', 'glass_ping', -36, 'hai đường khớp'),
        _cue(6, 'Đợi lâu', 'swish', -37, 'nước trôi đi'),
        _cue(7, 'Còn chai', 'bubble', -37, 'chai nước'),
        _cue(7, 'Trên hành trình', 'reveal', -37, 'bản đồ'),
        _cue(7, 'Một vài điểm', 'pop', -37, 'khoanh một điểm'),
        _cue(8, 'Chai nước', 'pop', -37, 'một chấm lấy mẫu'),
        _cue(8, 'Nếu đã kiểm', 'reveal', -37, 'mở ảnh vệ tinh'),
        _cue(8, 'chưa ghé', 'glass_ping', -35, 'vùng xa sáng lên'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
