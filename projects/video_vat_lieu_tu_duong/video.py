from pathlib import Path
from tools import loi_doc
from core.chu_dong import bind, layout
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Đường có thể thay một phần dầu mỏ trong nhà máy vật liệu không?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
CHU_DE = NEN = None
TU_DONG_AM = False
GOC = Path(__file__).parent
DAN_CHU = {
    1: [
        ["tc", "word", "FFCA6C", "Đặt hai lọ|*tinh thể trắng|cạnh nhau,"],
        ["tc", "word", "A1FAC4", "một lọ có nguồn|nguyên liệu từ|*ngành hóa dầu,"],
        ["tc", "word", "FFCA6C", "lọ kia bắt đầu|*từ đường."],
        ["tc", "word", "A1FAC4", "Cả hai đều chứa|cùng một chất tên|*succinic acid,"],
        ["tc", "word", "FFCA6C", "có thể dùng làm|*mắt xích"],
        ["tc", "word", "A1FAC4", "để tạo nhiều vật liệu|khác nhau."],
        ["tc", "word", "FFCA6C", "Bằng cách nào|một nguyên liệu ngọt"],
        ["tc", "word", "A1FAC4", "lại bước được vào|công việc vốn dành|*cho dầu mỏ?"],
    ],
    2: [
        ["tc", "word", "A1FAC4", "Hãy mở|*bản đồ carbon."],
        ["tc", "word", "FFCA6C", "Trong phân tử đường|có những nguyên tử|*carbon"],
        ["tc", "word", "A1FAC4", "từng được cây lấy|từ khí carbon dioxide|qua quang hợp."],
        ["tc", "word", "FFCA6C", "Cây dùng năng lượng|*ánh sáng"],
        ["tc", "word", "A1FAC4", "để xây dựng|chất hữu cơ."],
        ["tc", "word", "FFCA6C", "Đến nhà máy,|người ta có trong tay"],
        ["tc", "word", "A1FAC4", "những phân tử|đã mang sẵn một|*bộ khung carbon"],
        ["tc", "word", "FFCA6C", "và nhiều nhóm|chứa oxygen."],
    ],
    3: [
        ["tc", "word", "FFCA6C", "Muốn biến bộ khung ấy|thành sản phẩm khác,"],
        ["tc", "word", "A1FAC4", "một hướng là dùng|quá trình lên men."],
        ["tc", "word", "FFCA6C", "Thay vì tưởng tượng|một nồi đường"],
        ["tc", "word", "A1FAC4", "cứ đun lên|rồi tự đổi màu,"],
        ["tc", "word", "FFCA6C", "hãy hình dung|bên trong tế bào"],
        ["tc", "word", "A1FAC4", "có nhiều phản ứng|*nối tiếp nhau."],
        ["tc", "word", "FFCA6C", "Mỗi phản ứng|do các enzyme|hỗ trợ,"],
        ["tc", "word", "A1FAC4", "giúp chuyển dòng|vật chất từ|nguyên liệu ban đầu"],
        ["tc", "word", "FFCA6C", "tới những|*phân tử mới."],
    ],
    4: [
        ["tc", "word", "A1FAC4", "Một quy trình từng|được Cơ quan"],
        ["tc", "word", "FFCA6C", "Bảo vệ Môi trường|Hoa Kỳ ghi nhận"],
        ["tc", "word", "A1FAC4", "đã sử dụng quá trình|*lên men glucose"],
        ["tc", "word", "FFCA6C", "để sản xuất|*succinic acid|ở quy mô công nghiệp."],
        ["tc", "word", "A1FAC4", "Phân tử sản phẩm|có hai đầu"],
        ["tc", "word", "FFCA6C", "có thể tiếp tục|tham gia phản ứng|*tạo liên kết."],
        ["tc", "word", "A1FAC4", "Nhờ đặc điểm ấy,|nó có thể trở thành"],
        ["tc", "word", "FFCA6C", "một thành phần|để sản xuất"],
        ["tc", "word", "A1FAC4", "một số loại|*polymer."],
    ],
    5: [
        ["tc", "word", "FFCA6C", "Nhưng khi bước ra|khỏi khu vực lên men,"],
        ["tc", "word", "A1FAC4", "bạn chưa có ngay|lọ tinh thể trắng|ở đầu phim."],
        ["tc", "word", "FFCA6C", "Sản phẩm còn nằm|trong hỗn hợp"],
        ["tc", "word", "A1FAC4", "chứa nước cùng|nhiều chất khác."],
        ["tc", "word", "FFCA6C", "Khâu thu hồi,|làm sạch và cô đặc"],
        ["tc", "word", "A1FAC4", "có thể cần|*năng lượng,"],
        ["tc", "word", "FFCA6C", "hóa chất và|*thiết bị."],
        ["tc", "word", "A1FAC4", "Nếu chỉ quay cảnh|đường đi vào|rồi nhựa đi ra,"],
        ["tc", "word", "FFCA6C", "ta đã bỏ qua|một phần đáng kể|của nhà máy."],
    ],
    6: [
        ["tc", "word", "A1FAC4", "Vậy lần sau gặp nhãn|nguyên liệu sinh học,"],
        ["tc", "word", "FFCA6C", "hãy tách|*ba câu hỏi."],
        ["tc", "word", "A1FAC4", "Carbon đến|*từ đâu?"],
        ["tc", "word", "FFCA6C", "Quá trình sản xuất|tiêu tốn những gì?"],
        ["tc", "word", "A1FAC4", "Và sau khi dùng xong,|vật liệu có thể|*đi đâu?"],
        ["tc", "word", "FFCA6C", "Đổi từ dầu mỏ|*sang đường"],
        ["tc", "word", "A1FAC4", "chủ yếu trả lời|*câu đầu."],
        ["tc", "word", "FFCA6C", "Muốn biết một|sản phẩm có thực sự"],
        ["tc", "word", "A1FAC4", "giảm gánh nặng|*môi trường,"],
        ["tc", "word", "FFCA6C", "vẫn phải tìm đáp án|cho cả hai câu|*còn lại."],
    ],
}
GIU_CUM = {1: ['succinic acid', 'hóa dầu'], 2: ['carbon dioxide', 'quang hợp'], 3: ['lên men', 'tế bào'], 4: ['succinic acid', 'Hoa Kỳ'], 5: ['lên men', 'cô đặc'], 6: ['dầu mỏ', 'môi trường']}
CANH = [
    (1, "Hai lọ giống nhau", khung1, 19.4, False, False),
    (2, "Carbon từ chiếc lá", khung2, 18.433333333333334, 0.12, False),
    (3, "Đường biến đổi ra sao?", khung3, 19.766666666666666, 0.12, False),
    (4, "Một mắt xích", khung4, 20.133333333333333, 0.12, False),
    (5, "Trước khi vào lọ", khung5, 20.516666666666666, 0.12, False),
    (6, "Ba câu hỏi trên nhãn", khung6, 20.75, 0.12, True),
]
marks = loi_doc.nhip_chu(GOC / "voice")
# First syllable measured on these takes after the isolated breath.
for k, onset in ((1, 1.04), (5, .84), (6, .74)):
    marks[f"{k:02}"][0][1] = onset
