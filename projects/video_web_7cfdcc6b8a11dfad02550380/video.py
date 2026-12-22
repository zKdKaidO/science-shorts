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
TEN = 'Bụi đen từ Bennu kể gì về vị mặn của nước đã biến mất?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Người ta đã mang một ít bụi đen từ một tiểu hành tinh về Trái Đất. Mình muốn hỏi bạn một câu nghe hơi kỳ. Nước từng thấm qua vật liệu này là nước nhạt hay nước mặn?', 0.0, 10.366666666666667)], 2: [('Trong hộp chẳng có chai nước nào đi kèm. Ngay cả nếu lật từng hòn đá nhỏ lên, thứ bạn tìm được cũng chỉ là những hạt rắn.', 0.0, 8.1)], 3: [('Mình để hai chiếc đĩa sạch ở đây. Đĩa bên trái nhận vài giọt nước cất. Đĩa bên phải nhận vài giọt nước có hòa muối. Tới chiều cả hai đều khô, nhưng nếu rọi đèn ngang mặt đĩa, bạn có thể tìm lại được đĩa nào từng đựng nước muối. Ở đó có những tinh thể bé xíu, lấp lánh khi mình nghiêng đĩa.', 0.0, 18.75)], 4: [('Giờ mình làm khó hơn một chút. Trong cùng một cốc nước có nhiều loại chất tan khác nhau. Khi nước mất dần, những thứ còn lại chen chúc trong một thể tích ngày càng nhỏ. Sẽ tới lúc một chất bắt đầu tách ra thành tinh thể, trong khi nhiều chất khác vẫn còn nằm trong dung dịch. Để cốc cạn thêm, lại có một loại tinh thể mới xuất hiện.', 0.0, 20.7)], 5: [('Vậy nếu chỉ tìm thấy một hạt muối, bạn biết có muối. Còn nếu gặp cả một bộ khoáng vật vốn hình thành ở những chặng khác nhau của quá trình nước cạn, bạn có thể thử đọc lại diễn biến của cả cốc nước. Đây là lý do nhóm nghiên cứu phải soi rất kỹ những mẩu vật chất từ tiểu hành tinh Bennu.', 0.0, 17.966666666666665)], 6: [('Mẫu được đưa về Trái Đất năm hai nghìn không trăm hai mươi ba. Khi phân tích, các nhà khoa học đã nhận ra dấu vết của mười một loại khoáng vật có thể hình thành khi nước chứa muối bốc hơi dần. Trong số đó có cả khoáng vật tạo nên loại muối ăn quen thuộc trong bếp. Và mỗi loại đi cùng lại thêm một điều kiện cho lời giải.', 0.0, 20.1)], 7: [('Có một lý do rất đáng công cho chuyến đi lấy mẫu tận nơi. Bạn nhỏ lại một giọt nước lên đĩa muối lúc nãy xem. Những cạnh tinh thể rõ ràng bắt đầu biến mất. Nhiều dấu vết dễ tan như thế có thể bị thay đổi nếu một hòn đá rơi xuống đất rồi nằm ngoài trời trước khi có người nhặt được. Giữ mẫu cẩn thận giúp giữ cả câu chuyện bên trong.', 0.0, 20.433333333333334)], 8: [('Thế có phải từng có cả một biển nước trên bề mặt Bennu trông như hôm nay? Những hạt ấy chưa kể được xa đến thế. Chúng cho biết trong quá khứ, vật liệu tạo nên tiểu hành tinh này đã từng trải qua một giai đoạn có nước mặn cô đặc dần. Giống hai chiếc đĩa trên bàn, nước đi mất rồi vẫn để lại lời đáp cho câu hỏi đầu tiên.', 0.0, 20.683333333333334)]}
DAN_CHU = {1: [['tc', 'word', 'FFD78E', 'Người ta đã mang một ít|bụi đen từ một tiểu hành tinh'], ['tc', 'word', 'FFD78E', 'về Trái Đất.'], ['tc', 'word', 'FFD78E', 'Mình muốn hỏi bạn|một câu nghe hơi kỳ.'], ['tc', 'word', 'FFD78E', 'Nước từng thấm qua vật|liệu này là nước nhạt hay'], ['tc', 'word', 'FFD78E', '*nước mặn?']], 2: [['bc', 'word', 'A7E5FF', 'Trong hộp chẳng có|chai nước nào đi kèm.'], ['bc', 'word', 'A7E5FF', 'Ngay cả nếu lật|từng hòn đá nhỏ lên,'], ['bc', 'word', 'A7E5FF', 'thứ bạn tìm được cũng chỉ|là những hạt rắn.']], 3: [['tc', 'word', 'FFE1A1', 'Mình để hai chiếc|đĩa sạch ở đây.'], ['tc', 'word', 'FFE1A1', 'Đĩa bên trái nhận|vài giọt nước cất.'], ['tc', 'word', 'FFE1A1', 'Đĩa bên phải nhận vài|giọt nước có hòa muối.'], ['tc', 'word', 'FFE1A1', 'Tới chiều cả hai đều khô,|nhưng nếu rọi đèn ngang'], ['tc', 'word', 'FFE1A1', 'mặt đĩa, bạn có thể|tìm lại được đĩa'], ['tc', 'word', 'FFE1A1', 'nào từng đựng nước muối.'], ['tc', 'word', 'FFE1A1', 'Ở đó có|những tinh thể bé xíu,'], ['tc', 'word', 'FFE1A1', '*lấp lánh|khi mình nghiêng đĩa.']], 4: [['bc', 'word', '93EEFF', 'Giờ mình làm khó hơn một chút.'], ['bc', 'word', '93EEFF', 'Trong cùng một cốc nước có|nhiều loại chất tan khác nhau.'], ['bc', 'word', '93EEFF', 'Khi nước mất dần,|những thứ còn lại chen'], ['bc', 'word', '93EEFF', 'chúc trong một thể|tích ngày càng nhỏ.'], ['bc', 'word', '93EEFF', 'Sẽ tới lúc một chất bắt|đầu tách ra thành tinh thể,'], ['bc', 'word', '93EEFF', 'trong khi nhiều chất khác|vẫn còn nằm trong dung dịch.'], ['bc', 'word', '93EEFF', 'Để cốc cạn thêm,|lại có một loại'], ['bc', 'word', '93EEFF', 'tinh thể mới xuất hiện.']], 5: [['tc', 'word', 'FFE2A4', 'Vậy nếu chỉ tìm|thấy một hạt muối,'], ['tc', 'word', 'FFE2A4', 'bạn biết có muối.'], ['tc', 'word', 'FFE2A4', 'Còn nếu gặp cả một bộ|khoáng vật vốn hình thành'], ['tc', 'word', 'FFE2A4', 'ở những chặng khác nhau|của quá trình nước cạn,'], ['tc', 'word', 'FFE2A4', 'bạn có thể thử đọc|lại diễn biến của cả cốc nước.'], ['tc', 'word', 'FFE2A4', 'Đây là lý do|nhóm nghiên cứu phải soi'], ['tc', 'word', 'FFE2A4', 'rất kỹ những mẩu vật|chất từ tiểu hành tinh Bennu.']], 6: [['tc', 'word', 'A2F5E3', 'Mẫu được đưa về'], ['tc', 'word', 'A2F5E3', 'Trái Đất năm hai nghìn|không trăm|hai mươi ba.'], ['tc', 'word', 'A2F5E3', 'Khi phân tích,|các nhà khoa học'], ['tc', 'word', 'A2F5E3', 'đã nhận ra dấu vết của|*mười một|loại khoáng vật có thể'], ['tc', 'word', 'A2F5E3', 'hình thành khi nước'], ['tc', 'word', 'A2F5E3', 'chứa muối bốc hơi dần.'], ['tc', 'word', 'A2F5E3', 'Trong số đó có cả|khoáng vật tạo nên loại'], ['tc', 'word', 'A2F5E3', 'muối ăn quen thuộc trong bếp.'], ['tc', 'word', 'A2F5E3', 'Và mỗi loại đi cùng lại thêm|một điều kiện cho lời giải.']], 7: [['bc', 'word', 'A2EFFF', 'Có một lý do|rất đáng công cho chuyến'], ['bc', 'word', 'A2EFFF', 'đi lấy mẫu tận nơi.'], ['bc', 'word', 'A2EFFF', 'Bạn nhỏ lại một giọt nước|lên đĩa muối lúc nãy xem.'], ['bc', 'word', 'A2EFFF', 'Những cạnh tinh thể rõ|ràng bắt đầu biến mất.'], ['bc', 'word', 'A2EFFF', 'Nhiều dấu vết dễ tan như|thế có thể bị thay đổi'], ['bc', 'word', 'A2EFFF', 'nếu một hòn đá rơi xuống đất|rồi nằm ngoài trời trước'], ['bc', 'word', 'A2EFFF', 'khi có người nhặt được.'], ['bc', 'word', 'A2EFFF', 'Giữ mẫu cẩn thận giúp|giữ cả câu chuyện bên trong.']], 8: [['tc', 'word', 'FFE39A', 'Thế có phải từng có cả|một biển nước trên bề mặt'], ['tc', 'word', 'FFE39A', 'Bennu trông như hôm nay?'], ['tc', 'word', 'FFE39A', 'Những hạt ấy chưa|kể được xa đến thế.'], ['tc', 'word', 'FFE39A', 'Chúng cho biết trong quá khứ,|vật liệu tạo nên tiểu'], ['tc', 'word', 'FFE39A', 'hành tinh này đã từng|trải qua một giai đoạn'], ['tc', 'word', 'FFE39A', 'có nước mặn cô đặc dần.'], ['tc', 'word', 'FFE39A', 'Giống hai chiếc đĩa trên bàn,|nước đi mất rồi vẫn để lại'], ['tc', 'word', 'FFE39A', '*lời đáp|cho câu hỏi đầu tiên.']]}
GIU_CUM = {1: ['tiểu hành tinh', 'nước mặn', 'hành tinh'], 2: ['hạt rắn'], 3: ['nước cất', 'hòa muối', 'tinh thể', 'có thể'], 4: ['tinh thể', 'dung dịch'], 5: ['khoáng vật', 'Bennu', 'hành tinh', 'có thể'], 6: ['mười một', 'khoáng vật', 'có thể'], 7: ['tinh thể', 'dễ tan', 'có thể'], 8: ['Bennu', 'nước mặn', 'bề mặt', 'hành tinh']}
CANH = [
    (1, 'Bụi đen vừa trở về', khung1, 10.366666666666667, False, False),
    (2, 'Hộp chỉ đựng đá', khung2, 8.1, 0.18, False),
    (3, 'Hai đĩa trên bàn', khung3, 18.75, 0.18, False),
    (4, 'Nhiều chất tan', khung4, 20.7, 0.18, False),
    (5, 'Bộ khoáng vật', khung5, 17.966666666666665, 0.18, False),
    (6, 'Khám phá từ mẫu', khung6, 20.1, 0.18, False),
    (7, 'Dấu dễ trôi', khung7, 20.433333333333334, 0.18, False),
    (8, 'Câu trả lời từ khoáng', khung8, 20.683333333333334, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 6.77, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Khoáng nhỏ bắt sáng trên đá'}, {'khung': 2, 't_hh': 3.07, 'am': 'click', 'muc': -35, 'ly_do': 'Nhíp chạm mẫu đá'}, {'khung': 3, 't_hh': 3.28, 'am': 'bubble', 'muc': -35, 'ly_do': 'Nước cất rơi vào đĩa trái'}, {'khung': 3, 't_hh': 5.74, 'am': 'bubble', 'muc': -35, 'ly_do': 'Nước muối rơi vào đĩa phải'}, {'khung': 3, 't_hh': 15.63, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Cạnh tinh thể lóe sáng khi nghiêng'}, {'khung': 4, 't_hh': 12.89, 'am': 'glass_ping', 'muc': -35, 'ly_do': 'Tinh thể đầu hình thành'}, {'khung': 4, 't_hh': 19.49, 'am': 'glass_ping', 'muc': -35, 'ly_do': 'Loại khoáng thứ hai xuất hiện'}, {'khung': 5, 't_hh': 13.56, 'am': 'swish', 'muc': -35, 'ly_do': 'Kính soi khoáng trên mặt đá'}, {'khung': 6, 't_hh': 8.74, 'am': 'reveal', 'muc': -35, 'ly_do': 'Đủ bộ khoáng trên vòng đếm'}, {'khung': 7, 't_hh': 4.78, 'am': 'bubble', 'muc': -35, 'ly_do': 'Giọt rơi lên đĩa muối'}, {'khung': 7, 't_hh': 18.16, 'am': 'thud', 'muc': -35, 'ly_do': 'Nắp đậy xuống'}, {'khung': 8, 't_hh': 16.52, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Tinh thể trên đĩa phải chiếu sáng'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
