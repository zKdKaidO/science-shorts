"""Một quả bóng và một nắm cát rơi xuống cầu thang, mắt ta chia chúng ra sao?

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

TEN = 'Một quả bóng và một nắm cát rơi xuống cầu thang, mắt ta chia chúng ra sao?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FFD166', 'Một quả bóng cao su|đang nảy xuống cầu thang.'],
        ['tc', 'word', 'FFD166', 'Bạn chìa tay|đón hộ mình nhé.'],
        ['tc', 'word', 'FFD166', 'Bây giờ từ đúng|bậc ấy mình đổ xuống|*một nắm cát khô.'],
        ['tc', 'word', 'FFD166', 'Bạn vừa|*đổi thế tay|rồi phải không?'],
    ],
    2: [
        ['tc', 'word', 'FFD166', 'Khép các ngón lại,|chụm lòng bàn tay|*thành một cái bát.'],
        ['tc', 'word', 'FFD166', 'Cả quả bóng lẫn từng hạt cát|*đều là vật rắn.'],
        ['tc', 'word', 'FFD166', 'Sao lần thứ hai bạn|lại hứng như hứng nước?'],
    ],
    3: [
        ['tc', 'word', 'FFD166', 'Giả sử mình tô|một chấm đỏ lên quả bóng.'],
        ['tc', 'word', 'FFD166', 'Khi bóng chạm bậc,'],
        ['tc', 'word', 'FFD166', 'nó có thể bẹt|ra một chút rồi tròn lại.'],
        ['tc', 'word', 'FFD166', 'Chấm đỏ|*vẫn nằm cạnh|những chỗ cũ trên vỏ.'],
        ['tc', 'word', 'FFD166', 'Nếu bóng lăn|xuống gầm ghế,'],
        ['tc', 'word', 'FFD166', 'bạn cúi xuống tìm một thứ|có thể nhặt lên nguyên vẹn.'],
        ['tc', 'word', 'FFD166', 'Còn bây giờ mình tô đỏ|*đúng một hạt|ở giữa nắm cát.'],
    ],
    4: [
        ['tc', 'word', 'FFD166', 'Vừa qua vài bậc,'],
        ['tc', 'word', 'FFD166', 'những hạt từng chạm|vào hạt đỏ có thể đã|*đi ba ngả.'],
        ['tc', 'word', 'FFD166', 'Nắm cát tách ra, dồn lại,|len xuống từng kẽ.'],
        ['tc', 'word', 'FFD166', 'Nhìn cả dòng,'],
        ['tc', 'word', 'FFD166', 'cách nó đổi hình có nét|*giống nước|hơn là giống quả bóng.'],
        ['tc', 'word', 'FFD166', 'Một nhóm ở Viện Công nghệ|Massachusetts đặt câu hỏi,'],
        ['tc', 'word', 'FFD166', 'liệu lúc chỉ ngồi yên nhìn|thôi, não ta có phản ứng'],
        ['tc', 'word', 'FFD166', 'khác nhau với hai kiểu|chuyển động ấy không?'],
    ],
    5: [
        ['tc', 'word', 'FFD166', 'Để thử, họ dùng|phần mềm làm hiệu ứng'],
        ['tc', 'word', 'FFD166', 'hình ảnh tạo ra|*hơn một trăm đoạn phim|ngắn.'],
        ['tc', 'word', 'FFD166', 'Có cảnh các thứ|lăn lộn hoặc sóng sánh'],
        ['tc', 'word', 'FFD166', 'bên trong hộp|trong suốt.'],
        ['tc', 'word', 'FFD166', 'Có cảnh chúng va|xuống một vật khác.'],
        ['tc', 'word', 'FFD166', 'Có cả những đoạn|nảy hoặc chảy'],
        ['tc', 'word', 'FFD166', 'xuống cầu thang|như bạn vừa thấy.'],
        ['tc', 'word', 'FFD166', 'Lần này,|người xem'],
        ['tc', 'word', 'FFD166', 'chẳng phải chìa tay|đón bất cứ thứ gì.'],
    ],
    6: [
        ['tc', 'word', 'FFD166', 'Trong khi người|tham gia xem phim,'],
        ['tc', 'word', 'FFD166', 'máy chụp cộng hưởng|từ chức năng theo dõi'],
        ['tc', 'word', 'FFD166', 'thay đổi liên quan đến|*dòng máu và mức oxy|trong não.'],
        ['tc', 'word', 'FFD166', 'Từ đó,|nhóm có thể so'],
        ['tc', 'word', 'FFD166', 'vùng nào đáp ứng mạnh|hơn với loại phim nào.'],
        ['tc', 'word', 'FFD166', 'Mình thử tô|*hai màu lên bản đồ'],
        ['tc', 'word', 'FFD166', 'để bạn nhìn ra những nơi|thiên về quả bóng'],
        ['tc', 'word', 'FFD166', 'và những nơi|thiên về dòng cát.'],
    ],
    7: [
        ['tc', 'word', 'FFD166', 'Điều hay là sự phân|chia ấy xuất hiện trên'],
        ['tc', 'word', 'FFD166', '*cả hai đường|xử lý thị giác|mà họ khảo sát.'],
        ['tc', 'word', 'FFD166', 'Trong cùng một vùng rộng,|có phần đáp ứng'],
        ['tc', 'word', 'FFD166', 'mạnh hơn với vật|giữ được hình khối,'],
        ['tc', 'word', 'FFD166', 'phần khác lại nghiêng|về vật liệu có thể chảy.'],
        ['tc', 'word', 'FFD166', 'Cả hai nhóm vẫn đáp ứng với|*cả hai loại phim.'],
        ['tc', 'word', 'FFD166', 'Hãy nghĩ đến hai người|cùng xem một trận bóng,'],
        ['tc', 'word', 'FFD166', 'nhưng mỗi người chú ý|hơn tới một bên.'],
    ],
    8: [
        ['tc', 'word', 'FFD166', 'Giờ mình lấy|một hạt cát'],
        ['tc', 'word', 'FFD166', 'thật to đặt riêng|lên bậc cao nhất.'],
        ['tc', 'word', 'FFD166', 'Lần này bạn có thể|theo nó như theo|*một viên bi.'],
        ['tc', 'word', 'FFD166', 'Mình đổ thêm cả nắm,'],
        ['tc', 'word', 'FFD166', 'lập tức bạn lại muốn|lấy cái cốc để hứng.'],
        ['tc', 'word', 'FFD166', 'Chúng ta còn phải tìm|hiểu não tính đường đi'],
        ['tc', 'word', 'FFD166', 'của từng thứ thế nào.|Nhưng chỉ riêng|*chữ rắn'],
        ['tc', 'word', 'FFD166', 'thôi đã chẳng đủ để đoán|bàn tay bạn sắp làm gì.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: ['một trăm'], 6: [], 7: [], 8: []}
CANH = [
    (1, 'don_bong_hung_cat', khung1, 10.833333333333334, False, False),
    (2, 'ban_tay_bat', khung2, 9.45, 0.2, False),
    (3, 'cham_do', khung3, 17.716666666666665, 0.2, False),
    (4, 'ba_nga', khung4, 21.65, 0.2, False),
    (5, 'doan_phim', khung5, 20.0, 0.2, False),
    (6, 'may_chup', khung6, 18.866666666666667, 0.2, False),
    (7, 'hai_duong', khung7, 21.583333333333332, 0.2, False),
    (8, 'hat_to_va_nam_cat', khung8, 20.133333333333333, 0.2, False),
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
    "nhac": dict(mood={1: 'nhe_nhang', 2: 'nhe_nhang', 3: 'nhe_nhang', 4: 'nhe_nhang', 5: 'nhe_nhang', 6: 'nhe_nhang', 7: 'nhe_nhang', 8: 'nhe_nhang'}, duck_db=-12, chuyen_giong=0, seed=1073),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 0.8, 'thud', -34, 'bóng chạm bậc'),
        _cue(1, 'đổ xuống', 'crackle', -34, 'cát rơi xuống bậc'),
        _cue(2, 'Khép các', 'swish', -35, 'ngón tay khép'),
        _cue(2, 'từng hạt', 'crackle', -36, 'cát rót vào tay'),
        _cue(2, 'hứng nước', 'bubble', -35, 'liên tưởng tới nước'),
        _cue(3, 'chạm bậc', 'thud', -34, 'bóng bẹt ra'),
        _cue(3, 'lăn xuống', 'swish', -37, 'bóng lăn vào gầm ghế'),
        _cue(3, 'tô đỏ đúng', 'pop', -35, 'một hạt đổi màu đỏ'),
        _cue(4, 'đi ba', 'shimmer', -36, 'ba đường tách ra'),
        _cue(4, 'Nhìn cả', 'whoosh', -37, 'dòng cát chảy'),
        _cue(4, 'não ta', 'glass_ping', -37, 'hai quầng màu'),
        _cue(5, 'hơn một trăm', 'shimmer', -36, 'tường phim hiện ra'),
        _cue(5, 'Có cảnh các', 'pop', -37, 'cảnh thứ nhất'),
        _cue(5, 'Có cảnh chúng', 'thud', -36, 'cảnh va chạm'),
        _cue(6, 'máy chụp', 'whoosh', -37, 'vòng máy khởi động'),
        _cue(6, 'dòng máu', 'thud', -39, 'nhịp máu'),
        _cue(6, 'tô hai', 'reveal', -36, 'hai màu loang ra'),
        _cue(7, 'cả hai đường', 'swish', -35, 'hai đường tách ra'),
        _cue(7, 'Cả hai nhóm', 'pop', -37, 'các cột hiện ra'),
        _cue(7, 'Hãy nghĩ', 'reveal', -38, 'sân bóng hiện'),
        _cue(8, 'theo nó', 'thud', -37, 'hạt to nảy'),
        _cue(8, 'Mình đổ', 'crackle', -34, 'cả nắm đổ xuống'),
        _cue(8, 'bàn tay bạn', 'swish', -37, 'bàn tay khép lại'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
