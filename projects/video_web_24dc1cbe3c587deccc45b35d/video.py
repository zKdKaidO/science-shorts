"""Tấm lụa mỏng làm phòng yên hơn bằng cách rung hay đứng im?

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

TEN = 'Tấm lụa mỏng làm phòng yên hơn bằng cách rung hay đứng im?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FFC2D9', 'Bên kia tấm rèm, người hàng|xóm đang tập đi tập lại|*đúng một nốt đàn.'],
        ['tc', 'word', 'FFC2D9', 'Mình có một mảnh lụa mỏng|đến mức bạn dễ dàng cuộn|*gọn trong bàn tay.'],
    ],
    2: [
        ['tc', 'word', 'FFC2D9', 'Nếu muốn bên này bớt ồn,|bạn sẽ làm cho mảnh lụa|*rung theo tiếng đàn,'],
        ['tc', 'word', 'FFC2D9', 'hay tìm cách|giữ nó đứng im?'],
        ['tc', 'word', 'FFC2D9', 'Điều thú vị|là có một nhóm đã|*thử cả hai cách'],
        ['tc', 'word', 'FFC2D9', 'trên cùng|một loại vải.'],
    ],
    3: [
        ['tc', 'word', 'FFC2D9', 'Mình vẽ một chiếc loa|nhìn nghiêng.'],
        ['tc', 'word', 'FFC2D9', 'Bật một nốt trầm|rồi cho chạy chậm,'],
        ['tc', 'word', 'FFC2D9', 'bạn nhìn thấy|*màng loa rung.'],
        ['tc', 'word', 'FFC2D9', 'Màng đi ra, đẩy|lớp không khí gần nó.'],
        ['tc', 'word', 'FFC2D9', 'Màng lùi lại,|áp suất ở đó hạ xuống.'],
        ['tc', 'word', 'FFC2D9', 'Những lần nén rồi giãn|truyền tới tai bạn.'],
        ['tc', 'word', 'FFC2D9', 'Vậy nếu có thể điều khiển|cho một tấm vải rung,'],
        ['tc', 'word', 'FFC2D9', 'ta có thêm|*một cái loa.'],
    ],
    4: [
        ['tc', 'word', 'FFC2D9', 'Để làm được việc ấy,|nhóm nghiên cứu khâu vào vải'],
        ['tc', 'word', 'FFC2D9', '*một sợi đặc biệt|có thể đổi hình|khi nhận tín hiệu điện.'],
        ['tc', 'word', 'FFC2D9', 'Giờ mình chọn|một chỗ đặt micro.'],
        ['tc', 'word', 'FFC2D9', 'Đúng khi tiếng đàn làm|áp suất ở đây nhích lên,'],
        ['tc', 'word', 'FFC2D9', 'mình cho tấm vải tạo|một thay đổi kéo nó xuống.'],
        ['tc', 'word', 'FFC2D9', 'Nếu hai phần|vừa khéo bù nhau,'],
        ['tc', 'word', 'FFC2D9', 'tiếng đàn tại micro sẽ|*nhỏ hẳn đi.'],
    ],
    5: [
        ['tc', 'word', 'FFC2D9', 'Mình|*nhích micro sang|bên cạnh nhé. Đường'],
        ['tc', 'word', 'FFC2D9', 'từ đàn tới micro|và đường từ vải'],
        ['tc', 'word', 'FFC2D9', 'tới micro thay đổi|khác nhau.'],
        ['tc', 'word', 'FFC2D9', 'Lúc này hai đợt sóng'],
        ['tc', 'word', 'FFC2D9', 'có thể tới|*chẳng còn đúng nhịp|để bù nhau nữa.'],
        ['tc', 'word', 'FFC2D9', 'Bạn bắt đầu thấy|vì sao làm yên'],
        ['tc', 'word', 'FFC2D9', 'một chỗ ngay cạnh tai dễ|hơn chuyện mời cả nhà ngồi'],
        ['tc', 'word', 'FFC2D9', 'bất cứ đâu trong phòng|mà vẫn được yên.'],
    ],
    6: [
        ['tc', 'word', 'FFC2D9', 'Bây giờ nhìn|lại tấm rèm ngăn phòng.'],
        ['tc', 'word', 'FFC2D9', 'Tiếng đàn bên kia|đập vào làm vải rung.'],
        ['tc', 'word', 'FFC2D9', 'Mặt vải đang rung lại|*đẩy không khí bên này,'],
        ['tc', 'word', 'FFC2D9', 'truyền một phần|âm tới mình.'],
        ['tc', 'word', 'FFC2D9', 'Vậy thay vì dùng tấm|vải để gửi thêm một âm'],
        ['tc', 'word', 'FFC2D9', 'tới từng chiếc ghế,|ta có thể|*can thiệp ngay lúc'],
        ['tc', 'word', 'FFC2D9', 'nó sắp đẩy không khí|bên này hay không?'],
    ],
    7: [
        ['tc', 'word', 'FFC2D9', 'Lần thứ hai, người ta điều|khiển sợi đặc biệt theo cách'],
        ['tc', 'word', 'FFC2D9', '*chống lại chính rung động|mà âm tới gây|ra trên mặt vải.'],
        ['tc', 'word', 'FFC2D9', 'Mảnh lụa|được giữ yên hơn,'],
        ['tc', 'word', 'FFC2D9', 'một phần âm|bị phản xạ trở lại.'],
        ['tc', 'word', 'FFC2D9', 'Trong phép thử với lụa, mức|truyền âm có thể giảm tới'],
        ['tc', 'word', 'FFC2D9', '*bảy mươi lăm phần trăm.|Con số ấy|không có nghĩa tai'],
        ['tc', 'word', 'FFC2D9', 'mình thấy mọi tiếng|nhỏ đi từng ấy.'],
    ],
    8: [
        ['tc', 'word', 'FFC2D9', 'Mình trả chiếc micro|về chỗ chiếc ghế ban đầu.'],
        ['tc', 'word', 'FFC2D9', 'Nếu chỉ muốn ở đây thật yên|khi nốt đàn ấy vang lên,'],
        ['tc', 'word', 'FFC2D9', 'ta có thể|*cho tấm lụa hát cùng,|đúng lúc để hai âm bù nhau.'],
        ['tc', 'word', 'FFC2D9', 'Còn khi muốn ngăn tiếng|đi xuyên qua tấm vải,'],
        ['tc', 'word', 'FFC2D9', 'có lúc việc tinh tế|nhất cái sợi biết rung'],
        ['tc', 'word', 'FFC2D9', 'kia làm được lại là giúp|cả tấm lụa|*đứng im.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: ['bảy mươi lăm', 'phần trăm'], 8: []}
CANH = [
    (1, 'ben_kia_rem', khung1, 8.666666666666666, False, False),
    (2, 'hai_cua_so', khung2, 10.583333333333334, 0.2, False),
    (3, 'man_loa', khung3, 18.816666666666666, 0.2, False),
    (4, 'soi_va_micro', khung4, 19.55, 0.2, False),
    (5, 'nhich_micro', khung5, 18.933333333333334, 0.2, False),
    (6, 'vai_truyen_am', khung6, 18.083333333333332, 0.2, False),
    (7, 'giu_lua_dung_yen', khung7, 19.866666666666667, 0.2, False),
    (8, 'hat_cung_hay_dung_im', khung8, 18.966666666666665, 0.2, False),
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
    "nhac": dict(mood={1: 'nhe_nhang', 2: 'nhe_nhang', 3: 'nhe_nhang', 4: 'nhe_nhang', 5: 'nhe_nhang', 6: 'nhe_nhang', 7: 'nhe_nhang', 8: 'nhe_nhang'}, duck_db=-12, chuyen_giong=0, seed=1258),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'đúng một nốt', 'glass_ping', -35, 'phím đàn nhấn'),
        _cue(1, 'cuộn gọn', 'swish', -36, 'mảnh lụa cuộn lại'),
        _cue(2, 'rung theo', 'shimmer', -37, 'lụa bắt đầu rung'),
        _cue(2, 'giữ nó', 'thud', -37, 'lụa đứng im'),
        _cue(3, 'nhìn thấy', 'thud', -36, 'màng loa nhịp ra'),
        _cue(3, 'đẩy lớp', 'whoosh', -38, 'không khí bị đẩy'),
        _cue(3, 'ta có thêm', 'reveal', -36, 'tấm lụa thay màng loa'),
        _cue(4, 'đổi hình', 'crackle', -38, 'sợi co giãn'),
        _cue(4, 'đặt micro', 'pop', -36, 'micro đặt xuống'),
        _cue(4, 'tiếng đàn tại', 'shimmer', -37, 'đường tổng phẳng lại'),
        _cue(5, 'nhích micro', 'swish', -35, 'micro trượt đi'),
        _cue(5, 'hai đợt', 'shimmer', -37, 'hai đợt sóng'),
        _cue(5, 'mời cả nhà', 'pop', -37, 'các ghế hiện ra'),
        _cue(6, 'đập vào', 'thud', -36, 'sóng chạm rèm'),
        _cue(6, 'can thiệp', 'glass_ping', -36, 'vòng ngắm khóa mặt rèm'),
        _cue(7, 'chống lại', 'crackle', -38, 'sợi đẩy ngược'),
        _cue(7, 'một phần âm', 'whoosh', -37, 'sóng dội về'),
        _cue(7, 'bảy mươi', 'glass_ping', -35, 'mức truyền âm giảm'),
        _cue(8, 'nốt đàn ấy', 'glass_ping', -36, 'nốt đàn vang'),
        _cue(8, 'hát cùng', 'shimmer', -37, 'lụa rung bù'),
        _cue(8, 'giúp cả', 'swish', -38, 'lụa đứng im'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
