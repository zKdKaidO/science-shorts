from pathlib import Path
from tools import loi_doc
from core.chu_dong import bind, layout
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Tiếng vọng về sau bốn giây, đáy biển sâu bao nhiêu?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
CHU_DE = NEN = None
TU_DONG_AM = False
GOC = Path(__file__).parent
DAN_CHU = {
    1: [
        ["tc", "word", "7EFFF6", "Một con tàu chạy qua|vùng biển xanh thẫm."],
        ["tc", "word", "FFCD67", "Dưới đáy tàu,|máy phát ra"],
        ["tc", "word", "7EFFF6", "một xung âm|*rất ngắn."],
        ["tc", "word", "FFCD67", "Bốn giây sau,|đầu thu bắt được|*tiếng vọng."],
        ["tc", "word", "7EFFF6", "Nếu âm thanh đi|trong nước biển"],
        ["tc", "word", "FFCD67", "với tốc độ khoảng|một nghìn năm trăm|mét mỗi giây,"],
        ["tc", "word", "7EFFF6", "đáy biển cách tàu|*sáu kilômét"],
        ["tc", "word", "FFCD67", "hay chỉ có|*ba?"],
    ],
    2: [
        ["tc", "word", "FFCD67", "Mình đặt một chiếc|*đồng hồ|ngay cạnh xung âm."],
        ["tc", "word", "7EFFF6", "Qua một giây,|nó đã đi được"],
        ["tc", "word", "FFCD67", "khoảng một|*kilômét rưỡi."],
        ["tc", "word", "7EFFF6", "Hết giây thứ hai,|trong mô hình|đáy phẳng này,"],
        ["tc", "word", "FFCD67", "nó chạm nền biển|rồi phản xạ."],
        ["tc", "word", "7EFFF6", "Hai giây còn lại|dành cho hành trình|*trở về."],
        ["tc", "word", "FFCD67", "Máy trên tàu|đã bấm giờ cho|cả chuyến khứ hồi."],
        ["tc", "word", "7EFFF6", "Nếu nền biển|nằm sâu thêm"],
        ["tc", "word", "FFCD67", "bảy trăm|năm mươi mét,"],
        ["tc", "word", "7EFFF6", "tín hiệu phải|đi thêm từng ấy"],
        ["tc", "word", "FFCD67", "theo cả hai chiều,|mất thêm khoảng|*một giây."],
    ],
    3: [
        ["tc", "word", "7EFFF6", "Vậy lấy tốc độ|nhân thời gian|rồi chia đôi,"],
        ["tc", "word", "FFCD67", "ta được|*ba nghìn mét"],
        ["tc", "word", "7EFFF6", "tính từ đầu dò|hướng thẳng xuống."],
        ["tc", "word", "FFCD67", "Nếu muốn ghi|độ sâu tính từ|*mặt biển,"],
        ["tc", "word", "7EFFF6", "người khảo sát|còn phải tính"],
        ["tc", "word", "FFCD67", "vị trí đầu dò|bên dưới mặt nước."],
        ["tc", "word", "7EFFF6", "Khi ghép nhiều|chuyến đo,"],
        ["tc", "word", "FFCD67", "họ cũng cần một|mốc độ cao chung"],
        ["tc", "word", "7EFFF6", "để xử lí ảnh hưởng|của thủy triều."],
    ],
    4: [
        ["tc", "word", "FFCD67", "Mọi chuyện bắt đầu|thú vị khi|*đáy biển nghiêng."],
        ["tc", "word", "7EFFF6", "Một xung phát rộng|có thể nhận phản xạ"],
        ["tc", "word", "FFCD67", "từ nhiều điểm|ở khoảng cách|*khác nhau."],
        ["tc", "word", "7EFFF6", "Tiếng vọng quay về|*đầu tiên"],
        ["tc", "word", "FFCD67", "chưa chắc đến từ|đúng điểm thẳng|dưới sống tàu."],
        ["tc", "word", "7EFFF6", "Nếu cứ đặt tất cả|các điểm đo"],
        ["tc", "word", "FFCD67", "ngay dưới chân mình,|bản đồ sườn núi ngầm|sẽ bị vẽ sai."],
    ],
    5: [
        ["tc", "word", "7EFFF6", "Trên tàu khảo sát|hiện đại,"],
        ["tc", "word", "FFCD67", "hệ thống|*nhiều chùm âm"],
        ["tc", "word", "7EFFF6", "có thể đo theo|cả một dải hướng|sang hai bên."],
        ["tc", "word", "FFCD67", "Biết hướng và|thời gian truyền,"],
        ["tc", "word", "7EFFF6", "người ta ước lượng|vị trí từng mảnh|*đáy biển."],
        ["tc", "word", "FFCD67", "Mỗi lần tàu tiến lên,|thêm một hàng điểm|xuất hiện."],
        ["tc", "word", "7EFFF6", "Những hàng điểm|nối nhau dần hiện"],
        ["tc", "word", "FFCD67", "thành thung lũng,|sườn dốc và|*các đỉnh núi."],
    ],
    6: [
        ["tc", "word", "FFCD67", "Còn một việc phải làm|trước khi tin"],
        ["tc", "word", "7EFFF6", "chiếc thước|*âm thanh này."],
        ["tc", "word", "FFCD67", "Tốc độ âm thay đổi|theo nhiệt độ,"],
        ["tc", "word", "7EFFF6", "độ mặn và|*áp suất,"],
        ["tc", "word", "FFCD67", "khiến đường truyền|có thể cong|qua các lớp nước."],
        ["tc", "word", "7EFFF6", "Vì thế tàu còn đo|đặc tính của|cột nước bên dưới."],
        ["tc", "word", "FFCD67", "Bốn giây ban đầu|đủ để ta tính nhẩm|một con số,"],
        ["tc", "word", "7EFFF6", "nhưng để vẽ cả|*đáy đại dương,"],
        ["tc", "word", "FFCD67", "ta cần biết âm thanh|đã đi theo|*con đường nào."],
    ],
}
GIU_CUM = {1: ['xung âm', 'tiếng vọng'], 2: ['đồng hồ', 'khứ hồi'], 3: ['mặt biển', 'đầu dò'], 4: ['sống tàu'], 5: ['thung lũng'], 6: ['độ mặn', 'áp suất']}
CANH = [
    (1, "Sáu hay ba?", khung1, 16.983333333333334, False, False),
    (2, "Đồng hồ khứ hồi", khung2, 25.383333333333333, 0.12, False),
    (3, "Chia đôi quãng đường", khung3, 18.283333333333335, 0.12, False),
    (4, "Sườn dốc dưới tàu", khung4, 18.433333333333334, 0.12, False),
    (5, "Dải quét", khung5, 19.05, 0.12, False),
    (6, "Một chiếc thước biết cong", khung6, 21.833333333333332, 0.12, True),
]
marks = loi_doc.nhip_chu(GOC / "voice")
voices = loi_doc.doc_kich_ban(GOC / "script.txt")
cards = {k: layout(voices[k], DAN_CHU[k], D, marks[f"{k:02}"], keep=GIU_CUM[k])
         for k, _, _, D, *_ in CANH}
