"""Tấm nhựa tan trong nước biển, các mảnh nhựa đi đâu?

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

TEN = 'Tấm nhựa tan trong nước biển, các mảnh nhựa đi đâu?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FFC46B', 'Trong cốc nước muối có|*một tấm vật liệu trong suốt,|cầm lên giống nhựa.'],
        ['tc', 'word', 'FFC46B', 'Mình đặt một tờ giấy|kẻ ô phía sau'],
        ['tc', 'word', 'FFC46B', 'cho bạn dễ theo dõi|đường viền của nó.'],
    ],
    2: [
        ['tc', 'word', 'FFC46B', 'Sau hơn tám tiếng,|*đường viền biến mất.'],
        ['tc', 'word', 'FFC46B', 'Bạn nhìn xuyên qua cốc|thấy rõ từng ô giấy.'],
        ['tc', 'word', 'FFC46B', 'Vậy đã đủ để kết luận'],
        ['tc', 'word', 'FFC46B', 'trong cốc chẳng còn|*một mảnh nhựa nào|hay chưa?'],
    ],
    3: [
        ['tc', 'word', 'FFC46B', 'Chưa đâu. Mình có thể|bẻ một miếng nhựa thành'],
        ['tc', 'word', 'FFC46B', 'nhiều mảnh nhỏ dần,|nhỏ đến mức|*mắt thường chịu thua.'],
        ['tc', 'word', 'FFC46B', 'Những chuỗi phân tử|làm nên miếng nhựa'],
        ['tc', 'word', 'FFC46B', 'vẫn còn nằm|trong từng mảnh.'],
        ['tc', 'word', 'FFC46B', 'Cũng như xé một chiếc khăn|thành từng mẩu,'],
        ['tc', 'word', 'FFC46B', 'bạn cầm mẩu nào lên vẫn thấy|*các sợi chỉ.'],
        ['tc', 'word', 'FFC46B', 'Muốn biết chuyện|gì vừa xảy ra,'],
        ['tc', 'word', 'FFC46B', 'phải nhìn xuống tận|chỗ các sợi nối nhau.'],
    ],
    4: [
        ['tc', 'word', 'FFC46B', 'Nhiều loại nhựa quen|thuộc có những mắt xích'],
        ['tc', 'word', 'FFC46B', 'nối thành chuỗi dài|bằng các liên kết rất bền.'],
        ['tc', 'word', 'FFC46B', 'Một nhóm ở Nhật Bản|thử cách ghép khác.'],
        ['tc', 'word', 'FFC46B', 'Họ chọn hai loại|thành phần có những chỗ|*mang điện trái dấu.'],
        ['tc', 'word', 'FFC46B', 'Khi các chỗ ấy|tìm đến nhau,'],
        ['tc', 'word', 'FFC46B', 'chúng tạo|ra nhiều điểm nối ngang.'],
        ['tc', 'word', 'FFC46B', 'Cả một mạng lưới hình|thành từ vô số chỗ bám|*có thể tháo ra được.'],
    ],
    5: [
        ['tc', 'word', 'FFC46B', 'Có một chuyện bất ngờ|ngay trong lúc làm mẫu.'],
        ['tc', 'word', 'FFC46B', 'Hai thành phần|được trộn trong nước,'],
        ['tc', 'word', 'FFC46B', 'rồi hỗn hợp|*tự chia thành hai tầng.'],
        ['tc', 'word', 'FFC46B', 'Phía trên loãng,|bên dưới sánh đặc.'],
        ['tc', 'word', 'FFC46B', 'Chính ở tầng dưới,|các điểm nối đã gắn'],
        ['tc', 'word', 'FFC46B', 'những thành phần kia|lại với nhau.'],
        ['tc', 'word', 'FFC46B', 'Nhóm nghiên cứu|lấy phần đặc ra,'],
        ['tc', 'word', 'FFC46B', 'làm khô và thu được|*một tấm trong suốt|có độ bền cơ học đáng kể.'],
    ],
    6: [
        ['tc', 'word', 'FFC46B', 'Giờ mình đưa tấm ấy|trở lại nước,'],
        ['tc', 'word', 'FFC46B', 'lần này nước|có nhiều muối hòa tan.'],
        ['tc', 'word', 'FFC46B', 'Trong nước muối có sẵn|*các ion dương và âm.'],
        ['tc', 'word', 'FFC46B', 'Chúng có thể|chen vào,'],
        ['tc', 'word', 'FFC46B', 'làm mất những chỗ hút giữ|giữa hai thành phần của tấm.'],
        ['tc', 'word', 'FFC46B', 'Khi đủ điểm nối bị tháo,|cả mạng lưới mất đi.'],
        ['tc', 'word', 'FFC46B', 'Các thành phần|ban đầu lại có thể'],
        ['tc', 'word', 'FFC46B', 'phân tán trong nước|*ở mức phân tử.'],
    ],
    7: [
        ['tc', 'word', 'FFC46B', 'Ở mẫu được báo cáo,'],
        ['tc', 'word', 'FFC46B', 'tấm vật liệu rã sau|*tám tiếng rưỡi|trong nước muối.'],
        ['tc', 'word', 'FFC46B', 'Nhóm còn thử phủ lên bề|mặt một lớp cản nước.'],
        ['tc', 'word', 'FFC46B', 'Tấm được bảo vệ|cho đến khi có đường xước'],
        ['tc', 'word', 'FFC46B', 'mở lối cho nước muối|đi vào.'],
        ['tc', 'word', 'FFC46B', 'Bạn có thể hình dung|*chỉ một vết xước nhỏ|đã thay đổi cách'],
        ['tc', 'word', 'FFC46B', 'cái cốc nước tiếp xúc|với toàn bộ mạng bên trong.'],
    ],
    8: [
        ['tc', 'word', 'FFC46B', 'Mình nhấc cốc lên cho bạn|nhìn lại những ô giấy.'],
        ['tc', 'word', 'FFC46B', 'Vật chất của tấm|*vẫn còn ở đó,|giờ ở dạng có thể hòa tan.'],
        ['tc', 'word', 'FFC46B', 'Để biết những thành phần|ấy về sau được sinh vật'],
        ['tc', 'word', 'FFC46B', 'phân giải tới đâu,|ta phải theo dõi thêm.'],
        ['tc', 'word', 'FFC46B', 'Có hai câu hỏi rất khác|nhau mà một chiếc cốc'],
        ['tc', 'word', 'FFC46B', 'trong veo dễ làm|mình nhập làm một.'],
        ['tc', 'word', 'FFC46B', 'Tấm đã rã chưa, và|*vật chất đã đi đâu?'],
    ],
}
GIU_CUM = {1: [], 2: ['tám tiếng'], 3: [], 4: [], 5: [], 6: [], 7: ['tám tiếng rưỡi'], 8: []}
CANH = [
    (1, 'coc_va_giay_o', khung1, 8.666666666666666, False, False),
    (2, 'vien_bien_mat', khung2, 10.133333333333333, 0.2, False),
    (3, 'be_nho_xe_khan', khung3, 20.566666666666666, 0.2, False),
    (4, 'dien_trai_dau', khung4, 20.35, 0.2, False),
    (5, 'tach_hai_tang', khung5, 20.55, 0.2, False),
    (6, 'ion_thao_mang', khung6, 19.366666666666667, 0.2, False),
    (7, 'vet_xuoc', khung7, 18.7, 0.2, False),
    (8, 'hai_cau_hoi', khung8, 20.416666666666668, 0.2, False),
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
    "nhac": dict(mood={1: 'kham_pha', 2: 'kham_pha', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'kham_pha', 7: 'kham_pha', 8: 'kham_pha'}, duck_db=-12, chuyen_giong=0, seed=851),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'một tờ giấy', 'swish', -34, 'giấy trượt vào'),
        _cue(1, 'đường viền', 'glass_ping', -36, 'viền tấm sáng lên'),
        _cue(2, 'biến mất', 'shimmer', -36, 'mép tấm tan hết'),
        _cue(2, 'một mảnh', 'pop', -36, 'dấu hỏi trong kính lúp'),
        _cue(3, 'bẻ một', 'crackle', -36, 'miếng nhựa gãy'),
        _cue(3, 'xé một', 'swish', -34, 'khăn bị xé'),
        _cue(3, 'chỗ các sợi', 'reveal', -36, 'phóng vào chỗ nối'),
        _cue(4, 'hai loại', 'swish', -36, 'hai loại phân tử trôi vào'),
        _cue(4, 'tìm đến', 'pop', -35, 'điện trái dấu bắt vào nhau'),
        _cue(4, 'tháo ra', 'glass_ping', -37, 'một điểm nối mở'),
        _cue(5, 'được trộn', 'bubble', -34, 'hai chất rót vào bình'),
        _cue(5, 'tự chia', 'whoosh', -37, 'hai tầng tách ra'),
        _cue(5, 'một tấm trong', 'reveal', -35, 'tấm khô xuất hiện'),
        _cue(6, 'có sẵn', 'shimmer', -36, 'ion tràn vào'),
        _cue(6, 'chen vào', 'crackle', -37, 'điểm nối bị tháo'),
        _cue(6, 'Các thành phần', 'whoosh', -37, 'phân tử tản ra'),
        _cue(7, 'phủ lên', 'swish', -35, 'lớp phủ trùm lên'),
        _cue(7, 'có đường xước', 'crackle', -34, 'vết xước mở'),
        _cue(7, 'chỉ một vết', 'thud', -37, 'vùng tan loang ra'),
        _cue(8, 'nhấc cốc', 'swish', -36, 'cốc nhấc lên'),
        _cue(8, 'Vật chất của', 'shimmer', -36, 'phân tử hiện ra'),
        _cue(8, 'Tấm đã', 'pop', -36, 'câu hỏi thứ nhất'),
        _cue(8, 'và vật chất', 'glass_ping', -35, 'câu hỏi thứ hai'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
