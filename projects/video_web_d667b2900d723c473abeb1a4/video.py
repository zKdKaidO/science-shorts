"""Hai chiếc đồng hồ cách nhau một milimét, chiếc nào đi trước?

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

TEN = 'Hai chiếc đồng hồ cách nhau một milimét, chiếc nào đi trước?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FFCF70', 'Mình đặt hai chiếc đồng|hồ giống nhau lên bàn,'],
        ['tc', 'word', 'FFCF70', 'chỉnh cho cùng giờ.'],
        ['tc', 'word', 'FFCF70', 'Mình lót một miếng bìa dày|*đúng một milimét|dưới chân chiếc bên trái.'],
    ],
    2: [
        ['tc', 'word', 'FFCF70', 'Từ giờ,|*chiếc nào sẽ đi nhanh hơn?'],
        ['tc', 'word', 'FFCF70', 'Hai chiếc đồng hồ càng tốt,|câu hỏi này càng thú vị.'],
    ],
    3: [
        ['tc', 'word', 'FFCF70', 'Nếu bạn chọn chiếc nằm|cao hơn, bạn đã|*đoán giống Einstein.'],
        ['tc', 'word', 'FFCF70', 'Gần mặt đất,'],
        ['tc', 'word', 'FFCF70', 'hai chiếc đồng hồ được giữ|yên ở hai độ cao khác nhau,'],
        ['tc', 'word', 'FFCF70', 'chiếc ở trên tích lũy|*thêm được một chút thời gian|so với chiếc ở dưới.'],
        ['tc', 'word', 'FFCF70', 'Nhưng bạn cứ để chúng|trên bàn cả ngày,'],
        ['tc', 'word', 'FFCF70', 'mắt mình chẳng|tài nào bắt gặp'],
        ['tc', 'word', 'FFCF70', 'hai chiếc kim giây|tách nhau ra.'],
    ],
    4: [
        ['tc', 'word', 'FFCF70', 'Thử đổi miếng bìa|lấy một ngọn núi.'],
        ['tc', 'word', 'FFCF70', 'Muốn đưa một vật|từ chân núi lên đỉnh,'],
        ['tc', 'word', 'FFCF70', 'ta phải cung cấp|*năng lượng nâng nó lên.'],
        ['tc', 'word', 'FFCF70', 'Người ta dùng|một đại lượng gọi là|*thế hấp dẫn'],
        ['tc', 'word', 'FFCF70', 'để mô tả sự khác nhau|giữa hai vị trí ấy,'],
        ['tc', 'word', 'FFCF70', 'tính trên cùng|một đơn vị khối lượng.'],
        ['tc', 'word', 'FFCF70', 'Theo Einstein,'],
        ['tc', 'word', 'FFCF70', 'chính sự chênh lệch|này còn liên quan đến|*nhịp thời gian.'],
    ],
    5: [
        ['tc', 'word', 'FFCF70', 'Vậy có phải người|trên núi sẽ thấy'],
        ['tc', 'word', 'FFCF70', 'kim giây của mình|chạy hối hả hơn?'],
        ['tc', 'word', 'FFCF70', 'Nếu ngồi ngay cạnh|đồng hồ, bạn|*vẫn thấy mọi thứ bình thường.'],
        ['tc', 'word', 'FFCF70', 'Muốn phát hiện|chênh lệch phải có cách'],
        ['tc', 'word', 'FFCF70', '*so nhịp của hai nơi|với nhau.'],
        ['tc', 'word', 'FFCF70', 'Và khi đưa hai nơi về cách|nhau chỉ một milimét,'],
        ['tc', 'word', 'FFCF70', 'mình cần thứ|đều đặn và tinh'],
        ['tc', 'word', 'FFCF70', 'hơn rất nhiều so|với một chiếc kim giây.'],
    ],
    6: [
        ['tc', 'word', 'FFCF70', 'Trong một chiếc đồng|hồ nguyên tử quang học,'],
        ['tc', 'word', 'FFCF70', 'người ta dùng|một chuyển đổi'],
        ['tc', 'word', 'FFCF70', 'rất xác định của nguyên|tử làm chuẩn để chỉnh|*nhịp ánh sáng laser.'],
        ['tc', 'word', 'FFCF70', 'Nhóm ở Mỹ đã làm|một việc rất khéo.'],
        ['tc', 'word', 'FFCF70', 'Họ giữ một đám|nguyên tử cực lạnh,'],
        ['tc', 'word', 'FFCF70', 'rồi so|*phần trên với phần dưới|của chính đám ấy.'],
        ['tc', 'word', 'FFCF70', 'Nhiều tác động chung|lên cả hai phần'],
        ['tc', 'word', 'FFCF70', 'nhờ vậy ít làm|rối phép so hơn.'],
    ],
    7: [
        ['tc', 'word', 'FFCF70', 'Họ đo được sự khác|biệt đúng chiều dự đoán'],
        ['tc', 'word', 'FFCF70', 'ngay trên khoảng cao|*cỡ một milimét.'],
        ['tc', 'word', 'FFCF70', 'Còn mùa hè năm hai nghìn|không trăm hai mươi lăm, một'],
        ['tc', 'word', 'FFCF70', 'nhóm ở Colorado đưa cả đồng|hồ quang học lên núi.'],
        ['tc', 'word', 'FFCF70', 'Mục tiêu lần này là đối|chiếu hai nơi chênh nhau|*hơn hai nghìn năm trăm mét.'],
        ['tc', 'word', 'FFCF70', 'Khoảng cao lớn hơn giúp|hiệu ứng rõ hơn,'],
        ['tc', 'word', 'FFCF70', 'nhưng giữ thiết bị ổn|định trên núi lại khó hơn.'],
    ],
    8: [
        ['tc', 'word', 'FFCF70', 'Mình rút miếng bìa khỏi|chiếc đồng hồ ban đầu.'],
        ['tc', 'word', 'FFCF70', 'Đặt chúng trở về cùng|độ cao thì phần'],
        ['tc', 'word', 'FFCF70', 'chênh nhịp do|độ cao ấy cũng hết.'],
        ['tc', 'word', 'FFCF70', 'Nhưng một chút thời gian|đã tích lũy khác nhau'],
        ['tc', 'word', 'FFCF70', 'trong lúc kê bìa|*đâu có tự quay ngược lại.'],
        ['tc', 'word', 'FFCF70', 'Một miếng bìa mỏng đến mức|thổi một hơi là bay.'],
        ['tc', 'word', 'FFCF70', 'Vậy mà chiều dày của nó|đã đủ để ta đo được|*thời gian trôi khác nhau.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: []}
CANH = [
    (1, 'ke_bia_mot_milimet', khung1, 9.2, False, False),
    (2, 'chiec_nao_nhanh_hon', khung2, 5.783333333333333, 0.2, False),
    (3, 'chiec_o_tren_du_mot_chut', khung3, 19.666666666666668, 0.2, False),
    (4, 'ngon_nui_va_the_hap_dan', khung4, 20.533333333333335, 0.2, False),
    (5, 'ngoi_canh_van_binh_thuong', khung5, 20.383333333333333, 0.2, False),
    (6, 'dam_nguyen_tu_hai_phan', khung6, 20.466666666666665, 0.2, False),
    (7, 'len_nui_blue_sky', khung7, 22.4, 0.2, False),
    (8, 'rut_bia_ra', khung8, 21.166666666666668, 0.2, False),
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
    "nhac": dict(mood={1: 'kham_pha', 2: 'kham_pha', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'kham_pha', 7: 'kham_pha', 8: 'kham_pha'}, duck_db=-12, chuyen_giong=0, seed=1628),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'lên bàn', 'pop', -37, 'đồng hồ đặt xuống'),
        _cue(1, 'Mình lót', 'swish', -36, 'bìa trượt vào'),
        _cue(2, 'nhanh hơn', 'pop', -37, 'dấu hỏi hiện'),
        _cue(3, 'đoán giống', 'glass_ping', -36, 'chọn đúng'),
        _cue(3, 'tích lũy thêm', 'shimmer', -37, 'mẩu dư hiện'),
        _cue(3, 'cả ngày', 'swish', -38, 'ngày trôi'),
        _cue(4, 'một ngọn núi', 'whoosh', -36, 'núi mọc lên'),
        _cue(4, 'nâng nó lên', 'swish', -38, 'kéo vật lên'),
        _cue(4, 'nhịp thời gian', 'glass_ping', -37, 'hai đồng hồ hiện'),
        _cue(5, 'ngay cạnh', 'pop', -38, 'đồng hồ tại chỗ'),
        _cue(5, 'so nhịp', 'glass_ping', -37, 'hai tín hiệu gặp nhau'),
        _cue(5, 'một milimét', 'swish', -37, 'hai nơi khép lại'),
        _cue(6, 'chỉnh nhịp', 'shimmer', -37, 'laser khớp nhịp'),
        _cue(6, 'so phần trên', 'pop', -37, 'tách hai phần'),
        _cue(6, 'ít làm rối', 'glass_ping', -37, 'hiệu đứng yên'),
        _cue(7, 'đúng chiều', 'glass_ping', -37, 'khớp dự đoán'),
        _cue(7, 'Mục tiêu', 'whoosh', -37, 'nối hai nơi'),
        _cue(8, 'Mình rút', 'swish', -36, 'rút bìa'),
        _cue(8, 'thổi một hơi', 'whoosh', -37, 'bìa bay'),
        _cue(8, 'thời gian trôi', 'glass_ping', -35, 'mẩu dư sáng'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
