"""Chiếc cầu thừa sức chịu tải, sao kỹ sư vẫn chưa thể bớt bê tông?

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

TEN = 'Chiếc cầu thừa sức chịu tải, sao kỹ sư vẫn chưa thể bớt bê tông?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FFB13D', 'Nếu mình đưa bạn|một cây bút thật to'],
        ['tc', 'word', 'FFB13D', 'và bảo vẽ một cây cầu|*bằng đúng một nét,|bạn vẽ được chứ?'],
        ['tc', 'word', 'FFB13D', 'Có thêm một điều kiện.'],
    ],
    2: [
        ['tc', 'word', 'FFB13D', 'Bạn dùng càng ít mực|càng tốt, nhưng vẽ xong'],
        ['tc', 'word', 'FFB13D', 'mình sẽ đặt lên cầu hơn|*chín trăm kilôgam|vật nặng.'],
        ['tc', 'word', 'FFB13D', 'Đến đây có lẽ bạn|muốn xem lại cây bút.'],
        ['tc', 'word', 'FFB13D', 'Đầu bút này là một cái vòi|*đang đùn vữa.'],
    ],
    3: [
        ['tc', 'word', 'FFB13D', 'Trước khi máy chạy,|ta thử làm công việc'],
        ['tc', 'word', 'FFB13D', 'của người thiết kế.'],
        ['tc', 'word', 'FFB13D', 'Đây là|*hai chỗ kê cầu,|đây là mặt cầu cần đỡ.'],
        ['tc', 'word', 'FFB13D', 'Mình bắt đầu bằng một khối|đặc rồi lần lượt lấy bớt'],
        ['tc', 'word', 'FFB13D', 'vật liệu ở những chỗ|ít góp phần gánh tải.'],
        ['tc', 'word', 'FFB13D', 'Những dải còn lại nối|mặt trên với chỗ kê,'],
        ['tc', 'word', 'FFB13D', 'chỗ phân nhánh,|chỗ chụm lại,'],
        ['tc', 'word', 'FFB13D', 'nom hơi giống|*một cái mạng nhện.'],
    ],
    4: [
        ['tc', 'word', 'FFB13D', 'Trên màn hình,|chỉ cần đầu bút nhỏ'],
        ['tc', 'word', 'FFB13D', 'lại là ta tiết kiệm|được thêm rất nhiều mực.'],
        ['tc', 'word', 'FFB13D', 'Nhưng xuống xưởng,|mỗi lần vòi đi qua,'],
        ['tc', 'word', 'FFB13D', 'nó đặt xuống|*một dải vữa|có bề rộng nhất định.'],
        ['tc', 'word', 'FFB13D', 'Nếu bản vẽ đòi một thanh|còn mảnh hơn cả dải ấy,'],
        ['tc', 'word', 'FFB13D', 'người đứng máy|sẽ hỏi ngay,'],
        ['tc', 'word', 'FFB13D', 'bạn định in thanh đó|*bằng nửa lượt đi|như thế nào?'],
    ],
    5: [
        ['tc', 'word', 'FFB13D', 'Lại còn khúc cua này nữa.'],
        ['tc', 'word', 'FFB13D', 'Một nét vẽ trên máy|tính có thể đổi hướng'],
        ['tc', 'word', 'FFB13D', 'đột ngột ngay ở|*góc nhọn.'],
        ['tc', 'word', 'FFB13D', 'Cái vòi thật|phải ôm được cua,'],
        ['tc', 'word', 'FFB13D', 'trong khi vữa|vẫn đang ra.'],
        ['tc', 'word', 'FFB13D', 'Và với cách in|nhóm này sử dụng,'],
        ['tc', 'word', 'FFB13D', 'họ còn muốn đi|hết đường liên tục.'],
        ['tc', 'word', 'FFB13D', 'Bạn cứ thử vẽ|lại mạng nhện lúc nãy|*mà không nhấc bút'],
        ['tc', 'word', 'FFB13D', 'sẽ thấy ngay|những nhánh khó đi.'],
    ],
    6: [
        ['tc', 'word', 'FFB13D', 'Thế là thay vì đợi|có một cây cầu thật đẹp'],
        ['tc', 'word', 'FFB13D', 'rồi mới mang xuống xưởng|hỏi có in nổi không,'],
        ['tc', 'word', 'FFB13D', 'nhóm nghiên cứu đưa|*cả ba giới hạn'],
        ['tc', 'word', 'FFB13D', 'ấy vào ngay lúc máy|tính đang chọn hình.'],
        ['tc', 'word', 'FFB13D', 'Mỗi phương án bớt đi'],
        ['tc', 'word', 'FFB13D', 'một ít vật liệu phải|qua cả hai câu hỏi.'],
        ['tc', 'word', 'FFB13D', 'Nó còn|*chịu được tải không,|và đầu in có thực'],
        ['tc', 'word', 'FFB13D', 'sự đi được hết|con đường này không?'],
    ],
    7: [
        ['tc', 'word', 'FFB13D', 'Họ in thử một chiếc cầu|dài hai mét ba trong|*khoảng nửa giờ.'],
        ['tc', 'word', 'FFB13D', 'Đó là thời gian in.'],
        ['tc', 'word', 'FFB13D', 'Đến lúc thử tải,'],
        ['tc', 'word', 'FFB13D', 'mẫu cầu nặng khoảng|bốn trăm mười kilôgam'],
        ['tc', 'word', 'FFB13D', 'đỡ được|*hơn chín trăm kilôgam|đặt trải đều bên trên,'],
        ['tc', 'word', 'FFB13D', 'máy đo hầu như chẳng|ghi nhận độ võng.'],
        ['tc', 'word', 'FFB13D', 'Cây cầu chịu|được cả chồng vật nặng'],
        ['tc', 'word', 'FFB13D', 'mà vẫn còn dư sức so|với yêu cầu của bài toán.'],
    ],
    8: [
        ['tc', 'word', 'FFB13D', 'Giờ mình cho bạn|chọn nâng cấp'],
        ['tc', 'word', 'FFB13D', 'một thứ để thử|tiết kiệm thêm vữa.'],
        ['tc', 'word', 'FFB13D', 'Bạn muốn|*vật liệu khỏe hơn,'],
        ['tc', 'word', 'FFB13D', 'hay muốn đầu in vẽ được nét|nhỏ hơn và ôm cua gọn hơn?'],
        ['tc', 'word', 'FFB13D', 'Với bài thử này,|hình dáng cây cầu'],
        ['tc', 'word', 'FFB13D', 'đã vướng giới hạn|của máy in trước.'],
        ['tc', 'word', 'FFB13D', 'Muốn bớt mực trong bức vẽ,|có lẽ thứ đáng sửa đầu tiên|*lại là cây bút.'],
    ],
}
GIU_CUM = {1: [], 2: ['chín trăm'], 3: [], 4: [], 5: [], 6: [], 7: ['chín trăm', 'hai mét ba'], 8: []}
CANH = [
    (1, 've_mot_net', khung1, 7.766666666666667, False, False),
    (2, 'but_hoa_voi', khung2, 11.616666666666667, 0.2, False),
    (3, 'bot_vat_lieu', khung3, 19.166666666666668, 0.2, False),
    (4, 'be_rong_vet_in', khung4, 18.983333333333334, 0.2, False),
    (5, 'khuc_cua', khung5, 19.766666666666666, 0.2, False),
    (6, 'ba_gioi_han', khung6, 18.933333333333334, 0.2, False),
    (7, 'in_va_thu_tai', khung7, 20.483333333333334, 0.2, False),
    (8, 'nang_cap_cay_but', khung8, 18.666666666666668, 0.2, False),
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
    "nhac": dict(mood={1: 'khong_gian', 2: 'khong_gian', 3: 'khong_gian', 4: 'khong_gian', 5: 'khong_gian', 6: 'khong_gian', 7: 'khong_gian', 8: 'khong_gian'}, duck_db=-12, chuyen_giong=0, seed=1110),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'vẽ một cây', 'swish', -34, 'nét bút chạy'),
        _cue(1, 'Có thêm', 'pop', -36, 'bút nhấc lên'),
        _cue(2, 'đặt lên', 'thud', -33, 'vật nặng đặt xuống'),
        _cue(2, 'cái vòi', 'whoosh', -36, 'vỏ bút mở ra'),
        _cue(3, 'hai chỗ kê', 'pop', -36, 'hai chỗ kê hiện'),
        _cue(3, 'lần lượt', 'crackle', -37, 'từng ô bị lấy đi'),
        _cue(3, 'mạng nhện', 'glass_ping', -36, 'mạng thanh sáng lên'),
        _cue(4, 'xuống xưởng', 'whoosh', -36, 'sang xưởng in'),
        _cue(4, 'nó đặt', 'swish', -36, 'dải vữa trải ra'),
        _cue(4, 'người đứng', 'pop', -37, 'phần thừa sáng lên'),
        _cue(5, 'đột ngột', 'swish', -36, 'nét gấp góc'),
        _cue(5, 'ôm được cua', 'whoosh', -37, 'vòi lượn quanh góc'),
        _cue(5, 'những nhánh', 'thud', -35, 'bút mắc nhánh cụt'),
        _cue(6, 'cả ba giới', 'pop', -36, 'ba biểu tượng'),
        _cue(6, 'Nó còn', 'thud', -36, 'cửa thứ nhất'),
        _cue(6, 'và đầu in', 'glass_ping', -36, 'cửa thứ hai'),
        _cue(7, 'in thử', 'swish', -36, 'vòi chạy'),
        _cue(7, 'đỡ được', 'thud', -33, 'tải đặt xuống'),
        _cue(7, 'máy đo', 'glass_ping', -37, 'kim gần như không nhích'),
        _cue(8, 'muốn đầu in', 'pop', -36, 'đầu in được chọn'),
        _cue(8, 'đã vướng', 'thud', -37, 'giới hạn máy in'),
        _cue(8, 'Muốn bớt', 'swish', -36, 'nét nhỏ vẽ lại cầu'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
