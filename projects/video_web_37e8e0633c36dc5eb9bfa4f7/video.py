"""Hồ nằm dưới băng, sao dấu lũ lại ở trên mặt băng?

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

TEN = 'Hồ nằm dưới băng, sao dấu lũ lại ở trên mặt băng?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FFB454', 'Một cái hồ vừa mất khoảng|*chín mươi triệu mét khối nước.'],
        ['tc', 'word', 'FFB454', 'Người ta tìm thấy|dấu lũ rất rõ,'],
        ['tc', 'word', 'FFB454', 'có cả những khối băng|bị bật tung,'],
        ['tc', 'word', 'FFB454', 'nhô cao tới|*hai mươi lăm mét.'],
    ],
    2: [
        ['tc', 'word', 'FFB454', 'Nghe tới đây,'],
        ['tc', 'word', 'FFB454', 'bạn thử vẽ cái hồ|và đường nước chảy ra xem.'],
        ['tc', 'word', 'FFB454', '*Có một chi tiết|mình chưa kể.'],
        ['tc', 'word', 'FFB454', 'Mặt đất bị nước quét qua nằm|*ngay trên lớp băng|vốn đậy kín cả hồ.'],
    ],
    3: [
        ['tc', 'word', 'FFB454', 'Mùa hè năm hai nghìn|không trăm mười bốn,'],
        ['tc', 'word', 'FFB454', 'ở Greenland,|chỉ trong khoảng mười ngày,'],
        ['tc', 'word', 'FFB454', 'trên mặt băng xuất|hiện một vùng sụt rộng|*khoảng hai cây số vuông.'],
        ['tc', 'word', 'FFB454', 'Chỗ sâu nhất xuống tới|*tám mươi lăm mét.'],
        ['tc', 'word', 'FFB454', 'Hãy thử kê|một tấm đệm lên'],
        ['tc', 'word', 'FFB454', 'túi nước rồi rút|nước trong túi đi.'],
        ['tc', 'word', 'FFB454', 'Nhìn chỗ đệm|võng xuống,'],
        ['tc', 'word', 'FFB454', 'bạn đã có manh mối|về thứ vừa mất bên dưới.'],
    ],
    4: [
        ['tc', 'word', 'FFB454', 'Đến đây mọi chuyện|*vẫn thuận.'],
        ['tc', 'word', 'FFB454', 'Hồ nằm dưới băng tháo nước,|lớp băng bên trên hạ xuống.'],
        ['tc', 'word', 'FFB454', 'Nhưng lần theo hướng nước|có thể đi ở dưới đáy,'],
        ['tc', 'word', 'FFB454', 'nhóm nghiên cứu lại thấy|*một vùng khác.'],
        ['tc', 'word', 'FFB454', 'Mặt băng trước đó khá|nguyên vẹn giờ nứt vỡ,'],
        ['tc', 'word', 'FFB454', 'những khối băng|bị xô lên.'],
        ['tc', 'word', 'FFB454', 'Tiếp ngay sau vùng vỡ|là một dải băng có dấu'],
        ['tc', 'word', 'FFB454', 'nước quét qua rộng|khoảng sáu cây số vuông.'],
    ],
    5: [
        ['tc', 'word', 'FFB454', 'Nếu nước chỉ biết|chảy xuống thấp,'],
        ['tc', 'word', 'FFB454', 'làm sao đi từ đáy|lên tới đây?'],
        ['tc', 'word', 'FFB454', 'Mình lấy một bình nước|đặt trên giá,'],
        ['tc', 'word', 'FFB454', 'nối một ống mềm|từ đáy bình,'],
        ['tc', 'word', 'FFB454', 'cho ống võng xuống rồi bẻ|đầu còn lại hướng lên.'],
        ['tc', 'word', 'FFB454', '*Mở ống ra,|nước vẫn có thể đi'],
        ['tc', 'word', 'FFB454', 'lên ở nhánh cuối|chừng nào đầu ống'],
        ['tc', 'word', 'FFB454', '*còn thấp hơn mặt nước|trong bình|và lực đẩy còn đủ.'],
    ],
    6: [
        ['tc', 'word', 'FFB454', 'Bạn vừa nhìn thấy|một đoạn đường dốc lên'],
        ['tc', 'word', 'FFB454', 'nằm trong cả hành trình|đi xuống.'],
        ['tc', 'word', 'FFB454', 'Dưới băng, câu chuyện còn có|*thêm sức ép|của khối băng đè bên trên.'],
        ['tc', 'word', 'FFB454', 'Muốn biết nước có lên|được tới mặt hay không,'],
        ['tc', 'word', 'FFB454', 'người ta phải tính cả|*độ cao lẫn áp suất|ở từng chỗ.'],
        ['tc', 'word', 'FFB454', 'Kết quả ở đây|cho thấy nước từ hồ'],
        ['tc', 'word', 'FFB454', 'có đủ sức lên|tới vùng băng vỡ.'],
    ],
    7: [
        ['tc', 'word', 'FFB454', 'Một khi nước|có áp lực lọt vào khe,'],
        ['tc', 'word', 'FFB454', 'nó có thể|*ép hai thành khe|tách thêm ra.'],
        ['tc', 'word', 'FFB454', 'Ghép các dấu vết lại,'],
        ['tc', 'word', 'FFB454', 'nhóm nghiên cứu|cho rằng lũ từ dưới đáy|*đã phá đường lên,'],
        ['tc', 'word', 'FFB454', 'tràn trên mặt băng|một đoạn rồi trở xuống.'],
        ['tc', 'word', 'FFB454', 'Vết xói chấm dứt khá|đột ngột sau vài cây số.'],
        ['tc', 'word', 'FFB454', 'Khoảnh khắc|khe đầu tiên'],
        ['tc', 'word', 'FFB454', 'mở ra thế nào|vẫn còn là câu hỏi.'],
    ],
    8: [
        ['tc', 'word', 'FFB454', 'Giờ bạn thử lấy|bản vẽ lúc đầu ra,'],
        ['tc', 'word', 'FFB454', 'thêm hai nét cho mình.|*Một nét võng xuống|ở chỗ hồ mất nước.'],
        ['tc', 'word', 'FFB454', '*Một nét vọt lên|ở nơi băng bị phá.'],
        ['tc', 'word', 'FFB454', 'Cùng một trận lũ|để lại cả hai dấu'],
        ['tc', 'word', 'FFB454', 'trái chiều|trên mặt băng.'],
        ['tc', 'word', 'FFB454', 'Nếu chỉ đứng|nhìn chỗ lõm,'],
        ['tc', 'word', 'FFB454', 'có lẽ mình sẽ chẳng|bao giờ nghĩ đến việc'],
        ['tc', 'word', 'FFB454', 'đi tìm dòng nước|ở ngay phía trên đầu.'],
    ],
}
GIU_CUM = {1: ['chín mươi triệu', 'hai mươi lăm mét'], 2: [], 3: ['tám mươi lăm mét', 'mười ngày'], 4: [], 5: [], 6: [], 7: [], 8: []}
CANH = [
    (1, 'khoi_bang_bat_tung', khung1, 9.95, False, False),
    (2, 've_cai_ho', khung2, 10.133333333333333, 0.2, False),
    (3, 'tam_dem_vong', khung3, 20.4, 0.2, False),
    (4, 'vung_vo_khac', khung4, 20.916666666666668, 0.2, False),
    (5, 'binh_va_ong', khung5, 19.166666666666668, 0.2, False),
    (6, 'suc_ep_khoi_bang', khung6, 19.433333333333334, 0.2, False),
    (7, 'pha_duong_len', khung7, 19.566666666666666, 0.2, False),
    (8, 'hai_net_trai_chieu', khung8, 18.733333333333334, 0.2, False),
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
    "nhac": dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'bi_an', 4: 'bi_an', 5: 'bi_an', 6: 'bi_an', 7: 'bi_an', 8: 'bi_an'}, duck_db=-12, chuyen_giong=0, seed=1480),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'bị bật tung', 'crackle', -34, 'băng bật lên'),
        _cue(2, 'thử vẽ', 'swish', -36, 'nét bút vẽ'),
        _cue(2, 'nằm ngay trên', 'reveal', -36, 'vệt lũ hiện'),
        _cue(3, 'xuất hiện một', 'thud', -36, 'băng sụt xuống'),
        _cue(3, 'Hãy thử', 'pop', -37, 'tấm đệm đặt lên'),
        _cue(3, 'rút nước', 'bubble', -36, 'túi nước cạn'),
        _cue(4, 'một vùng khác', 'pop', -36, 'vùng thứ hai hiện'),
        _cue(4, 'giờ nứt vỡ', 'crackle', -34, 'băng nứt'),
        _cue(4, 'dấu nước quét', 'whoosh', -37, 'dải nước quét'),
        _cue(5, 'một bình nước', 'pop', -36, 'bình đặt lên giá'),
        _cue(5, 'Mở ống', 'bubble', -35, 'nước chạy'),
        _cue(5, 'còn thấp hơn', 'glass_ping', -37, 'vạch ngang hiện'),
        _cue(6, 'Dưới băng', 'whoosh', -37, 'sang mặt cắt băng'),
        _cue(6, 'đè bên trên', 'thud', -35, 'băng đè xuống'),
        _cue(6, 'có đủ sức', 'shimmer', -37, 'nước tới vùng vỡ'),
        _cue(7, 'ép hai thành', 'crackle', -34, 'khe tách ra'),
        _cue(7, 'tràn trên', 'whoosh', -36, 'nước tràn mặt băng'),
        _cue(7, 'Khoảnh khắc', 'pop', -38, 'dấu hỏi hiện'),
        _cue(8, 'võng xuống', 'swish', -35, 'nét võng'),
        _cue(8, 'vọt lên', 'swish', -35, 'nét vọt'),
        _cue(8, 'Cùng một trận', 'shimmer', -37, 'dòng nước nối'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
