from pathlib import Path
from tools import loi_doc
from core.chu_dong import bind, layout
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Sông đổ nước ngọt, sao biển lại mặn?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
CHU_DE = NEN = None
TU_DONG_AM = False
GOC = Path(__file__).parent
DAN_CHU = {
    1: [
        ["tc", "word", "75F4FA", "Mỗi lần đứng|*ở cửa sông,"],
        ["tc", "word", "FFD066", "bạn thấy một lượng|*nước ngọt"],
        ["tc", "word", "75F4FA", "khổng lồ đang|đổ ra biển."],
        ["tc", "word", "FFD066", "Nếu cứ rót|nước ngọt vào|*cốc nước muối,"],
        ["tc", "word", "75F4FA", "sớm muộn nước|trong cốc cũng|*nhạt đi."],
        ["tc", "word", "FFD066", "Vậy tại sao|các con sông"],
        ["tc", "word", "75F4FA", "đã chảy suốt|một thời gian|dài đến thế"],
        ["tc", "word", "FFD066", "mà đại dương|*vẫn còn mặn?"],
    ],
    2: [
        ["tc", "word", "FFD066", "Mình múc một cốc|nước sông trong"],
        ["tc", "word", "75F4FA", "và đặt vào|*chiếc đĩa sạch."],
        ["tc", "word", "FFD066", "Nếu cho nước|*bay hơi hết,"],
        ["tc", "word", "75F4FA", "bạn có thể thấy|một ít cặn còn lại."],
        ["tc", "word", "FFD066", "Bao nhiêu trong đó|là chất tan"],
        ["tc", "word", "75F4FA", "còn phụ thuộc|*nguồn nước"],
        ["tc", "word", "FFD066", "và những hạt|lơ lửng đi cùng."],
        ["tc", "word", "75F4FA", "Nhưng chỉ riêng|tên gọi|*nước ngọt"],
        ["tc", "word", "FFD066", "đã dễ khiến ta|quên rằng"],
        ["tc", "word", "75F4FA", "nước sông vẫn|mang theo nhiều|*ion hòa tan."],
    ],
    3: [
        ["tc", "word", "75F4FA", "Theo một giọt mưa|xuống mặt đất."],
        ["tc", "word", "FFD066", "Nó hòa tan một phần|*carbon dioxide,"],
        ["tc", "word", "75F4FA", "len qua những khe đá|và tham gia"],
        ["tc", "word", "FFD066", "quá trình phong hóa|hóa học."],
        ["tc", "word", "75F4FA", "Từng lượng nhỏ ion|được giải phóng|khỏi khoáng vật."],
        ["tc", "word", "FFD066", "Nước ngầm, suối|và sông"],
        ["tc", "word", "75F4FA", "vận chuyển chúng|*ra biển."],
        ["tc", "word", "FFD066", "Mỗi cốc có thể|chứa rất ít,"],
        ["tc", "word", "75F4FA", "còn cả một con sông|thì chở hàng"],
        ["tc", "word", "FFD066", "liên tục|*suốt năm."],
        ["tc", "word", "75F4FA", "Thử cộng tất cả|những chuyến hàng|vô hình ấy"],
        ["tc", "word", "FFD066", "qua hàng triệu năm,|bạn sẽ hiểu"],
        ["tc", "word", "75F4FA", "tại sao lượng rất nhỏ|trong mỗi lít|lại đáng kể."],
    ],
    4: [
        ["tc", "word", "FFD066", "Khi Mặt Trời|làm nước biển|*bay hơi,"],
        ["tc", "word", "75F4FA", "các phân tử nước|có thể rời mặt biển,"],
        ["tc", "word", "FFD066", "còn phần lớn|muối hòa tan|*vẫn ở lại."],
        ["tc", "word", "75F4FA", "Hơi nước đi xa,|tạo mây,"],
        ["tc", "word", "FFD066", "rơi thành mưa|rồi lại chảy qua|*đất đá."],
        ["tc", "word", "75F4FA", "Chiếc cốc dùng để|ví von lúc đầu"],
        ["tc", "word", "FFD066", "còn thiếu chính|*lối ra|đặc biệt này."],
    ],
    5: [
        ["tc", "word", "75F4FA", "Vậy biển có|*mặn lên mãi|không?"],
        ["tc", "word", "FFD066", "Bây giờ ta cần|nhìn cả dưới đáy."],
        ["tc", "word", "75F4FA", "Nước biển có thể|phản ứng với|*đá nóng"],
        ["tc", "word", "FFD066", "trong vỏ đại dương,|nhận thêm|một số chất"],
        ["tc", "word", "75F4FA", "và mất đi|những chất khác."],
        ["tc", "word", "FFD066", "Sinh vật cũng lấy ion|để tạo phần cứng."],
        ["tc", "word", "75F4FA", "Một phần vật chất|cuối cùng nằm lại"],
        ["tc", "word", "FFD066", "trong trầm tích|hoặc kết tinh|thành các lớp muối."],
    ],
    6: [
        ["tc", "word", "FFD066", "Độ mặn còn khác nhau|giữa từng vùng biển."],
        ["tc", "word", "75F4FA", "Gần cửa sông|vừa có lũ lớn,"],
        ["tc", "word", "FFD066", "nước bề mặt|hoàn toàn có thể|*nhạt đi"],
        ["tc", "word", "75F4FA", "như cốc nước|bạn dự đoán."],
        ["tc", "word", "FFD066", "Nhưng để hiểu|*cả đại dương,"],
        ["tc", "word", "75F4FA", "ta phải theo dõi|đồng thời lượng nước|và lượng muối"],
        ["tc", "word", "FFD066", "đi qua từng|cửa vào, cửa ra."],
        ["tc", "word", "75F4FA", "Dòng sông tưởng|chỉ đến để|*pha loãng"],
        ["tc", "word", "FFD066", "lại chính là một|trong những con đường|*chở muối ra biển."],
    ],
}
GIU_CUM = {1: ['cửa sông', 'nước ngọt'], 2: ['nước ngọt'], 3: ['carbon dioxide', 'khoáng vật'], 4: ['Mặt Trời'], 5: ['trầm tích'], 6: ['pha loãng']}
CANH = [
    (1, "Chiếc cốc và đại dương", khung1, 15.566666666666666, False, False),
    (2, "Thứ còn lại trên đĩa", khung2, 19.4, 0.12, False),
    (3, "Từ đá ra sông", khung3, 28.05, 0.12, False),
    (4, "Nước rời đi", khung4, 15.733333333333333, 0.12, False),
    (5, "Muối cũng có lối ra", khung5, 18.583333333333332, 0.12, False),
    (6, "Trở lại cửa sông", khung6, 21.433333333333334, 0.12, True),
]
marks = loi_doc.nhip_chu(GOC / "voice")
voices = loi_doc.doc_kich_ban(GOC / "script.txt")
cards = {k: layout(voices[k], DAN_CHU[k], D, marks[f"{k:02}"], keep=GIU_CUM[k])
         for k, _, _, D, *_ in CANH}
