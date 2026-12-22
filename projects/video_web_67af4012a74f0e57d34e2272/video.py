"""Năm mươi tư mái chèo tí hon đổi chiều nước bằng cách đổi nhịp ra sao?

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

TEN = 'Năm mươi tư mái chèo tí hon đổi chiều nước bằng cách đổi nhịp ra sao?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FF8A3D', 'Mình thả một chấm màu cạnh|hàng mái chèo rất nhỏ này.'],
        ['tc', 'word', 'FF8A3D', 'Chúng quạt nước|rồi lại về đúng chỗ cũ,'],
        ['tc', 'word', 'FF8A3D', 'còn chấm màu cứ|*nhích dần sang phải.'],
        ['tc', 'word', 'FF8A3D', 'Bây giờ mình|*đổi nhiệt độ.'],
    ],
    2: [
        ['tc', 'word', 'FF8A3D', 'Chẳng có ai xoay|cả con thuyền lại,'],
        ['tc', 'word', 'FF8A3D', 'thế mà chấm màu đã|*bắt đầu đi sang trái.'],
        ['tc', 'word', 'FF8A3D', 'Thật ra ở đây đến cái thuyền|cũng chẳng có.'],
        ['tc', 'word', 'FF8A3D', 'Cả hàng chèo|*nằm trên một con chip.'],
    ],
    3: [
        ['tc', 'word', 'FF8A3D', 'Bạn thử đưa một tấm|thẻ tới rồi kéo lùi'],
        ['tc', 'word', 'FF8A3D', 'lại theo đúng|con đường vừa đi.'],
        ['tc', 'word', 'FF8A3D', 'Ở kích thước|quen thuộc,'],
        ['tc', 'word', 'FF8A3D', 'nước có thể còn cuộn đi|khá lâu sau khi tay dừng.'],
        ['tc', 'word', 'FF8A3D', 'Nhưng thu nhỏ|xuống tới thang'],
        ['tc', 'word', 'FF8A3D', 'của những mái chèo này,|*tác dụng của độ nhớt|lấn át quán tính.'],
        ['tc', 'word', 'FF8A3D', 'Đẩy nước đi rồi làm ngược y|hệt rất dễ kéo nước trở lại,'],
        ['tc', 'word', 'FF8A3D', '*phí mất cả|một nhịp chèo.'],
    ],
    4: [
        ['tc', 'word', 'FF8A3D', 'Một sinh vật nhỏ sống|trong nước đã có cách'],
        ['tc', 'word', 'FF8A3D', 'tránh chuyện đó.|Trên người trùng giày có|*rất nhiều lông chuyển.'],
        ['tc', 'word', 'FF8A3D', 'Bạn nhìn|một chiếc thôi.'],
        ['tc', 'word', 'FF8A3D', 'Lúc quạt,|nó vươn ra đẩy nước.'],
        ['tc', 'word', 'FF8A3D', 'Khi thu về,'],
        ['tc', 'word', 'FF8A3D', 'nó có thể cong xuống,|đi sát thân hơn.'],
        ['tc', 'word', 'FF8A3D', 'Cùng trở lại đúng'],
        ['tc', 'word', 'FF8A3D', 'điểm xuất phát mà|*đường đi và đường về|khác nhau.'],
        ['tc', 'word', 'FF8A3D', 'Dòng nước vì thế có thể|dịch được theo một chiều.'],
    ],
    5: [
        ['tc', 'word', 'FF8A3D', 'Nhóm kỹ sư ở Cornell|mượn ý tưởng này,'],
        ['tc', 'word', 'FF8A3D', 'thay một chiếc lông mềm bằng|*một mái chèo có hai khớp.'],
        ['tc', 'word', 'FF8A3D', 'Mình tô khớp gốc màu vàng,|khớp trên màu xanh.'],
        ['tc', 'word', 'FF8A3D', 'Gập khớp vàng trước|rồi tới khớp xanh,'],
        ['tc', 'word', 'FF8A3D', 'sau đó mở lần lượt,'],
        ['tc', 'word', 'FF8A3D', 'đầu mái chèo vẽ|ra một vòng nhỏ.'],
        ['tc', 'word', 'FF8A3D', 'Đổi thứ tự, đầu chèo có thể|đi quanh cái vòng ấy theo|*chiều ngược lại.'],
    ],
    6: [
        ['tc', 'word', 'FF8A3D', 'Nhưng một mái chèo|quá bé.'],
        ['tc', 'word', 'FF8A3D', 'Họ đặt tới|*năm mươi tư chiếc|trên cùng một dãy.'],
        ['tc', 'word', 'FF8A3D', 'Giờ mình cần một người|giữ nhịp cho khớp vàng'],
        ['tc', 'word', 'FF8A3D', 'và một người giữ|nhịp cho khớp xanh.'],
        ['tc', 'word', 'FF8A3D', 'Trên con chip,'],
        ['tc', 'word', 'FF8A3D', 'hai mạch điện gửi|những xung nhỏ cho nhau,'],
        ['tc', 'word', 'FF8A3D', 'nhờ vậy chúng giữ|được cùng tốc độ lặp lại,'],
        ['tc', 'word', 'FF8A3D', 'trong khi một bên|đi sau bên kia|*một phần tư vòng.'],
    ],
    7: [
        ['tc', 'word', 'FF8A3D', 'Bạn thử đếm|*một, hai, ba, bốn.'],
        ['tc', 'word', 'FF8A3D', 'Cứ đến một thì bên|vàng làm việc,'],
        ['tc', 'word', 'FF8A3D', 'tới hai bên|xanh mới theo.'],
        ['tc', 'word', 'FF8A3D', 'Điều đặc biệt là mạch|còn nhạy với nhiệt độ.'],
        ['tc', 'word', 'FF8A3D', 'Khi điều kiện|đổi qua ngưỡng,'],
        ['tc', 'word', 'FF8A3D', 'thứ tự điều khiển|hai khớp thay đổi.'],
        ['tc', 'word', 'FF8A3D', 'Cả dãy chuyển sang quạt|nước theo chiều ngược lại.'],
        ['tc', 'word', 'FF8A3D', 'Thứ bạn thấy ngoài|màn hình là chấm màu|*bỗng quay đầu.'],
    ],
    8: [
        ['tc', 'word', 'FF8A3D', 'Đến đây mình mới thấy|con chip làm được một việc'],
        ['tc', 'word', 'FF8A3D', 'khá giống lúc bạn|đứng bên vòi nước,'],
        ['tc', 'word', 'FF8A3D', '*vừa đưa tay thử nóng lạnh|vừa chỉnh dòng chảy.'],
        ['tc', 'word', 'FF8A3D', 'Nó nhận ra nhiệt độ|xung quanh,'],
        ['tc', 'word', 'FF8A3D', 'rồi chuyển chất lỏng|từ vùng này qua vùng khác,'],
        ['tc', 'word', 'FF8A3D', 'làm thay đổi chính|nơi nó đang đo.'],
        ['tc', 'word', 'FF8A3D', 'Và để đổi hướng,'],
        ['tc', 'word', 'FF8A3D', 'cả năm mươi tư mái|chèo chỉ cần đổi xem|*khớp nào đi trước.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: [], 6: ['năm mươi tư'], 7: [], 8: []}
CANH = [
    (1, 'cham_mau_sang_phai', khung1, 10.416666666666666, False, False),
    (2, 'sang_trai_tren_chip', khung2, 10.233333333333333, 0.2, False),
    (3, 'di_roi_ve_y_het', khung3, 20.3, 0.2, False),
    (4, 'long_trung_giay', khung4, 21.233333333333334, 0.2, False),
    (5, 'hai_khop', khung5, 19.65, 0.2, False),
    (6, 'hai_nguoi_giu_nhip', khung6, 19.466666666666665, 0.2, False),
    (7, 'dem_mot_hai_ba_bon', khung7, 20.066666666666666, 0.2, False),
    (8, 'khop_nao_di_truoc', khung8, 20.183333333333334, 0.2, False),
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
    "nhac": dict(mood={1: 'khong_gian', 2: 'khong_gian', 3: 'khong_gian', 4: 'khong_gian', 5: 'khong_gian', 6: 'khong_gian', 7: 'khong_gian', 8: 'khong_gian'}, duck_db=-12, chuyen_giong=0, seed=1443),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 0.4, 'bubble', -36, 'chấm màu thả xuống'),
        _cue(1, 'đổi nhiệt', 'reveal', -37, 'nền ấm lên'),
        _cue(2, 'đi sang trái', 'swish', -37, 'chấm đổi chiều'),
        _cue(2, 'Cả hàng chèo', 'whoosh', -37, 'máy lùi ra'),
        _cue(3, 'đưa một tấm', 'swish', -35, 'thẻ đẩy nước'),
        _cue(3, 'thu nhỏ', 'whoosh', -37, 'thu nhỏ dần'),
        _cue(3, 'phí mất', 'thud', -37, 'chấm về vạch cũ'),
        _cue(4, 'Bạn nhìn', 'reveal', -37, 'phóng vào một lông'),
        _cue(4, 'Lúc quạt', 'swish', -36, 'nhịp quạt'),
        _cue(4, 'Khi thu', 'swish', -39, 'nhịp thu'),
        _cue(5, 'tô khớp gốc', 'pop', -36, 'khớp vàng sáng'),
        _cue(5, 'khớp trên', 'pop', -37, 'khớp xanh sáng'),
        _cue(5, 'Đổi thứ tự', 'swish', -36, 'vòng đổi chiều'),
        _cue(6, 'Họ đặt', 'shimmer', -37, 'cả dãy hiện ra'),
        _cue(6, 'hai mạch điện', 'pop', -37, 'hai mạch nối'),
        _cue(6, 'đi sau bên kia', 'glass_ping', -36, 'cung một phần tư sáng'),
        _cue(7, 'đếm một', 'pop', -37, 'phách một'),
        _cue(7, 'qua ngưỡng', 'glass_ping', -36, 'vượt ngưỡng nhiệt'),
        _cue(7, 'chấm màu bỗng', 'swish', -36, 'chấm quay đầu'),
        _cue(8, 'bên vòi nước', 'bubble', -36, 'nước chảy'),
        _cue(8, 'Nó nhận ra', 'reveal', -37, 'sang con chip'),
        _cue(8, 'khớp nào', 'glass_ping', -35, 'hai khớp sáng'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
