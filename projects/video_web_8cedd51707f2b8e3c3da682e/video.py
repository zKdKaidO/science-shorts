"""Gấp tấm nhôm cho dễ gập, làm sao tới lúc lắp nó lại cứng?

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

TEN = 'Gấp tấm nhôm cho dễ gập, làm sao tới lúc lắp nó lại cứng?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', '8CF0C8', 'Trên trần thư viện|công cộng ở Boston'],
        ['tc', 'word', '8CF0C8', 'có một tác phẩm|bằng nhôm dài|*chừng bảy mét.'],
        ['tc', 'word', '8CF0C8', 'Nhìn từ dưới sảnh,|bạn có thể nghĩ muốn'],
        ['tc', 'word', '8CF0C8', 'mang nó qua cửa chắc phải|tháo cả khung cửa ra.'],
    ],
    2: [
        ['tc', 'word', '8CF0C8', 'Bây giờ mình trả những phần|làm nên nó về lúc|*còn nằm phẳng.'],
        ['tc', 'word', '8CF0C8', 'Câu hỏi khó hơn chuyện qua|cửa là làm sao những miếng'],
        ['tc', 'word', '8CF0C8', 'dễ gập này lại|*giữ được hình|khi treo lên?'],
    ],
    3: [
        ['tc', 'word', '8CF0C8', 'Trên bàn mình có|*bốn que bằng nhau|nối thành hình vuông.'],
        ['tc', 'word', '8CF0C8', 'Ở mỗi góc là một cái chốt|xoay được.'],
        ['tc', 'word', '8CF0C8', 'Bạn thử đẩy cạnh|trên sang bên phải.'],
        ['tc', 'word', '8CF0C8', 'Bốn que chẳng cái nào|ngắn đi hay cong xuống,'],
        ['tc', 'word', '8CF0C8', 'thế mà cả hình vuông|biến thành'],
        ['tc', 'word', '8CF0C8', '*hình thoi|ngon lành.'],
        ['tc', 'word', '8CF0C8', 'Lý do đơn giản|là chỗ nối'],
        ['tc', 'word', '8CF0C8', 'cho phép góc giữa|các que thay đổi.'],
    ],
    4: [
        ['tc', 'word', '8CF0C8', 'Mình đặt thêm|*đúng một thanh|nối chéo hai góc đối diện.'],
        ['tc', 'word', '8CF0C8', 'Bây giờ bạn thử|đẩy lại xem.'],
        ['tc', 'word', '8CF0C8', 'Để hình vuông|nghiêng đi như trước,'],
        ['tc', 'word', '8CF0C8', 'đường chéo ấy phải dài|thêm hoặc ngắn bớt.'],
        ['tc', 'word', '8CF0C8', 'Thanh mới|không cho nó làm vậy.'],
        ['tc', 'word', '8CF0C8', 'Các chốt ở góc vẫn có thể|xoay nếu tháo rời,'],
        ['tc', 'word', '8CF0C8', 'nhưng lắp cả bộ|vào thì cái lối'],
        ['tc', 'word', '8CF0C8', 'để chúng cùng xoay|*đã bị chặn.'],
    ],
    5: [
        ['tc', 'word', '8CF0C8', 'Trong nghệ thuật gấp giấy,|mỗi nếp gấp cũng giống như|*một bản lề nhỏ.'],
        ['tc', 'word', '8CF0C8', 'Nhóm kỹ sư nghiên|cứu một kiểu hoa văn'],
        ['tc', 'word', '8CF0C8', 'có thể chia|thành nhiều phần.'],
        ['tc', 'word', '8CF0C8', 'Khi gấp lên,'],
        ['tc', 'word', '8CF0C8', 'từng phần trông hơi giống|chiếc kiềng ba chân.'],
        ['tc', 'word', '8CF0C8', 'Họ tìm được cách ghép|hai phần như vậy để mặt'],
        ['tc', 'word', '8CF0C8', 'này chặn đúng hướng mà mặt|kia còn có thể gập,'],
        ['tc', 'word', '8CF0C8', 'tạo ra một khối|*giữ nguyên hình.'],
    ],
    6: [
        ['tc', 'word', '8CF0C8', 'Bạn thấy cái khó|tiếp theo chưa?'],
        ['tc', 'word', '8CF0C8', 'Một tác phẩm uốn lượn thế|này cần rất nhiều khối,'],
        ['tc', 'word', '8CF0C8', 'mà mỗi khối lại có thể|khác hàng xóm của nó.'],
        ['tc', 'word', '8CF0C8', '*Cắt một miếng sai góc,|lúc còn phẳng|trông vẫn hợp lý,'],
        ['tc', 'word', '8CF0C8', 'đến lúc gấp lên|mới phát hiện|*hai mép chẳng gặp nhau.'],
        ['tc', 'word', '8CF0C8', 'Máy tính được giao|kiểm tra xem từng miếng'],
        ['tc', 'word', '8CF0C8', 'có thể gấp thành hình|cần dùng hay không.'],
    ],
    7: [
        ['tc', 'word', '8CF0C8', 'Sau đó các miếng|được cắt từ tấm phẳng,'],
        ['tc', 'word', '8CF0C8', 'gấp riêng rồi nối|lại bằng dụng cụ cầm tay.'],
        ['tc', 'word', '8CF0C8', 'Điểm khéo là dù hình|của các khối thay đổi'],
        ['tc', 'word', '8CF0C8', 'theo từng đoạn,|*cách nối vẫn giống nhau.'],
        ['tc', 'word', '8CF0C8', 'Từng phần nhỏ|đã khóa hình ghép'],
        ['tc', 'word', '8CF0C8', 'thành cả một hệ|những thanh đan qua nhau.'],
        ['tc', 'word', '8CF0C8', 'Vật liệu mỏng có thể|tạo thành một kết cấu'],
        ['tc', 'word', '8CF0C8', '*vừa nhẹ vừa|khó bị xô lệch.'],
    ],
    8: [
        ['tc', 'word', '8CF0C8', 'Mình vẫn giữ cái khung|bốn que trên bàn.'],
        ['tc', 'word', '8CF0C8', 'Tháo thanh chéo ra,|*nó lại gập xuống|rất nhẹ.'],
        ['tc', 'word', '8CF0C8', 'Đặt thanh chéo về,|muốn nó đổi hình bạn'],
        ['tc', 'word', '8CF0C8', 'phải làm cong cả que|hoặc làm lỏng chỗ nối.'],
        ['tc', 'word', '8CF0C8', 'Đứng dưới|tác phẩm kia,'],
        ['tc', 'word', '8CF0C8', 'điều mình muốn tìm nhất|là những cặp nếp gấp'],
        ['tc', 'word', '8CF0C8', 'đã giúp nhau làm|được đúng một việc.'],
        ['tc', 'word', '8CF0C8', 'Đến đúng chỗ thì|*giữ nhau đứng yên.'],
    ],
}
GIU_CUM = {1: ['bảy mét'], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: []}
CANH = [
    (1, 'tran_thu_vien', khung1, 10.583333333333334, False, False),
    (2, 'nam_phang', khung2, 10.433333333333334, 0.2, False),
    (3, 'bon_que', khung3, 18.833333333333332, 0.2, False),
    (4, 'thanh_cheo', khung4, 19.433333333333334, 0.2, False),
    (5, 'kieng_ba_chan', khung5, 20.533333333333335, 0.2, False),
    (6, 'hai_mep_lech', khung6, 20.116666666666667, 0.2, False),
    (7, 'ghep_ca_he', khung7, 20.25, 0.2, False),
    (8, 'giu_nhau_dung_yen', khung8, 19.95, 0.2, False),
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
    "nhac": dict(mood={1: 'kham_pha', 2: 'kham_pha', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'kham_pha', 7: 'kham_pha', 8: 'kham_pha'}, duck_db=-12, chuyen_giong=0, seed=1184),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'có một tác', 'reveal', -36, 'vào trong sảnh'),
        _cue(1, 'cả khung cửa', 'thud', -36, 'khung cửa hiện'),
        _cue(2, 'nằm phẳng', 'swish', -36, 'khối trải phẳng'),
        _cue(2, 'khi treo', 'thud', -37, 'khối xẹp xuống'),
        _cue(3, 'nối thành', 'pop', -35, 'bốn que ghép lại'),
        _cue(3, 'đẩy cạnh', 'swish', -34, 'khung nghiêng'),
        _cue(3, 'góc giữa', 'glass_ping', -37, 'góc sáng lên'),
        _cue(4, 'một thanh', 'thud', -34, 'thanh chéo gắn vào'),
        _cue(4, 'đẩy lại', 'crackle', -38, 'khung rung nhẹ'),
        _cue(4, 'đã bị', 'glass_ping', -36, 'khung khóa lại'),
        _cue(5, 'một bản lề', 'swish', -37, 'nếp giấy mở khép'),
        _cue(5, 'ghép hai', 'thud', -34, 'hai khối ghép lại'),
        _cue(5, 'giữ nguyên', 'glass_ping', -36, 'khối đứng yên'),
        _cue(6, 'Cắt một', 'swish', -36, 'đường cắt chạy'),
        _cue(6, 'mới phát hiện', 'crackle', -35, 'khe hở lộ ra'),
        _cue(6, 'Máy tính', 'reveal', -37, 'góc được chỉnh'),
        _cue(7, 'được cắt', 'swish', -36, 'đường cắt chạy'),
        _cue(7, 'nối lại', 'pop', -35, 'đinh nối gắn vào'),
        _cue(7, 'ghép thành', 'shimmer', -37, 'dải khối dài ra'),
        _cue(8, 'Tháo thanh', 'swish', -35, 'thanh chéo rời ra'),
        _cue(8, 'Đặt thanh', 'thud', -35, 'thanh chéo gắn lại'),
        _cue(8, 'giữ nhau', 'glass_ping', -36, 'các mối ghép sáng'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