CUM = {k: [(c.text, c.start, c.end) for c in row] for k, row in cards.items()}
CUES = {}
KHUNG = [(k, name, bind(fn, cards[k]), D, a, z) for k, name, fn, D, a, z in CANH]
CUE_AM = [
    dict(khung=1, t_hh=5.45, am="bubble", muc=-34, ly_do="Dòng nước vào cốc", can="dinh", lech_dinh=0),
    dict(khung=2, t_hh=4.98, am="swish", muc=-39, ly_do="Vũng nước thu hẹp", can="dinh", lech_dinh=0),
    dict(khung=3, t_hh=9.59, am="bubble", muc=-34, ly_do="Ion tách khỏi đá", can="dinh", lech_dinh=0),
    dict(khung=4, t_hh=7.65, am="sparkle", muc=-34, ly_do="Mây hình thành", can="dinh", lech_dinh=0),
    dict(khung=5, t_hh=3.54, am="downlifter", muc=-34, ly_do="Hạ đến đáy biển", can="dinh", lech_dinh=0),
    dict(khung=6, t_hh=19.96, am="reveal", muc=-34, ly_do="Chất tan tới cửa biển", can="dinh", lech_dinh=0),
]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B", loc_click=True),
    nhac=dict(mood={1:"bi_an", 2:"kham_pha", 3:"kham_pha", 4:"nhe_nhang", 5:"bi_an", 6:"nhe_nhang"}, duck_db=-12, muc_db=-1.5),
    ambience=None, sfx=dict(duck_db=-4, cue=CUE_AM), master=dict(lufs=-14., tran_db=-2.3),
    xuat_stem=True, khep_cuoi_s=.65)
