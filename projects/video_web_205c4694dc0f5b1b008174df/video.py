"""Thay các khung kỹ thuật theo shot_plan.md. Mỗi lớp nền có thể tắt riêng."""
from pathlib import Path
from tools.moc_phu_de import cues_tu_moc
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8
from .captions import phu_de_theo_khung, co_phu_de
TEN = 'Vì sao viên bi nhám lại trượt dễ hơn viên bi nhẵn?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Có hai viên bi thủy tinh. Mình đã đánh bóng một viên. Viên kia, mình cố tình làm nhám đi một chút. Nếu phải kéo một viên trượt trên mặt kính, bạn chọn viên nào cho đỡ tốn sức? Khoan, đừng để nó lăn đi nhé. Lăn là sang một bài khác rồi.', 0.0, 14.933333333333334)], 2: [('Mình gắn lần lượt từng viên vào một cái giá, cho chúng tì lên cùng loại kính rồi kéo ngang. Đây là cách hình dung phép đo của một nhóm nghiên cứu ở Hà Lan. Họ làm thí nghiệm trong khí ni tơ rất khô. Và viên khiến máy phải kéo mạnh hơn, lại là viên vừa được đánh bóng.', 0.0, 17.316666666666666)], 3: [('Chênh nhau bao nhiêu? Cứ lấy hệ số ma sát của bề mặt nhẵn làm mốc một trăm. Với bề mặt nhám hơn trong phép so sánh này, con số chỉ còn khoảng bảy mươi. Lạ hơn nữa, ngay tại những chỗ hai mặt kính tì vào nhau, áp suất trung bình lại tăng lên gấp ba.', 0.0, 16.083333333333332)], 4: [('Đặt cả bàn tay lên bàn rồi nhấc lòng bàn tay lên, chỉ để đầu ngón tay đỡ cùng một sức nặng. Mỗi chỗ chạm bàn giờ chịu sức ép lớn hơn. Dưới kính hiển vi, chỗ hai mặt kính thật sự chạm nhau trông như những hòn đảo nhỏ. Cộng diện tích các đảo lại, viên nhám chạm vào kính ít hơn viên nhẵn.', 0.0, 18.216666666666665)], 5: [('Nhưng diện tích nhỏ đi thì liên quan gì đến chuyện kéo nhẹ tay hơn? Mình mượn một quả bóng bay nhé. Cọ lên tóc rồi nhấc bóng lên, mấy sợi tóc đi theo. Chẳng có giọt keo nào ở đây cả. Thứ đang kéo tóc bạn lên là lực hút tĩnh điện.', 0.0, 14.85)], 6: [('Hai mặt kính trượt lên nhau cũng có thể tích điện. Nhóm nghiên cứu đo được rằng mặt kính nhẵn vừa có nhiều chỗ áp sát hơn, vừa giữ lại nhiều điện tích hơn. Hai mặt hút nhau mạnh hơn, càng khó trượt. Nghe có lý đấy. Nhưng biết đâu thủ phạm vẫn là hình dạng của mấy chỗ gồ ghề?', 0.0, 17.983333333333334)], 7: [('Có một cách phân xử. Giữ nguyên tất cả những chỗ lồi lõm ấy, chỉ tìm cách làm mất điện tích. Nhóm nghiên cứu dùng tia Röntgen năng lượng thấp tạo ra các hạt mang điện trong khí xung quanh. Các hạt ấy giúp trung hòa điện tích trên kính. Đo lại, ma sát của hai bề mặt gần như bằng nhau.', 0.0, 18.05)], 8: [('Và đây mới là đoạn mình thích nhất. Cứ cho trượt tiếp, viên nhẵn lại bắt đầu bị níu mạnh hơn. Bạn chẳng cần làm nhám thêm hay đánh bóng lại viên nào cả. Chỉ riêng việc kéo nó đi một đoạn đã tạo ra thứ khiến đoạn đường tiếp theo khó kéo hơn. Đó là điện tích trên mặt kính.', 0.0, 17.2)]}
DAN_CHU = {1: [['tc', 'word', '7CEBF3', 'Có hai viên bi thủy tinh.'], ['tc', 'word', '7CEBF3', 'Mình đã đánh bóng một viên.'], ['tc', 'word', '7CEBF3', 'Viên kia, mình cố tình|làm nhám đi một chút.'], ['tc', 'word', '7CEBF3', 'Nếu phải kéo một viên|*trượt'], ['tc', 'word', '7CEBF3', 'trên mặt kính, bạn chọn|viên nào cho đỡ tốn sức?'], ['tc', 'word', '7CEBF3', 'Khoan, đừng để nó lăn đi nhé.'], ['tc', 'word', '7CEBF3', 'Lăn là sang một bài khác rồi.']], 2: [['tl', 'word', 'FFC08B', 'Mình gắn lần lượt từng|viên vào một cái giá,'], ['tl', 'word', 'FFC08B', 'cho chúng tì lên cùng|loại kính rồi kéo ngang.'], ['tl', 'word', 'FFC08B', 'Đây là cách hình dung|phép đo của một nhóm'], ['tl', 'word', 'FFC08B', 'nghiên cứu ở Hà Lan.'], ['tl', 'word', 'FFC08B', 'Họ làm thí nghiệm trong|khí ni tơ rất khô.'], ['tl', 'word', 'FFC08B', 'Và viên khiến máy phải|*kéo mạnh hơn,'], ['tl', 'word', 'FFC08B', 'lại là viên vừa được đánh bóng.']], 3: [['tc', 'word', '7CEBF3', 'Chênh nhau bao nhiêu?'], ['tc', 'word', '7CEBF3', 'Cứ lấy hệ số ma sát|của bề mặt nhẵn'], ['tc', 'word', '7CEBF3', 'làm mốc một trăm.'], ['tc', 'word', '7CEBF3', 'Với bề mặt nhám hơn|trong phép so sánh này,'], ['tc', 'word', '7CEBF3', 'con số chỉ còn khoảng|*bảy mươi.'], ['tc', 'word', '7CEBF3', 'Lạ hơn nữa,|ngay tại những chỗ hai'], ['tc', 'word', '7CEBF3', 'mặt kính tì vào nhau,|áp suất trung bình lại tăng lên'], ['tc', 'word', '7CEBF3', '*gấp ba.']], 4: [['bc', 'word', 'FFC08B', 'Đặt cả bàn tay lên bàn|rồi nhấc lòng bàn tay lên,'], ['bc', 'word', 'FFC08B', 'chỉ để đầu ngón tay|đỡ cùng một sức nặng.'], ['bc', 'word', 'FFC08B', 'Mỗi chỗ chạm bàn giờ|chịu sức ép lớn hơn.'], ['bc', 'word', 'FFC08B', 'Dưới kính hiển vi,|chỗ hai mặt kính thật'], ['bc', 'word', 'FFC08B', 'sự chạm nhau trông như những|*hòn đảo'], ['bc', 'word', 'FFC08B', 'nhỏ.'], ['bc', 'word', 'FFC08B', 'Cộng diện tích các đảo lại,|viên nhám chạm vào'], ['bc', 'word', 'FFC08B', 'kính ít hơn viên nhẵn.']], 5: [['tr', 'word', '7CEBF3', 'Nhưng diện tích nhỏ đi|thì liên quan gì'], ['tr', 'word', '7CEBF3', 'đến chuyện kéo nhẹ tay hơn?'], ['tr', 'word', '7CEBF3', 'Mình mượn một quả|bóng bay nhé.'], ['tr', 'word', '7CEBF3', 'Cọ lên tóc rồi nhấc bóng lên,|mấy sợi tóc đi theo.'], ['tr', 'word', '7CEBF3', 'Chẳng có giọt keo|nào ở đây cả.'], ['tr', 'word', '7CEBF3', 'Thứ đang kéo tóc bạn lên là|*lực hút'], ['tr', 'word', '7CEBF3', 'tĩnh điện.']], 6: [['tl', 'word', 'FFC08B', 'Hai mặt kính trượt lên|nhau cũng có thể tích điện.'], ['tl', 'word', 'FFC08B', 'Nhóm nghiên cứu đo được rằng|mặt kính nhẵn vừa có'], ['tl', 'word', 'FFC08B', 'nhiều chỗ áp sát hơn,|vừa giữ lại nhiều điện tích hơn.'], ['tl', 'word', 'FFC08B', 'Hai mặt hút nhau|*mạnh hơn,'], ['tl', 'word', 'FFC08B', 'càng khó trượt.'], ['tl', 'word', 'FFC08B', 'Nghe có lý đấy.'], ['tl', 'word', 'FFC08B', 'Nhưng biết đâu thủ|phạm vẫn là hình dạng'], ['tl', 'word', 'FFC08B', 'của mấy chỗ gồ ghề?']], 7: [['tc', 'word', '7CEBF3', 'Có một cách phân xử.'], ['tc', 'word', '7CEBF3', 'Giữ nguyên tất cả|những chỗ lồi lõm ấy,'], ['tc', 'word', '7CEBF3', 'chỉ tìm cách làm mất điện tích.'], ['tc', 'word', '7CEBF3', 'Nhóm nghiên cứu dùng|tia Röntgen năng lượng thấp'], ['tc', 'word', '7CEBF3', 'tạo ra các hạt mang|điện trong khí xung quanh.'], ['tc', 'word', '7CEBF3', 'Các hạt ấy giúp trung|hòa điện tích trên kính.'], ['tc', 'word', '7CEBF3', 'Đo lại, ma sát|của hai bề mặt'], ['tc', 'word', '7CEBF3', '*gần như bằng nhau.']], 8: [['tl', 'word', 'FFC08B', 'Và đây mới là|đoạn mình thích nhất.'], ['tl', 'word', 'FFC08B', 'Cứ cho trượt tiếp,|viên nhẵn lại bắt đầu bị'], ['tl', 'word', 'FFC08B', '*níu mạnh hơn.'], ['tl', 'word', 'FFC08B', 'Bạn chẳng cần làm nhám thêm|hay đánh bóng lại viên nào cả.'], ['tl', 'word', 'FFC08B', 'Chỉ riêng việc kéo nó|đi một đoạn đã tạo'], ['tl', 'word', 'FFC08B', 'ra thứ khiến đoạn đường|tiếp theo khó kéo hơn.'], ['tl', 'word', 'FFC08B', 'Đó là điện tích trên mặt kính.']]}
GIU_CUM = {1: ['viên bi', 'thủy tinh'], 2: ['ni tơ'], 3: ['hệ số ma sát', 'áp suất', 'bề mặt'], 4: ['ngón tay', 'diện tích'], 5: ['bóng bay', 'tĩnh điện', 'diện tích'], 6: ['điện tích', 'hình dạng', 'có thể'], 7: ['tia Röntgen', 'bề mặt'], 8: ['điện tích']}
CANH = [
    (1, 'Chọn một viên', khung1, 14.933333333333334, False, False),
    (2, 'Kết quả ngược', khung2, 17.316666666666666, 0.18, False),
    (3, 'Hai thước đo', khung3, 16.083333333333332, 0.18, False),
    (4, 'Những đảo tiếp xúc', khung4, 18.216666666666665, 0.18, False),
    (5, 'Bóng bay', khung5, 14.85, 0.18, False),
    (6, 'Ai đang níu lại', khung6, 17.983333333333334, 0.18, False),
    (7, 'Công tắc phân xử', khung7, 18.05, 0.18, False),
    (8, 'Kéo thêm một đoạn', khung8, 17.2, 0.18, False),
]
GOC = Path(__file__).parent
CUM = phu_de_theo_khung(GOC, CANH, CHIA_CUM)
if DAN_CHU:
    # Whole-scene validation spans are superseded by the actual cards below.
    CHIA_CUM = {k: v for k, v in CHIA_CUM.items() if k not in DAN_CHU}
    from core.chu_dong import bind, layout
    from tools import loi_doc
    marks = loi_doc.nhip_chu(GOC / "voice")
    cards = {}
    for k, _, _, D, *_ in CANH:
        if k in DAN_CHU:
            words = " ".join(text for text, _, _ in CUM[k])
            cards[k] = layout(words, DAN_CHU[k], D, marks.get(f"{k:02d}", ()), keep=GIU_CUM.get(k, ()))
            CUM[k] = [(card.text, card.start, card.end) for card in cards[k]]
    if set(cards) != set(DAN_CHU):
        raise ValueError("DAN_CHU có số khung ngoài CANH")
