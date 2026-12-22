"""Đã ngâm trong nước, vì sao hạt lúa còn phản ứng với tiếng mưa?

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

TEN = 'Đã ngâm trong nước, vì sao hạt lúa còn phản ứng với tiếng mưa?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'B9F27C', 'Mình có|*hai khay lúa giống,'],
        ['tc', 'word', 'B9F27C', 'hạt ở cả hai khay đều đã nằm|dưới một lớp nước nông.'],
        ['tc', 'word', 'B9F27C', 'Mực nước hai bên|*cao bằng nhau.'],
    ],
    2: [
        ['tc', 'word', 'B9F27C', 'Nếu bây giờ có một cơn|mưa rơi gần khay bên trái,'],
        ['tc', 'word', 'B9F27C', 'còn bên phải|thì yên tĩnh,'],
        ['tc', 'word', 'B9F27C', 'bạn đoán|*khay nào sẽ nhú mầm|sớm hơn? Nhớ nhé.'],
        ['tc', 'word', 'B9F27C', 'Chẳng hạt nào|còn phải chờ mưa tới|*để được ướt.'],
    ],
    3: [
        ['tc', 'word', 'B9F27C', 'Thêm một điều kiện nữa.'],
        ['tc', 'word', 'B9F27C', 'Mình cho những giọt nước|rơi cách xa hạt lúa,'],
        ['tc', 'word', 'B9F27C', 'đủ để chúng chẳng bao|giờ đập thẳng vào vỏ hạt.'],
        ['tc', 'word', 'B9F27C', 'Thứ từ chỗ giọt mưa rơi|truyền đến được hạt là|*những rung động trong nước.'],
        ['tc', 'word', 'B9F27C', 'Giờ mình hạ|một chiếc micro'],
        ['tc', 'word', 'B9F27C', 'chuyên dùng dưới|nước xuống vũng mưa.'],
        ['tc', 'word', 'B9F27C', 'Bạn thử nghe tiếng|lộp bộp quen thuộc ấy'],
        ['tc', 'word', 'B9F27C', '*từ vị trí của hạt|xem.'],
    ],
    4: [
        ['tc', 'word', 'B9F27C', 'Trên mặt vũng,'],
        ['tc', 'word', 'B9F27C', 'bạn trông thấy|các vòng tròn chạy ra xa.'],
        ['tc', 'word', 'B9F27C', 'Bên trong nước còn có những|*thay đổi áp suất rất nhanh'],
        ['tc', 'word', 'B9F27C', 'truyền đi mỗi lần|một giọt chạm mặt.'],
        ['tc', 'word', 'B9F27C', 'Đấy là âm thanh.'],
        ['tc', 'word', 'B9F27C', 'Một hạt lúa chẳng|có tai như mình,'],
        ['tc', 'word', 'B9F27C', 'nhưng nếu xung quanh nó|rung lên đủ mạnh,'],
        ['tc', 'word', 'B9F27C', 'bản thân nó cũng có thể|bị lay động.'],
        ['tc', 'word', 'B9F27C', 'Một cái lay thì|*thay đổi được gì?'],
    ],
    5: [
        ['tc', 'word', 'B9F27C', 'Qua nhiều lần thử với|*khoảng tám nghìn hạt lúa,|nhóm nghiên cứu thay'],
        ['tc', 'word', 'B9F27C', 'cả cỡ giọt lẫn độ|cao cho nước rơi xuống.'],
        ['tc', 'word', 'B9F27C', 'Họ còn đem thiết bị ra ghi|*những cơn mưa thật|ở nhiều nơi.'],
        ['tc', 'word', 'B9F27C', 'Bằng cách ấy, họ kiểm|tra được những gì truyền'],
        ['tc', 'word', 'B9F27C', 'tới hạt trong phòng|thí nghiệm có giống'],
        ['tc', 'word', 'B9F27C', 'với rung động mà mưa ngoài|trời tạo ra hay không.'],
    ],
    6: [
        ['tc', 'word', 'B9F27C', 'Đến lúc soi hai khay.'],
        ['tc', 'word', 'B9F27C', 'Trong điều kiện|được thử,'],
        ['tc', 'word', 'B9F27C', 'các nhóm hạt nhận|rung động do nước'],
        ['tc', 'word', 'B9F27C', 'nhỏ giọt có tốc độ|nảy mầm cao hơn khoảng'],
        ['tc', 'word', 'B9F27C', '*ba mươi đến bốn mươi|phần trăm so|với nhóm yên tĩnh.'],
        ['tc', 'word', 'B9F27C', 'Nếu đợi đến cuối rồi chỉ đếm|xem có bao nhiêu cây,'],
        ['tc', 'word', 'B9F27C', 'bạn có thể bỏ lỡ|điều quan trọng nhất.'],
        ['tc', 'word', 'B9F27C', 'Phải ghi cả|*lúc từng hạt bắt đầu|nảy mầm.'],
    ],
    7: [
        ['tc', 'word', 'B9F27C', 'Thế phần nào của hạt|có thể nhận ra rung động?'],
        ['tc', 'word', 'B9F27C', 'Bên trong một số tế bào|có những hạt nhỏ giúp cây|*cảm nhận hướng trọng lực.'],
        ['tc', 'word', 'B9F27C', 'Hãy hình dung vài|viên bi đang nằm'],
        ['tc', 'word', 'B9F27C', 'ở đáy một chiếc hộp.'],
        ['tc', 'word', 'B9F27C', 'Rung nhẹ cái hộp,|bi xê dịch.'],
        ['tc', 'word', 'B9F27C', 'Nhóm nghiên cứu|*đặt giả thuyết|rằng âm thanh'],
        ['tc', 'word', 'B9F27C', 'của mưa có thể lay|những cấu trúc ấy,'],
        ['tc', 'word', 'B9F27C', 'qua đó góp phần khởi|động tín hiệu sinh trưởng.'],
    ],
    8: [
        ['tc', 'word', 'B9F27C', 'Muốn biết có đúng|là những hạt'],
        ['tc', 'word', 'B9F27C', 'nhỏ ấy nhận tín hiệu|hay còn con đường nào khác,'],
        ['tc', 'word', 'B9F27C', 'người ta cần|thử tiếp.'],
        ['tc', 'word', 'B9F27C', 'Trở lại hai khay lúa nhé.'],
        ['tc', 'word', 'B9F27C', 'Cùng một cơn mưa,'],
        ['tc', 'word', 'B9F27C', 'thứ ta vẫn hay đong|bằng chiếc cốc là|*lượng nước nó đem tới.'],
        ['tc', 'word', 'B9F27C', 'Còn ở đây,|ngay cả một hạt'],
        ['tc', 'word', 'B9F27C', 'đã ở dưới nước|vẫn có thể nhận được|*thêm một cái lay.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: ['tám nghìn'], 6: ['ba mươi', 'bốn mươi', 'phần trăm'], 7: [], 8: []}
CANH = [
    (1, 'hai_khay', khung1, 7.416666666666667, False, False),
    (2, 'mua_ben_trai', khung2, 10.6, 0.2, False),
    (3, 'micro_duoi_nuoc', khung3, 20.45, 0.2, False),
    (4, 'xung_ap_suat', khung4, 20.233333333333334, 0.2, False),
    (5, 'tam_nghin_hat', khung5, 19.033333333333335, 0.2, False),
    (6, 'nay_mam_som', khung6, 19.533333333333335, 0.2, False),
    (7, 'vien_bi', khung7, 20.7, 0.2, False),
    (8, 'them_mot_cai_lay', khung8, 18.616666666666667, 0.2, False),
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
    "nhac": dict(mood={1: 'nhe_nhang', 2: 'nhe_nhang', 3: 'nhe_nhang', 4: 'nhe_nhang', 5: 'nhe_nhang', 6: 'nhe_nhang', 7: 'nhe_nhang', 8: 'nhe_nhang'}, duck_db=-12, chuyen_giong=0, seed=777),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'hạt ở cả', 'bubble', -35, 'nước dâng ngập hạt'),
        _cue(1, 'Mực nước', 'glass_ping', -36, 'vạch ngang nối hai khay'),
        _cue(2, 'một cơn mưa', 'bubble', -33, 'giọt mưa rơi'),
        _cue(2, 'khay nào', 'pop', -36, 'hai dấu hỏi hiện'),
        _cue(3, 'Thứ từ chỗ', 'bubble', -33, 'giọt chạm nước'),
        _cue(3, 'một chiếc micro', 'swish', -35, 'micro thả xuống'),
        _cue(4, 'Bên trong nước', 'whoosh', -36, 'hạ xuống dưới mặt nước'),
        _cue(4, 'lay động', 'thud', -36, 'hạt lúa bị lay'),
        _cue(5, 'thay cả', 'bubble', -34, 'giọt lớn rơi'),
        _cue(5, 'đem thiết bị', 'whoosh', -36, 'ra ngoài trời mưa'),
        _cue(5, 'có giống', 'shimmer', -37, 'hai đường ghi chồng lên'),
        _cue(6, 'tốc độ nảy', 'pop', -35, 'mầm nhú lên'),
        _cue(6, 'ba mươi', 'glass_ping', -35, 'con số hiện'),
        _cue(6, 'bắt đầu nảy', 'shimmer', -37, 'các mốc thời gian sáng'),
        _cue(7, 'Rung nhẹ', 'crackle', -37, 'bi xê dịch trong hộp'),
        _cue(7, 'đặt giả', 'reveal', -37, 'hộp hóa tế bào'),
        _cue(8, 'lượng nước', 'bubble', -34, 'cốc đầy dần'),
        _cue(8, 'nhận được', 'thud', -36, 'cái lay chạm hạt'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