voices = loi_doc.doc_kich_ban(GOC / "script.txt")
cards = {k: layout(voices[k], DAN_CHU[k], D, marks[f"{k:02}"], keep=GIU_CUM[k])
         for k, _, _, D, *_ in CANH}
CUM = {k: [(c.text, c.start, c.end) for c in row] for k, row in cards.items()}
CUES = {}
KHUNG = [(k, name, bind(fn, cards[k]), D, a, z) for k, name, fn, D, a, z in CANH]
CUE_AM = [
    dict(khung=1, t_hh=2.64, am="glass_ping", muc=-34, ly_do="Hai lọ cạnh nhau", can="dinh", lech_dinh=0),
    dict(khung=2, t_hh=7.49, am="sparkle", muc=-34, ly_do="Lá nhận ánh sáng", can="dinh", lech_dinh=0),
    dict(khung=3, t_hh=10.1, am="bubble", muc=-34, ly_do="Cận cảnh tế bào", can="dinh", lech_dinh=0),
    dict(khung=4, t_hh=14.46, am="swish", muc=-34, ly_do="Đổi sang hình mắt xích", can="dinh", lech_dinh=0),
    dict(khung=5, t_hh=12.26, am="swoop", muc=-34, ly_do="Năng lượng trong nhà máy", can="dinh", lech_dinh=0),
    dict(khung=6, t_hh=18.97, am="reveal", muc=-34, ly_do="Hai câu hỏi còn lại", can="dinh", lech_dinh=0),
]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B", loc_click=True, khoang_lang={1: (0.0, 0.37, '51e46d2964738b3a38561ca5ff6ee9a2ad177d52429cc633ebffb194950dd55e'), 5: (0.0, 0.37, 'f1c03a648c491befa60031a88fe32c8e39458fb2c1867417e0638f793c29fef1'), 6: (0.0, 0.37, 'addb515da89a9d6142c22d7701305c738cc1b1e1f69574105a55b6dcb50c4cf1')}),
    nhac=dict(mood={1:"bi_an", 2:"kham_pha", 3:"kham_pha", 4:"nhe_nhang", 5:"bi_an", 6:"nhe_nhang"}, duck_db=-12, muc_db=-1.5),
    ambience=None, sfx=dict(duck_db=-4, cue=CUE_AM), master=dict(lufs=-14., tran_db=-2.3),
    xuat_stem=True, khep_cuoi_s=.65)