CUM = {k: [(c.text, c.start, c.end) for c in row] for k, row in cards.items()}
CUES = {}
KHUNG = [(k, name, bind(fn, cards[k]), D, a, z) for k, name, fn, D, a, z in CANH]
CUE_AM = [
    dict(khung=1, t_hh=4.54, am="sonar", muc=-34, ly_do="Phát xung ngắn dưới tàu", can="dinh", lech_dinh=0),
    dict(khung=2, t_hh=10.7, am="sonar", muc=-34, ly_do="Bật lại từ đáy", can="dinh", lech_dinh=0),
    dict(khung=3, t_hh=3.62, am="glass_ping", muc=-34, ly_do="Chốt độ sâu từ đầu dò", can="dinh", lech_dinh=0),
    dict(khung=4, t_hh=8.75, am="sonar", muc=-34, ly_do="Phản hồi sớm nhất", can="dinh", lech_dinh=0),
    dict(khung=5, t_hh=14.78, am="reveal", muc=-34, ly_do="Lưới dải quét nối lại", can="dinh", lech_dinh=0),
    dict(khung=6, t_hh=8.77, am="sparkle", muc=-34, ly_do="Đường âm cong dần qua các lớp", can="dinh", lech_dinh=0),
]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B", loc_click=True),
    nhac=dict(mood={1:"bi_an", 2:"kham_pha", 3:"kham_pha", 4:"nhe_nhang", 5:"bi_an", 6:"nhe_nhang"}, duck_db=-12, muc_db=-1.5),
    ambience=None, sfx=dict(duck_db=-4, cue=CUE_AM), master=dict(lufs=-14., tran_db=-2.3),
    xuat_stem=True, khep_cuoi_s=.65)
