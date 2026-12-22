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
TEN = 'Rùa con vẫn ở nguyên bể, sao lại mừng như vừa tới chỗ ăn?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Con rùa biển nhỏ này đang làm một động tác rất buồn cười. Nó ngóc phần trước lên, há miệng, khua hai chân chèo như đang nhảy múa.', 0.0, 9.183333333333334)], 2: [('Bạn nhìn quanh thành bể xem có ai vừa thả đồ ăn xuống không. Chẳng có gì cả. Thứ vừa thay đổi là một đặc điểm của vùng biển cách cái bể này rất xa, và rùa con có vẻ đã nhận ra.', 0.0, 12.016666666666667)], 3: [('Nếu ngày nào đi ngang một ngã tư bạn cũng ngửi thấy mùi bánh mì mới ra lò, sẽ có hôm vừa tới đầu đường bạn đã thấy đói. Muốn biết con rùa có nhận ra một nơi hay không, nhóm nghiên cứu ở Mỹ cũng mượn phản ứng mong chờ bữa ăn như vậy. Vấn đề là giữa đại dương, lấy đâu ra cái ngã tư cho rùa nhớ?', 0.0, 19.3)], 4: [('Trái Đất có một từ trường. Ở hai vùng biển xa nhau, độ mạnh của từ trường có thể khác, hướng nó chúi xuống so với mặt nước cũng có thể khác. Mình vẽ một mũi tên ở mỗi nơi, dùng chiều dài để biểu diễn độ mạnh. Giờ thử mang cả cặp thông tin về độ dài và độ nghiêng ở một nơi vào phòng thí nghiệm.', 0.0, 19.116666666666667)], 5: [('Quanh bể có hệ thống tạo từ trường cho phép nhóm tái hiện điều kiện ở vùng biển gần Haiti hoặc ở một nhóm đảo khác. Suốt hai tháng, với một nhóm rùa, cứ đến bữa ăn là có dấu hiệu từ của một vùng nhất định. Còn với nhóm kia, nơi báo hiệu sắp được ăn lại đổi ngược. Nhìn quanh bể, cảnh vật vẫn y như cũ.', 0.0, 19.966666666666665)], 6: [('Đến lúc kiểm tra, chưa có thức ăn, chỉ có từ trường quen thuộc. Những chú rùa thể hiện điệu múa chờ ăn nhiều hơn khi gặp đúng dấu hiệu từng đi cùng bữa ăn của mình. Hay ở chỗ rùa chẳng cần bơi về hướng bắc hay hướng nam để trả lời. Chỉ cần nhìn nó khua chân, người ta đã có cách hỏi nó có nhận ra nơi này không.', 0.0, 20.916666666666668)], 7: [('Nhóm còn so phản ứng sau một xung từ mạnh với lần làm các thao tác tương tự mà không phát xung. Sau xung thật, phản ứng nhận ra nơi ăn giảm đi. Kết quả phù hợp với khả năng những hạt vật chất có từ tính rất nhỏ góp phần giúp rùa nhận biết vị trí. Để chỉ chính xác chúng nằm ở đâu trong con rùa thì bằng chứng ấy vẫn chưa đủ.', 0.0, 21.85)], 8: [('Bạn đặt một chiếc la bàn lên tấm bản đồ thử nhé. Kim la bàn chỉ cho ta một hướng. Nhưng trước khi quyết định rẽ về hướng nào để đi ăn, ta còn phải tìm chấm mình đang đứng. Trong chiếc bể nhỏ kia, nhóm đã tìm được cách hỏi riêng câu thứ hai. Và rùa con trả lời bằng cả hai chiếc chân chèo, dù chẳng hề rời khỏi bể.', 0.0, 21.1)]}
DAN_CHU = {1: [['tc', 'word', 'FFDC81', 'Con rùa biển nhỏ này đang làm|một động tác rất buồn cười.'], ['tc', 'word', 'FFDC81', 'Nó ngóc phần trước lên,|há miệng, khua hai'], ['tc', 'word', 'FFDC81', 'chân chèo như đang|*nhảy múa.']], 2: [['bc', 'word', 'FFDC81', 'Bạn nhìn quanh thành bể|xem có ai vừa thả'], ['bc', 'word', 'FFDC81', 'đồ ăn xuống không.'], ['bc', 'word', 'FFDC81', 'Chẳng có gì cả.'], ['bc', 'word', 'FFDC81', 'Thứ vừa thay đổi là|một đặc điểm của vùng biển'], ['bc', 'word', 'FFDC81', 'cách cái bể này|*rất xa,'], ['bc', 'word', 'FFDC81', 'và rùa con có|vẻ đã nhận ra.']], 3: [['tc', 'word', 'FFDC81', 'Nếu ngày nào đi ngang|một ngã tư bạn cũng ngửi'], ['tc', 'word', 'FFDC81', 'thấy mùi bánh mì mới|ra lò, sẽ có hôm'], ['tc', 'word', 'FFDC81', 'vừa tới đầu đường bạn|*đã thấy đói.'], ['tc', 'word', 'FFDC81', 'Muốn biết con rùa có|nhận ra một nơi hay không,'], ['bc', 'word', 'FFDC81', 'nhóm nghiên cứu ở Mỹ|cũng mượn phản ứng mong'], ['bc', 'word', 'FFDC81', 'chờ bữa ăn như vậy.'], ['bc', 'word', 'FFDC81', 'Vấn đề là giữa đại dương,|lấy đâu ra cái'], ['bc', 'word', 'FFDC81', 'ngã tư cho rùa nhớ?']], 4: [['tc', 'word', 'FFDC81', 'Trái Đất có một từ trường.'], ['tc', 'word', 'FFDC81', 'Ở hai vùng biển xa nhau,|độ mạnh của từ trường'], ['tc', 'word', 'FFDC81', 'có thể khác, hướng nó|chúi xuống so với mặt'], ['tc', 'word', 'FFDC81', 'nước cũng có thể khác.'], ['tc', 'word', 'FFDC81', 'Mình vẽ một mũi tên|ở mỗi nơi, dùng chiều dài'], ['tc', 'word', 'FFDC81', 'để biểu diễn độ mạnh.'], ['tc', 'word', 'FFDC81', 'Giờ thử mang cả cặp|thông tin về độ dài và'], ['tc', 'word', 'FFDC81', '*độ nghiêng|ở một nơi'], ['tc', 'word', 'FFDC81', 'vào phòng thí nghiệm.']], 5: [['bc', 'word', 'FFDC81', 'Quanh bể có hệ thống|tạo từ trường cho phép'], ['bc', 'word', 'FFDC81', 'nhóm tái hiện điều kiện|ở vùng biển gần Haiti'], ['bc', 'word', 'FFDC81', 'hoặc ở một nhóm đảo khác.'], ['bc', 'word', 'FFDC81', 'Suốt hai tháng,|với một nhóm rùa,'], ['bc', 'word', 'FFDC81', 'cứ đến bữa ăn|là có dấu hiệu'], ['tc', 'word', 'FFDC81', 'từ của một vùng nhất định.'], ['tc', 'word', 'FFDC81', 'Còn với nhóm kia,|nơi báo hiệu sắp được ăn lại'], ['tc', 'word', 'FFDC81', '*đổi ngược.'], ['tc', 'word', 'FFDC81', 'Nhìn quanh bể,|cảnh vật vẫn y như cũ.']], 6: [['tc', 'word', 'FFDC81', 'Đến lúc kiểm tra,|chưa có thức ăn,'], ['tc', 'word', 'FFDC81', 'chỉ có từ trường quen thuộc.'], ['tc', 'word', 'FFDC81', 'Những chú rùa thể|hiện điệu múa chờ ăn'], ['tc', 'word', 'FFDC81', '*nhiều hơn|khi gặp đúng dấu hiệu từng'], ['bc', 'word', 'FFDC81', 'đi cùng bữa ăn của mình.'], ['bc', 'word', 'FFDC81', 'Hay ở chỗ rùa chẳng|cần bơi về hướng bắc'], ['bc', 'word', 'FFDC81', 'hay hướng nam để trả lời.'], ['bc', 'word', 'FFDC81', 'Chỉ cần nhìn nó khua chân,|người ta đã có cách hỏi'], ['bc', 'word', 'FFDC81', 'nó có nhận ra nơi này không.']], 7: [['bc', 'word', 'FFDC81', 'Nhóm còn so phản ứng sau|một xung từ mạnh với lần'], ['bc', 'word', 'FFDC81', 'làm các thao tác tương tự|mà không phát xung.'], ['bc', 'word', 'FFDC81', 'Sau xung thật, phản ứng|nhận ra nơi ăn giảm đi.'], ['bc', 'word', 'FFDC81', 'Kết quả phù hợp với khả|năng những hạt vật chất có'], ['tc', 'word', 'FFDC81', 'từ tính rất nhỏ góp phần|giúp rùa nhận biết vị trí.'], ['tc', 'word', 'FFDC81', 'Để chỉ chính xác chúng|nằm ở đâu trong con rùa'], ['tc', 'word', 'FFDC81', 'thì bằng chứng ấy vẫn|*chưa đủ.']], 8: [['tc', 'word', 'FFDC81', 'Bạn đặt một chiếc la bàn|lên tấm bản đồ thử nhé.'], ['tc', 'word', 'FFDC81', 'Kim la bàn chỉ|cho ta một hướng.'], ['tc', 'word', 'FFDC81', 'Nhưng trước khi quyết định rẽ|về hướng nào để đi ăn,'], ['tc', 'word', 'FFDC81', 'ta còn phải tìm chấm mình|*đang đứng.'], ['bc', 'word', 'FFDC81', 'Trong chiếc bể nhỏ kia,|nhóm đã tìm được cách'], ['bc', 'word', 'FFDC81', 'hỏi riêng câu thứ hai.'], ['bc', 'word', 'FFDC81', 'Và rùa con trả lời|bằng cả hai chiếc chân chèo,'], ['bc', 'word', 'FFDC81', 'dù chẳng hề rời khỏi bể.']]}
GIU_CUM = {1: ['rùa biển', 'chân chèo'], 2: ['thành bể', 'vùng biển'], 3: ['ngã tư', 'đại dương'], 4: ['từ trường', 'mũi tên', 'có thể'], 5: ['từ trường', 'hai tháng'], 6: ['từ trường', 'khua chân'], 7: ['xung từ', 'từ tính', 'chưa đủ'], 8: ['la bàn', 'bản đồ']}
CANH = [
    (1, 'Rùa nhỏ mai nâu, mỏ cong và vây dài.', khung1, 9.183333333333334, False, False),
    (2, 'Bể tròn, mặt nước và nền đáy.', khung2, 12.016666666666667, 0.18, False),
    (3, 'Góc phố có lò bánh, khay bánh và vệt hương.', khung3, 19.3, 0.18, False),
    (4, 'Mặt biển nhìn nghiêng và hai véc tơ.', khung4, 19.116666666666667, 0.18, False),
    (5, 'Hai bể và các vòng dây bao quanh.', khung5, 19.966666666666665, 0.18, False),
    (6, 'Hai lần thử ở một bể không có thức ăn.', khung6, 20.916666666666668, 0.18, False),
    (7, 'Một vòng dây, hai lượt đối chiếu và rùa ở góc nhìn từ trên.', khung7, 21.85, 0.18, False),
    (8, 'La bàn đồng trên giấy có bờ biển.', khung8, 21.1, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 3.59, 'am': 'bubble', 'muc': -35, 'ly_do': 'Vào bể sau khi thấy rùa trên tay'}, {'khung': 1, 't_hh': 6.23, 'am': 'swish', 'muc': -35, 'ly_do': 'Vây khua nước'}, {'khung': 2, 't_hh': 5.96, 'am': 'sonar', 'muc': -35, 'ly_do': 'Tín hiệu của một nơi'}, {'khung': 3, 't_hh': 2.6, 'am': 'swish', 'muc': -35, 'ly_do': 'Hơi bánh lan ra'}, {'khung': 3, 't_hh': 14.21, 'am': 'bubble', 'muc': -35, 'ly_do': 'Phố nhường chỗ cho biển'}, {'khung': 4, 't_hh': 3.2, 'am': 'swish', 'muc': -35, 'ly_do': 'Dãn dài vectơ'}, {'khung': 5, 't_hh': 7.12, 'am': 'card_flip', 'muc': -35, 'ly_do': 'Chia đôi hai nhóm'}, {'khung': 5, 't_hh': 9.82, 'am': 'bubble', 'muc': -35, 'ly_do': 'Thức ăn rơi xuống nước'}, {'khung': 5, 't_hh': 14.87, 'am': 'bubble', 'muc': -35, 'ly_do': 'Nhóm thứ hai được cho ăn'}, {'khung': 6, 't_hh': 4.24, 'am': 'swish', 'muc': -35, 'ly_do': 'Hai chân vẫy nhiều hơn'}, {'khung': 7, 't_hh': 6.54, 'am': 'zap', 'muc': -36, 'ly_do': 'Đánh dấu lúc phát xung'}, {'khung': 8, 't_hh': 1.71, 'am': 'paper', 'muc': -35, 'ly_do': 'Đặt la bàn lên bản đồ'}, {'khung': 8, 't_hh': 9.58, 'am': 'blip', 'muc': -35, 'ly_do': 'Đánh dấu vị trí'}, {'khung': 8, 't_hh': 16.96, 'am': 'bubble', 'muc': -35, 'ly_do': 'Rùa khua nước trong bể'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 0.8666666666666667
KHUNG[1][2].hold_after = 0.9833333333333333
KHUNG[2][2].hold_after = 1.1833333333333333
KHUNG[3][2].hold_after = 1.1833333333333333
KHUNG[4][2].hold_after = 1.1833333333333333
KHUNG[5][2].hold_after = 1.1833333333333333
KHUNG[6][2].hold_after = 1.1833333333333333
KHUNG[7][2].hold_after = 1.25
