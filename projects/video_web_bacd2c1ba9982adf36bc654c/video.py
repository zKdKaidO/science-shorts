"""Bay qua một lần, làm sao ước lượng lớp băng dày gần ba chục cây số?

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

TEN = 'Bay qua một lần, làm sao ước lượng lớp băng dày gần ba chục cây số?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FFB787', 'Nếu đặt một chiếc máy|khoan lên mặt băng này,'],
        ['tc', 'word', 'FFB787', 'bạn định mang|theo mũi khoan dài|*bao nhiêu?'],
        ['tc', 'word', 'FFB787', 'Nơi mình đang đứng|trong hình|*là Europa,'],
        ['tc', 'word', 'FFB787', 'một mặt trăng|của Sao Mộc.'],
    ],
    2: [
        ['tc', 'word', 'FFB787', 'Bên dưới lớp băng|rất có thể có|*cả một đại dương.'],
        ['tc', 'word', 'FFB787', 'Nhưng chỉ riêng câu hỏi|phải đi qua bao nhiêu'],
        ['tc', 'word', 'FFB787', 'băng đã khiến|các nhà khoa học đưa'],
        ['tc', 'word', 'FFB787', 'ra những con số cách nhau|*hàng chục cây số.'],
    ],
    3: [
        ['tc', 'word', 'FFB787', 'Một cơ hội đo rất lạ|xuất hiện khi tàu Juno|*bay sượt qua.'],
        ['tc', 'word', 'FFB787', 'Ở chỗ gần nhất,'],
        ['tc', 'word', 'FFB787', 'nó vẫn còn cách|mặt băng khoảng|*ba trăm sáu mươi cây số.'],
        ['tc', 'word', 'FFB787', 'Trên tàu có một thiết bị vốn|được mang theo để nhìn'],
        ['tc', 'word', 'FFB787', 'xuống dưới những lớp mây|của Sao Mộc.'],
        ['tc', 'word', 'FFB787', 'Lần này người ta|quay nó về phía'],
        ['tc', 'word', 'FFB787', 'mặt đất đóng băng|của một thế giới khác.'],
    ],
    4: [
        ['tc', 'word', 'FFB787', 'Bạn từng đứng|cạnh một bức tường'],
        ['tc', 'word', 'FFB787', 'được nắng sưởi cả ngày,|tối đến vẫn cảm thấy|*hơi ấm từ nó.'],
        ['tc', 'word', 'FFB787', 'Vật chất|*tự phát ra bức xạ nhiệt.'],
        ['tc', 'word', 'FFB787', 'Ngay cả lớp băng|lạnh cóng cũng vậy.'],
        ['tc', 'word', 'FFB787', 'Một phần tín hiệu ấy nằm|trong vùng sóng vi ba.'],
        ['tc', 'word', 'FFB787', 'Và có những bước sóng|mà băng đủ'],
        ['tc', 'word', 'FFB787', 'trong để một phần tín|hiệu ở dưới sâu còn|*thoát lên được.'],
    ],
    5: [
        ['tc', 'word', 'FFB787', 'Mình bật từng kênh|trên máy thu.'],
        ['tc', 'word', 'FFB787', 'Ở một kênh,'],
        ['tc', 'word', 'FFB787', 'tín hiệu chủ yếu mang|thông tin của lớp gần mặt.'],
        ['tc', 'word', 'FFB787', 'Đổi sang kênh khác,'],
        ['tc', 'word', 'FFB787', 'vật chất nằm sâu|hơn góp phần đáng kể hơn.'],
        ['tc', 'word', 'FFB787', '*Mỗi kênh|giống như bạn lấy trung bình|nhiệt độ của cả một vùng,'],
        ['tc', 'word', 'FFB787', 'với chỗ được tính nhiều,|chỗ được tính ít.'],
        ['tc', 'word', 'FFB787', 'Ghép các kênh lại,'],
        ['tc', 'word', 'FFB787', 'ta biết thêm|*nhiệt độ thay đổi|thế nào khi đi xuống.'],
    ],
    6: [
        ['tc', 'word', 'FFB787', 'Bây giờ đặt cạnh|nhau hai mô hình.'],
        ['tc', 'word', 'FFB787', 'Trên cùng là mặt băng lạnh,|phía dưới ấm hơn.'],
        ['tc', 'word', 'FFB787', 'Với cùng mức|chênh nhiệt ấy,'],
        ['tc', 'word', 'FFB787', 'nếu lớp băng dẫn nhiệt|*rất mỏng,'],
        ['tc', 'word', 'FFB787', 'đi xuống một quãng ngắn|nhiệt độ đã tăng khá nhiều.'],
        ['tc', 'word', 'FFB787', 'Nếu lớp này|*rất dày,'],
        ['tc', 'word', 'FFB787', 'sự thay đổi trải|ra trên một quãng dài.'],
        ['tc', 'word', 'FFB787', 'Hai mô hình vì thế cho|*những bộ tín hiệu khác nhau|khi nhìn từ trên tàu.'],
    ],
    7: [
        ['tc', 'word', 'FFB787', 'Khi đối chiếu|với phép đo,'],
        ['tc', 'word', 'FFB787', 'mô hình băng nước tinh|khiết cho lớp ngoài cứng'],
        ['tc', 'word', 'FFB787', 'dày trung bình khoảng|*hai mươi chín cây số|ở vùng đã quan sát.'],
        ['tc', 'word', 'FFB787', 'Bạn đừng vội đặt mua mũi|khoan đúng chiều dài ấy.'],
        ['tc', 'word', 'FFB787', 'Chỉ cần trong băng có|*một lượng muối|vừa phải,'],
        ['tc', 'word', 'FFB787', 'cách sóng đi|qua đã khác,'],
        ['tc', 'word', 'FFB787', 'và con số suy|ra có thể bớt đi khoảng|*năm cây số.'],
    ],
    8: [
        ['tc', 'word', 'FFB787', 'Còn nếu bên dưới|lớp cứng có thêm lớp|*băng ấm chuyển động chậm,'],
        ['tc', 'word', 'FFB787', 'tổng đường tới nước|lại có thể dài hơn.'],
        ['tc', 'word', 'FFB787', 'Chiếc máy trên tàu|đã giúp ta gạt'],
        ['tc', 'word', 'FFB787', 'bớt nhiều đáp án|cho câu đố ban đầu.'],
        ['tc', 'word', 'FFB787', 'Và để làm việc ấy,|trong suốt lần bay qua,'],
        ['tc', 'word', 'FFB787', 'nó chỉ việc hứng lấy phần|*hơi ấm rất yếu'],
        ['tc', 'word', 'FFB787', 'mà chính lớp băng|đang gửi ra ngoài.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: ['ba trăm sáu mươi cây số'], 4: [], 5: [], 6: [], 7: ['hai mươi chín cây số', 'năm cây số'], 8: []}
CANH = [
    (1, 'mui_khoan', khung1, 9.583333333333334, False, False),
    (2, 'ranh_gioi', khung2, 10.85, 0.2, False),
    (3, 'juno_bay_qua', khung3, 18.416666666666668, 0.2, False),
    (4, 'hoi_am', khung4, 18.933333333333334, 0.2, False),
    (5, 'tung_kenh', khung5, 21.733333333333334, 0.2, False),
    (6, 'hai_mo_hinh', khung6, 20.516666666666666, 0.2, False),
    (7, 'hai_chin', khung7, 19.4, 0.2, False),
    (8, 'hung_hoi_am', khung8, 19.1, 0.2, False),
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
    "nhac": dict(mood={1: 'khong_gian', 2: 'khong_gian', 3: 'khong_gian', 4: 'khong_gian', 5: 'khong_gian', 6: 'khong_gian', 7: 'khong_gian', 8: 'khong_gian'}, duck_db=-12, chuyen_giong=0, seed=555),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'mũi khoan', 'whoosh', -36, 'mũi khoan lao xuống'),
        _cue(1, 'Nơi mình', 'reveal', -35, 'Europa hiện ra'),
        _cue(2, 'đại dương', 'bubble', -35, 'biển ngầm sáng lên'),
        _cue(2, 'những con số', 'sonar', -37, 'ranh giới trượt'),
        _cue(3, 'bay sượt', 'whoosh', -35, 'tàu lướt qua'),
        _cue(3, 'ba trăm', 'glass_ping', -36, 'thước đo chạm mặt băng'),
        _cue(3, 'Lần này', 'swish', -36, 'ăng ten quay xuống băng'),
        _cue(4, 'tối đến', 'sonar', -38, 'nắng tắt'),
        _cue(4, 'lớp băng lạnh', 'shimmer', -37, 'tường hóa băng'),
        _cue(4, 'ở dưới sâu', 'bubble', -37, 'sóng từ sâu đi lên'),
        _cue(5, 'từng kênh', 'pop', -35, 'bật kênh đầu'),
        _cue(5, 'Đổi sang', 'pop', -35, 'chuyển kênh'),
        _cue(5, 'Ghép các', 'shimmer', -36, 'các dải chồng lại'),
        _cue(6, 'rất mỏng', 'thud', -37, 'đáy cột trái dừng'),
        _cue(6, 'rất dày', 'whoosh', -37, 'đáy cột phải lao xuống'),
        _cue(6, 'những bộ', 'reveal', -36, 'hai dãy tín hiệu hiện'),
        _cue(7, 'hai mươi', 'glass_ping', -35, 'thước chạm đáy'),
        _cue(7, 'lượng muối', 'crackle', -38, 'muối rắc vào băng'),
        _cue(7, 'bớt đi', 'swish', -36, 'đáy băng nhích lên'),
        _cue(8, 'lớp băng ấm', 'bubble', -36, 'băng ấm cuộn lên'),
        _cue(8, 'Chiếc máy', 'reveal', -37, 'tàu Juno trở lại'),
        _cue(8, 'hơi ấm rất', 'shimmer', -37, 'hơi ấm dâng lên'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