# Mốc trong cards đã theo thời gian thực. Chỉ ánh xạ phần còn lại.
legacy = {k: v for k, v in CUM.items() if k not in DAN_CHU}
CUES = cues_tu_moc(GOC / "voice", legacy) if legacy else {}
KHUNG = [(k, ten, bind(fn, cards[k]) if k in DAN_CHU else co_phu_de(fn, CUM[k]), D, vao, ra)
         for k, ten, fn, D, vao, ra in CANH]

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': 'phong', 'sfx': {'cue': [{'khung': 1, 't_hh': 2.1, 'am': 'tick', 'muc': -33, 'ly_do': 'Ảnh thật hộp bi [3] mở ra hai viên ký hiệu xanh và cam'}, {'khung': 2, 't_hh': 4.74, 'am': 'pop', 'muc': -33, 'ly_do': 'Đưa hai giá đỡ xuống theo phương thẳng đứng'}, {'khung': 3, 't_hh': 9.1, 'am': 'tick', 'muc': -33, 'ly_do': 'So cột xanh mốc 100 với cột cam khoảng 70'}, {'khung': 5, 't_hh': 7.28, 'am': 'shimmer', 'muc': -33, 'ly_do': 'Đưa bóng gần một lọn tóc, kéo bóng lên để tóc dựng theo'}, {'khung': 6, 't_hh': 7.7, 'am': 'tick', 'muc': -33, 'ly_do': 'Chấm điện tích xuất hiện dọc vùng đã trượt'}, {'khung': 7, 't_hh': 12.66, 'am': 'suck', 'muc': -33, 'ly_do': 'Khóa hình dáng bề mặt trước và sau trung hòa'}, {'khung': 8, 't_hh': 2.42, 'am': 'ding', 'muc': -33, 'ly_do': 'Cho trượt trở lại, giữ kim cam xấp xỉ mức cũ và nâng dần kim xanh'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
