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
TEN = 'Vì sao thêm nước vào phô mai lại cứu được đĩa mì?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Bạn vừa trút mì ra rổ. Có một cốc nước đục bên cạnh, người nấu đã dặn đi dặn lại là để dành cốc ấy cho mình. Bây giờ bạn bào phô mai thật mịn, cho vào chảo mì nóng và đảo.', 0.0, 11.016666666666667)], 2: [('Đúng lúc đáng lẽ phải có một lớp sốt óng bám quanh từng sợi, cả đám phô mai kéo nhau thành một cục dính trên đũa.', 0.0, 7.566666666666666)], 3: [('Món mì này của Ý nhìn qua dễ đến mức mình có thể kể hết nguyên liệu trong một hơi. Mì, phô mai cứng và tiêu đen. Vậy thứ gì làm nó lúc thành sốt, lúc lại thành những sợi dai nhằng? Một nhóm các nhà vật lý đã quyết định bắt đầu lại từ đầu. Họ tạm gác cả mì lẫn hạt tiêu sang một bên.', 0.0, 18.133333333333333)], 4: [('Đầu tiên hãy theo một mẩu phô mai bé xíu vào nước. Trong mẩu ấy có chất béo và có cả những phân tử đạm. Muốn múc thìa sốt lên thấy mượt, mình cần các thành phần ấy phân tán thật đều. Nếu từng đám đạm tìm đến nhau, dính lại rồi kéo thêm những đám khác vào, bạn sẽ thấy lợn cợn ngay trên mặt thìa.', 0.0, 19.15)], 5: [('Lúc này bật bếp to có vẻ là cách rất hợp lý. Bơ gặp nóng thì chảy ra, chắc cục phô mai cũng thế. Rắc rối là nhiệt còn làm thay đổi các phân tử đạm bên trong. Khi nhiệt độ lên quá cao, chúng càng dễ bám vào nhau. Tay bạn đang cố đánh cho tơi ra, còn chiếc chảo bên dưới lại giúp chúng kết thành cục.', 0.0, 19.15)], 6: [('Giờ đến lượt cốc nước đục. Trong lúc luộc, một phần tinh bột từ mì đã đi vào nước. Khi có đủ tinh bột trong hỗn hợp, các đám đạm khó tụ thành những cục lớn hơn. Cứ thử hình dung mình chụp lại mặt sốt sau mỗi lần thay lượng tinh bột, rồi xếp các bức ảnh thành hàng, từ ít đến nhiều.', 0.0, 17.666666666666668)], 7: [('Làm thêm nhiều hàng như vậy, mỗi hàng ở một nhiệt độ khác, bạn sẽ có một tấm bản đồ khá lạ. Đi từ ô này qua ô khác, ta có thể vượt qua ranh giới giữa sốt mịn và sốt vón. Để biết chính xác mình đứng ở đâu, nhóm nghiên cứu còn dùng lượng tinh bột cân riêng. Hai cốc nước luộc trông giống nhau chưa chắc đã chứa cùng lượng ấy.', 0.0, 20.9)], 8: [('Quay lại chảo mì, mình hiểu vì sao có hôm đã giữ đúng một cốc nước luộc mà vẫn thất bại. Cốc nước mang theo một nguyên liệu mình chưa hề cân. Và lúc cho phô mai vào, chảo có thể còn quá nóng. Lần này mình để nước dịu bớt rồi mới trộn, sau đó làm ấm từ từ. Nhìn xem, kéo đũa lên, sốt đã đi theo từng sợi.', 0.0, 19.383333333333333)]}
DAN_CHU = {1: [['tc', 'word', 'FFDC85', 'Bạn vừa trút mì ra rổ.'], ['tc', 'word', 'FFDC85', 'Có một cốc nước|đục bên cạnh, người nấu'], ['tc', 'word', 'FFDC85', 'đã dặn đi dặn lại là|*để dành'], ['tc', 'word', 'FFDC85', 'cốc ấy cho mình.'], ['tc', 'word', 'FFDC85', 'Bây giờ bạn bào|phô mai thật mịn,'], ['tc', 'word', 'FFDC85', 'cho vào chảo mì nóng và đảo.']], 2: [['bc', 'word', 'FFCF79', 'Đúng lúc đáng lẽ phải|có một lớp sốt óng'], ['bc', 'word', 'FFCF79', 'bám quanh từng sợi, cả|đám phô mai kéo nhau thành'], ['bc', 'word', 'FFCF79', '*một cục|dính trên đũa.']], 3: [['tc', 'word', 'FDE093', 'Món mì này của Ý|nhìn qua dễ đến mức'], ['tc', 'word', 'FDE093', 'mình có thể kể hết|nguyên liệu trong một hơi.'], ['tc', 'word', 'FDE093', 'Mì, phô mai cứng và tiêu đen.'], ['tc', 'word', 'FDE093', 'Vậy thứ gì làm|nó lúc thành sốt, lúc'], ['bc', 'word', 'FDE093', 'lại thành những sợi dai nhằng?'], ['bc', 'word', 'FDE093', 'Một nhóm các nhà|vật lý đã quyết định'], ['bc', 'word', 'FDE093', 'bắt đầu lại từ đầu.'], ['bc', 'word', 'FDE093', 'Họ tạm gác cả mì|lẫn hạt tiêu sang một bên.']], 4: [['tc', 'word', '8BE5EA', 'Đầu tiên hãy theo một mẩu|phô mai bé xíu vào nước.'], ['tc', 'word', '8BE5EA', 'Trong mẩu ấy có chất béo|và có cả những phân tử đạm.'], ['tc', 'word', '8BE5EA', 'Muốn múc thìa|sốt lên thấy mượt,'], ['tc', 'word', '8BE5EA', 'mình cần các thành phần ấy|*phân tán'], ['tc', 'word', '8BE5EA', 'thật đều.'], ['tc', 'word', '8BE5EA', 'Nếu từng đám đạm tìm|đến nhau, dính lại rồi'], ['tc', 'word', '8BE5EA', 'kéo thêm những đám khác vào,|bạn sẽ thấy lợn'], ['tc', 'word', '8BE5EA', 'cợn ngay trên mặt thìa.']], 5: [['bc', 'word', 'FFCC82', 'Lúc này bật bếp to có|vẻ là cách rất hợp lý.'], ['bc', 'word', 'FFCC82', 'Bơ gặp nóng thì chảy ra,|chắc cục phô mai cũng thế.'], ['bc', 'word', 'FFCC82', 'Rắc rối là nhiệt|còn làm thay đổi'], ['bc', 'word', 'FFCC82', 'các phân tử đạm bên trong.'], ['bc', 'word', 'FFCC82', 'Khi nhiệt độ lên|*quá cao,'], ['bc', 'word', 'FFCC82', 'chúng càng dễ bám vào nhau.'], ['bc', 'word', 'FFCC82', 'Tay bạn đang cố|đánh cho tơi ra,'], ['bc', 'word', 'FFCC82', 'còn chiếc chảo bên dưới|lại giúp chúng kết thành cục.']], 6: [['tc', 'word', '8AEAEF', 'Giờ đến lượt cốc nước đục.'], ['tc', 'word', '8AEAEF', 'Trong lúc luộc,|một phần tinh bột'], ['tc', 'word', '8AEAEF', 'từ mì đã đi vào nước.'], ['tc', 'word', '8AEAEF', 'Khi có đủ tinh bột|trong hỗn hợp, các đám đạm'], ['tc', 'word', '8AEAEF', '*khó tụ|thành những cục lớn hơn.'], ['tc', 'word', '8AEAEF', 'Cứ thử hình dung mình|chụp lại mặt sốt sau'], ['tc', 'word', '8AEAEF', 'mỗi lần thay lượng tinh bột,|rồi xếp các bức ảnh'], ['tc', 'word', '8AEAEF', 'thành hàng, từ ít đến nhiều.']], 7: [['bc', 'word', 'FFDC88', 'Làm thêm nhiều hàng như vậy,|mỗi hàng ở một nhiệt độ khác,'], ['bc', 'word', 'FFDC88', 'bạn sẽ có một tấm|bản đồ khá lạ.'], ['bc', 'word', 'FFDC88', 'Đi từ ô này qua ô khác,|ta có thể vượt qua'], ['bc', 'word', 'FFDC88', 'ranh giới giữa sốt mịn và|*sốt vón.'], ['bc', 'word', 'FFDC88', 'Để biết chính xác|mình đứng ở đâu,'], ['bc', 'word', 'FFDC88', 'nhóm nghiên cứu còn dùng|lượng tinh bột cân riêng.'], ['bc', 'word', 'FFDC88', 'Hai cốc nước luộc|trông giống nhau chưa chắc'], ['bc', 'word', 'FFDC88', 'đã chứa cùng lượng ấy.']], 8: [['tc', 'word', 'FFDB75', 'Quay lại chảo mì,|mình hiểu vì sao có'], ['tc', 'word', 'FFDB75', 'hôm đã giữ đúng một cốc|nước luộc mà vẫn thất bại.'], ['tc', 'word', 'FFDB75', 'Cốc nước mang|theo một nguyên liệu'], ['tc', 'word', 'FFDB75', 'mình chưa hề cân.'], ['tc', 'word', 'FFDB75', 'Và lúc cho phô mai vào,|chảo có thể còn quá nóng.'], ['bc', 'word', 'FFDB75', 'Lần này mình để nước|dịu bớt rồi mới trộn,'], ['bc', 'word', 'FFDB75', 'sau đó làm ấm từ từ.'], ['bc', 'word', 'FFDB75', 'Nhìn xem, kéo đũa lên,|sốt đã đi theo'], ['bc', 'word', 'FFDB75', '*từng sợi.']]}
GIU_CUM = {1: ['phô mai', 'cốc nước'], 2: ['phô mai'], 3: ['phô mai', 'tiêu đen', 'vật lý', 'có thể'], 4: ['chất béo', 'phân tử đạm'], 5: ['phân tử đạm', 'nhiệt độ'], 6: ['tinh bột', 'nước đục'], 7: ['tinh bột', 'nhiệt độ', 'có thể'], 8: ['phô mai', 'từng sợi', 'có thể']}
CANH = [
    (1, 'Rổ mì và cốc nước', khung1, 11.016666666666667, False, False),
    (2, 'Cặp đũa và khối phô mai', khung2, 7.566666666666666, 0.18, False),
    (3, 'Đĩa cacio e pepe', khung3, 18.133333333333333, 0.18, False),
    (4, 'Thìa sốt và các phần tử', khung4, 19.15, 0.18, False),
    (5, 'Chảo nóng và cụm đạm', khung5, 19.15, 0.18, False),
    (6, 'Cốc có vạch xanh', khung6, 17.666666666666668, 0.18, False),
    (7, 'Lưới đĩa mẫu', khung7, 20.9, 0.18, False),
    (8, 'Cặp đũa và cốc ban đầu', khung8, 19.383333333333333, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'nhe_nhang', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 1.21, 'am': 'swish', 'muc': -35, 'ly_do': 'Đổ mì'}, {'khung': 1, 't_hh': 7.68, 'am': 'scribble', 'muc': -35, 'ly_do': 'Bào phô mai'}, {'khung': 2, 't_hh': 4.33, 'am': 'pop', 'muc': -35, 'ly_do': 'Cục phô mai trồi lên'}, {'khung': 3, 't_hh': 14.76, 'am': 'swish', 'muc': -35, 'ly_do': 'Gạt mì và tiêu sang bên'}, {'khung': 4, 't_hh': 2.4, 'am': 'bubble', 'muc': -35, 'ly_do': 'Mẩu phô mai vào nước'}, {'khung': 4, 't_hh': 13.95, 'am': 'pop', 'muc': -35, 'ly_do': 'Đám đạm nhập lại'}, {'khung': 5, 't_hh': 1.82, 'am': 'whoosh', 'muc': -35, 'ly_do': 'Lửa mạnh'}, {'khung': 6, 't_hh': 3.8, 'am': 'bubble', 'muc': -35, 'ly_do': 'Cận vào cốc'}, {'khung': 6, 't_hh': 14.08, 'am': 'glass_ping', 'muc': -35, 'ly_do': 'Mẫu cuối vào hàng'}, {'khung': 7, 't_hh': 9.84, 'am': 'scribble', 'muc': -35, 'ly_do': 'Kẻ đường ranh giới'}, {'khung': 8, 't_hh': 13.04, 'am': 'swish', 'muc': -35, 'ly_do': 'Trộn chậm'}, {'khung': 8, 't_hh': 17.94, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Phản sáng trên sợi mì'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
