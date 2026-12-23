"""Cái vòm đang đỡ vật nặng hay đang cấp điện cho bóng đèn?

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

TEN = 'Cái vòm đang đỡ vật nặng hay đang cấp điện cho bóng đèn?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', '6DF08A', 'Bạn thấy|*bóng đèn xanh bé xíu|dưới cái vòm này chứ?'],
        ['tc', 'word', '6DF08A', 'Trên mô hình, mình nhấc|từng quả cân ra để tìm|*chỗ giấu pin.'],
        ['tc', 'word', '6DF08A', 'Phía trên vòm|chẳng có gì nữa.'],
    ],
    2: [
        ['tc', 'word', '6DF08A', 'Dưới chân vòm cũng chẳng có|*viên pin rời nào.'],
        ['tc', 'word', '6DF08A', 'Vậy mà nếu lần theo hai|sợi dây từ bóng đèn,'],
        ['tc', 'word', '6DF08A', 'chúng ta lại quay về|*đúng cái vòm|vừa đỡ cả chồng vật nặng.'],
    ],
    3: [
        ['tc', 'word', '6DF08A', 'Hãy bắt đầu|với một việc rất quen.'],
        ['tc', 'word', '6DF08A', 'Bạn rút sạc điện thoại|ra mà màn hình vẫn còn sáng,'],
        ['tc', 'word', '6DF08A', 'vì năng lượng đã được|*cất trong máy từ trước.'],
        ['tc', 'word', '6DF08A', 'Với cái vòm này cũng phải|hỏi câu ấy trước tiên.'],
        ['tc', 'word', '6DF08A', 'Nó đã|*được nạp điện chưa?'],
        ['tc', 'word', '6DF08A', 'Có rồi.'],
        ['tc', 'word', '6DF08A', 'Mấu chốt là bằng cách nào|người ta cất được năng lượng'],
        ['tc', 'word', '6DF08A', 'điện vào những khối vật|liệu làm từ xi măng.'],
    ],
    4: [
        ['tc', 'word', '6DF08A', 'Trong lúc|trộn vật liệu,'],
        ['tc', 'word', '6DF08A', 'nhóm nghiên cứu|cho vào những|*hạt carbon đen cực mịn.'],
        ['tc', 'word', '6DF08A', 'Mình tô chúng thành màu|sáng để bạn theo dõi.'],
        ['tc', 'word', '6DF08A', 'Ở một chỗ chỉ có vài|hạt rời, điện khó đi xa.'],
        ['tc', 'word', '6DF08A', 'Nhưng khi các hạt nối thành|*cả mạng phân nhánh,|bên trong khối'],
        ['tc', 'word', '6DF08A', 'xi măng xuất hiện|những đường cho electron'],
        ['tc', 'word', '6DF08A', 'đi từ ngoài vào tận|những ngóc ngách rất nhỏ.'],
    ],
    5: [
        ['tc', 'word', '6DF08A', 'Còn một mạng đường khác|dành cho chất lỏng.'],
        ['tc', 'word', '6DF08A', 'Trong những lỗ rỗng li|ti có dung dịch mang'],
        ['tc', 'word', '6DF08A', 'các ion dương và âm.'],
        ['tc', 'word', '6DF08A', 'Tưởng tượng bạn đi|trong một thành phố,'],
        ['tc', 'word', '6DF08A', 'một bên là đường bộ,|*bên cạnh là kênh nước.'],
        ['tc', 'word', '6DF08A', 'Càng nhiều nhánh kênh|len giữa phố'],
        ['tc', 'word', '6DF08A', 'thì càng có nhiều bờ.'],
        ['tc', 'word', '6DF08A', 'Ở đây chính|*những bờ chung|giữa carbon'],
        ['tc', 'word', '6DF08A', 'và dung dịch là phần|mình muốn bạn nhìn kỹ.'],
    ],
    6: [
        ['tc', 'word', '6DF08A', 'Khi nạp điện,|một điện cực|*nhận thêm electron.'],
        ['tc', 'word', '6DF08A', 'Các ion dương|trong dung dịch'],
        ['tc', 'word', '6DF08A', 'tập trung sát|mặt điện cực ấy.'],
        ['tc', 'word', '6DF08A', 'Ở điện cực bên kia,|tình thế ngược lại.'],
        ['tc', 'word', '6DF08A', 'Trên vô số|bề mặt nhỏ,'],
        ['tc', 'word', '6DF08A', 'những lớp điện tích trái|dấu nằm rất gần nhau.'],
        ['tc', 'word', '6DF08A', 'Ghép được diện tích tiếp xúc|thật lớn vào một khối gọn'],
        ['tc', 'word', '6DF08A', 'là cách người ta làm|ra một thiết bị tích điện|*gọi là siêu tụ.'],
    ],
    7: [
        ['tc', 'word', '6DF08A', 'Nối qua bóng đèn,|electron có đường đi'],
        ['tc', 'word', '6DF08A', 'qua mạch bên ngoài|và đèn sáng.'],
        ['tc', 'word', '6DF08A', 'Chiếc vòm nhỏ|trong thí nghiệm làm việc|*ở chín vôn.'],
        ['tc', 'word', '6DF08A', 'Nó vừa đỡ thêm tải|vừa cấp điện được cho đèn.'],
        ['tc', 'word', '6DF08A', 'Và khi nhóm nghiên cứu|tăng tải lên,|*đèn còn nhấp nháy.'],
        ['tc', 'word', '6DF08A', 'Có thể sức ép làm thay đổi|tiếp xúc điện bên trong,'],
        ['tc', 'word', '6DF08A', 'nhưng họ còn phải tìm|hiểu kỹ chi tiết này.'],
    ],
    8: [
        ['tc', 'word', '6DF08A', 'Thế xe chạy|qua một cây cầu'],
        ['tc', 'word', '6DF08A', 'kiểu ấy thì cầu|tự làm ra điện à?'],
        ['tc', 'word', '6DF08A', 'Khoan,|*ai đã nạp điện cho nó?'],
        ['tc', 'word', '6DF08A', 'Chồng quả cân giúp|chứng minh cái vòm'],
        ['tc', 'word', '6DF08A', 'vẫn làm được việc|của một cái vòm.'],
        ['tc', 'word', '6DF08A', 'Điện thắp sáng bóng đèn|lại đến từ năng lượng'],
        ['tc', 'word', '6DF08A', '*đã gửi vào đó trước|khi đặt cân.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: ['chín vôn'], 8: []}
CANH = [
    (1, 'giau_pin', khung1, 9.416666666666666, False, False),
    (2, 'lan_theo_day', khung2, 9.483333333333333, 0.2, False),
    (3, 'nap_truoc', khung3, 20.533333333333335, 0.2, False),
    (4, 'mang_carbon', khung4, 20.333333333333332, 0.2, False),
    (5, 'pho_va_kenh', khung5, 20.583333333333332, 0.2, False),
    (6, 'sieu_tu', khung6, 21.433333333333334, 0.2, False),
    (7, 'chin_von', khung7, 20.483333333333334, 0.2, False),
    (8, 'ai_da_nap', khung8, 15.766666666666667, 0.2, False),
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
    "nhac": dict(mood={1: 'kham_pha', 2: 'kham_pha', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'kham_pha', 7: 'kham_pha', 8: 'kham_pha'}, duck_db=-12, chuyen_giong=0, seed=888),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'nhấc từng', 'pop', -35, 'quả cân thứ nhất rời vòm'),
        _cue(1, 'Phía trên', 'reveal', -37, 'mặt vòm trống'),
        _cue(2, 'lần theo', 'swish', -34, 'vệt sáng chạy dọc dây'),
        _cue(2, 'đúng cái vòm', 'glass_ping', -35, 'cả vòm sáng viền'),
        _cue(3, 'rút sạc', 'pop', -34, 'dây sạc rời ra'),
        _cue(3, 'Nó đã được', 'swish', -36, 'dây nạp cắm vào vòm'),
        _cue(3, 'Có rồi', 'glass_ping', -35, 'đèn bật sáng'),
        _cue(4, 'màu sáng', 'shimmer', -36, 'hạt đổi màu'),
        _cue(4, 'nối thành', 'crackle', -36, 'các hạt nối lại'),
        _cue(4, 'đường cho', 'swish', -36, 'electron chạy vào'),
        _cue(5, 'có dung dịch', 'bubble', -34, 'dung dịch len vào'),
        _cue(5, 'Càng nhiều', 'swish', -36, 'nhánh kênh mọc thêm'),
        _cue(5, 'những bờ chung', 'glass_ping', -35, 'bờ sáng lên'),
        _cue(6, 'nhận thêm', 'swish', -35, 'electron dồn sang'),
        _cue(6, 'Các ion dương', 'shimmer', -36, 'ion áp sát bề mặt'),
        _cue(6, 'vào một khối', 'thud', -36, 'thu lại thành khối gọn'),
        _cue(7, 'chín vôn', 'glass_ping', -36, 'số 9 V hiện'),
        _cue(7, 'tăng tải lên', 'thud', -34, 'quả cân đặt thêm'),
        _cue(7, 'nhấp nháy', 'crackle', -37, 'đèn chập chờn'),
        _cue(8, 'Khoan', 'thud', -35, 'xe khựng lại'),
        _cue(8, 'Chồng quả cân', 'pop', -36, 'quả cân đặt lên vòm'),
        _cue(8, 'đã gửi', 'glass_ping', -36, 'điện trong vòm sáng'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
