"""Xây xong một bức tường kính, có thể tháo ra xây thành đường cong không?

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

TEN = 'Xây xong một bức tường kính, có thể tháo ra xây thành đường cong không?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FFB45C', 'Khi phá một bức tường|để chuyển cửa sang chỗ khác,'],
        ['tc', 'word', 'FFB45C', 'bạn thường|giữ lại được bao nhiêu|*viên gạch nguyên lành?'],
        ['tc', 'word', 'FFB45C', 'Mình có một bức|tường còn khó xử hơn.'],
    ],
    2: [
        ['tc', 'word', 'FFB45C', 'Gạch của nó|*làm bằng thủy tinh.'],
        ['tc', 'word', 'FFB45C', 'Mà lần này người ta|muốn lấy xuống từng viên,'],
        ['tc', 'word', 'FFB45C', 'chuyển sang sân bên|kia rồi dựng lại thành|*một bức tường cong.'],
        ['tc', 'word', 'FFB45C', 'Bạn sẽ bắt đầu|tháo từ đâu?'],
    ],
    3: [
        ['tc', 'word', 'FFB45C', 'Thử nhìn từ trên|xuống trước đã.'],
        ['tc', 'word', 'FFB45C', 'Mỗi viên trông giống|*một con số tám,'],
        ['tc', 'word', 'FFB45C', 'hai đầu tròn nối|với nhau ở chỗ thắt giữa.'],
        ['tc', 'word', 'FFB45C', 'Trên mặt|có hai chốt tròn.'],
        ['tc', 'word', 'FFB45C', 'Mình đặt viên thứ|hai chồng lệch lên,'],
        ['tc', 'word', 'FFB45C', 'cho một đầu ăn|vào chốt của viên dưới.'],
        ['tc', 'word', 'FFB45C', 'Đẩy ngang,|viên trên bị giữ lại.'],
        ['tc', 'word', 'FFB45C', 'Nhấc thẳng lên,|hai viên lại tách rời,|*vẫn còn nguyên hình.'],
    ],
    4: [
        ['tc', 'word', 'FFB45C', 'Giờ giữ một đầu ở chỗ vừa|gài rồi xoay nhẹ đầu kia.'],
        ['tc', 'word', 'FFB45C', 'Chính hai đầu tròn|cho phép mình'],
        ['tc', 'word', 'FFB45C', '*đổi hướng từng chút|ở mỗi mối ghép.'],
        ['tc', 'word', 'FFB45C', 'Một chỗ chỉ lệch|đi một góc nhỏ,'],
        ['tc', 'word', 'FFB45C', 'nhưng khi nối thêm|nhiều viên, cả hàng đã|*ôm thành một đường cong.'],
        ['tc', 'word', 'FFB45C', 'Bạn cũng có thể thử|xếp những mảnh bìa'],
        ['tc', 'word', 'FFB45C', 'có hai đầu tròn trên mặt|bàn để nhìn ra cách ấy.'],
    ],
    5: [
        ['tc', 'word', 'FFB45C', 'Làm ra một viên|kính có đường đi'],
        ['tc', 'word', 'FFB45C', 'vòng vèo như vậy|bằng cách nào?'],
        ['tc', 'word', 'FFB45C', 'Trong chiếc máy in|của nhóm nghiên cứu có|*một lò làm nóng thủy tinh.'],
        ['tc', 'word', 'FFB45C', 'Khi vật liệu đủ mềm|để chảy qua đầu in,'],
        ['tc', 'word', 'FFB45C', 'đầu in đi|theo một đường'],
        ['tc', 'word', 'FFB45C', 'đã định rồi đặt thêm|lớp mới lên trên.'],
        ['tc', 'word', 'FFB45C', 'Bạn để ý những|*đường gờ nhỏ'],
        ['tc', 'word', 'FFB45C', 'chạy vòng|quanh thành viên gạch,'],
        ['tc', 'word', 'FFB45C', 'mỗi đường ghi|lại một lượt đi.'],
    ],
    6: [
        ['tc', 'word', 'FFB45C', 'Nhưng nếu đem hai mặt kính|cứng tì trực tiếp lên nhau,'],
        ['tc', 'word', 'FFB45C', 'một chỗ gồ nhỏ có thể|*bị ép rất mạnh.'],
        ['tc', 'word', 'FFB45C', 'Người ta đặt|thêm vật liệu'],
        ['tc', 'word', 'FFB45C', 'ở giữa để hạn chế|trầy xước và nứt.'],
        ['tc', 'word', 'FFB45C', 'Lớp ngăn ấy|*còn phải lấy ra được.'],
        ['tc', 'word', 'FFB45C', 'Nếu dán chết mọi|thứ với nhau,'],
        ['tc', 'word', 'FFB45C', 'công sức làm|hai cái chốt để hôm'],
        ['tc', 'word', 'FFB45C', 'sau tháo bức tường|lại thành công cốc.'],
    ],
    7: [
        ['tc', 'word', 'FFB45C', 'Đến phép thử|mình lo nhất.'],
        ['tc', 'word', 'FFB45C', 'Họ đặt viên gạch|vào máy và ép.'],
        ['tc', 'word', 'FFB45C', '*Mẫu tốt nhất,|có phần khóa được chế tạo|riêng rồi gắn vào viên in,'],
        ['tc', 'word', 'FFB45C', 'chịu được áp suất nén'],
        ['tc', 'word', 'FFB45C', 'tương đương những|*khối bê tông|dùng để so sánh.'],
        ['tc', 'word', 'FFB45C', 'Bạn vẫn cần những thử|nghiệm khác nếu muốn biết'],
        ['tc', 'word', 'FFB45C', 'cả bức tường chịu được cú va|ngang hay gió lớn đến đâu.'],
    ],
    8: [
        ['tc', 'word', 'FFB45C', 'Trở về khoảng sân|ban đầu,'],
        ['tc', 'word', 'FFB45C', 'mình sẽ thử nhấc|viên trên cùng trước.'],
        ['tc', 'word', 'FFB45C', 'Thường nhắc đến tái|chế thủy tinh, ta nghĩ'],
        ['tc', 'word', 'FFB45C', 'tới cảnh chai lọ bị đập|nhỏ rồi đưa vào lò nấu lại.'],
        ['tc', 'word', 'FFB45C', 'Ở đây, nếu tháo ra mà|các viên vẫn còn dùng tốt,'],
        ['tc', 'word', 'FFB45C', 'mình có thể|*để cái lò nghỉ|thêm một lượt.'],
        ['tc', 'word', 'FFB45C', 'Vật liệu đổi|từ bức tường thẳng'],
        ['tc', 'word', 'FFB45C', 'thành bức tường cong|chỉ bằng cách|*đổi vị trí.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: []}
CANH = [
    (1, 'pha_tuong', khung1, 8.466666666666667, False, False),
    (2, 'sang_san_ben', khung2, 10.466666666666667, 0.2, False),
    (3, 'hinh_so_tam', khung3, 19.05, 0.2, False),
    (4, 'xoay_tung_chut', khung4, 19.966666666666665, 0.2, False),
    (5, 'may_in_kinh', khung5, 20.85, 0.2, False),
    (6, 'lop_ngan', khung6, 18.433333333333334, 0.2, False),
    (7, 'may_nen', khung7, 19.333333333333332, 0.2, False),
    (8, 'thang_thanh_cong', khung8, 21.333333333333332, 0.2, False),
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
    "nhac": dict(mood={1: 'nhe_nhang', 2: 'nhe_nhang', 3: 'nhe_nhang', 4: 'nhe_nhang', 5: 'nhe_nhang', 6: 'nhe_nhang', 7: 'nhe_nhang', 8: 'nhe_nhang'}, duck_db=-12, chuyen_giong=0, seed=925),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'phá một', 'thud', -32, 'búa đập vào tường'),
        _cue(1, 'Mình có', 'glass_ping', -34, 'tường kính hiện ra'),
        _cue(2, 'lấy xuống', 'swish', -35, 'viên gạch nhấc lên'),
        _cue(2, 'dựng lại', 'pop', -35, 'viên gạch đặt xuống'),
        _cue(3, 'hai chốt', 'pop', -35, 'hai chốt sáng lên'),
        _cue(3, 'Mình đặt', 'thud', -35, 'viên trên ăn vào chốt'),
        _cue(3, 'Nhấc thẳng', 'swish', -35, 'viên trên nhấc lên'),
        _cue(4, 'xoay nhẹ', 'swish', -35, 'viên gạch xoay'),
        _cue(4, 'nối thêm', 'shimmer', -36, 'các viên nối thành hàng'),
        _cue(4, 'mảnh bìa', 'pop', -36, 'gạch hóa mảnh bìa'),
        _cue(5, 'một lò', 'whoosh', -37, 'lò rực lên'),
        _cue(5, 'đặt thêm', 'shimmer', -37, 'lớp mới đặt lên'),
        _cue(5, 'Bạn để ý', 'glass_ping', -36, 'vệt sáng chạy theo gờ'),
        _cue(6, 'bị ép', 'crackle', -34, 'vết nứt chớm'),
        _cue(6, 'Người ta đặt', 'swish', -35, 'lớp đệm chen vào'),
        _cue(6, 'lấy ra', 'swish', -36, 'lớp đệm rút ra'),
        _cue(7, 'và ép', 'thud', -34, 'bàn ép hạ xuống'),
        _cue(7, 'tương đương', 'glass_ping', -36, 'hai mức nén ngang nhau'),
        _cue(7, 'cú va', 'whoosh', -36, 'mũi tên va ngang'),
        _cue(8, 'bị đập', 'crackle', -33, 'chai vỡ'),
        _cue(8, 'để cái lò', 'whoosh', -38, 'lửa lò hạ xuống'),
        _cue(8, 'Vật liệu đổi', 'shimmer', -36, 'các viên đổi chỗ'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
