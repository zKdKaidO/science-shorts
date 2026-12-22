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
TEN = 'Hòn đảo đứng yên, ai tết hai hàng xoáy trắng trên biển?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Nếu mình che đi góc này của bức ảnh vệ tinh và nhờ bạn tìm một hòn đảo, bạn sẽ bắt đầu ở đâu? Trước mặt bạn gần như chỉ có mây và biển.', 0.0, 9.05)], 2: [('Nhưng hãy nhìn mấy nét cong màu trắng. Một vòng bên này, một vòng bên kia, cứ thế xen kẽ nhau như có ai vừa đi qua và tết tóc cho cả tầng mây.', 0.0, 10.1)], 3: [('Mình lấy đầu bút đánh dấu tâm từng vòng, nối riêng những vòng bên trái rồi những vòng bên phải. Đi ngược theo hai hàng ấy về chỗ chúng bắt đầu, ta tới sát mảnh giấy đang che. Bên dưới là một ngọn núi lửa phủ băng nằm giữa biển, cách bờ phía tây Nam Cực khoảng bốn trăm cây số. Nó đứng yên ngay đầu của cả chuỗi xoáy.', 0.0, 20.866666666666667)], 4: [('Để xem một vật đứng yên có thể làm gì, mình đưa bạn xuống một con suối. Nhìn chỗ dòng nước gặp một hòn đá nhô khỏi mặt suối. Nước phía trước phải rẽ sang hai bên. Ở sau lưng hòn đá có một vùng nước chậm, còn sát bên cạnh, nước vừa lách qua vẫn đang chạy khá nhanh. Ranh giới ấy rất dễ cuộn lên.', 0.0, 19.583333333333332)], 5: [('Nếu hai bên giống nhau thì tại sao các vòng chẳng đứng thành từng cặp ngay ngắn? Giả sử một bên có xoáy lớn hơn chút xíu. Nó kéo dòng phía sau lệch về phía mình, rồi bị cuốn đi. Dòng đổi chỗ, bên kia lại có dịp cuộn mạnh lên. Trong những điều kiện phù hợp, hai phía cứ thay phiên nhau thả từng vòng xoáy xuống dòng.', 0.0, 21.45)], 6: [('Trở lên bầu trời, hòn đảo đóng vai hòn đá, còn thứ chảy qua là cả một lớp không khí. Bình thường bạn đứng trên đảo nhìn ra xa có khi chẳng thấy đường đi của gió. Nhưng hôm vệ tinh bay qua, có cả một lớp mây nằm đúng chỗ. Những giọt nước nhỏ trong mây đã giúp vẽ hộ những đường cong vô hình ấy.', 0.0, 19.4)], 7: [('Một hòn đảo như thế có vẽ được bức tranh này mỗi ngày không? Thử đẩy gió mạnh lên thật nhiều. Dòng phía sau có thể trở nên hỗn loạn đến mức các xoáy khó giữ hình. Cũng có hôm dòng khí vẫn cuộn rất đẹp mà trời lại quang, chẳng có tầng mây nào để ta lần theo từ trên cao. Máy ảnh khi ấy chỉ thấy biển.', 0.0, 19.866666666666667)], 8: [('Mình che hòn đảo lại lần cuối nhé. Bây giờ bạn đã có thể chỉ ngược về phía nơi gió đi tới, tìm ra chỗ từng làm nó rẽ đôi. Hôm chụp bức ảnh này, nếu vệ tinh chỉ kịp giữ lại phần trời phía sau hòn đảo, hóa ra chính phần trời ấy đã vẽ cho mình một tấm biển chỉ đường về nơi hòn đảo đang nằm.', 0.0, 19.566666666666666)]}
DAN_CHU = {1: [['tc', 'word', 'FFDD86', 'Nếu mình che đi góc này|của bức ảnh vệ tinh'], ['tc', 'word', 'FFDD86', 'và nhờ bạn tìm một|*hòn đảo,'], ['tc', 'word', 'FFDD86', 'bạn sẽ bắt đầu ở đâu?'], ['tc', 'word', 'FFDD86', 'Trước mặt bạn gần như|chỉ có mây và biển.']], 2: [['bc', 'word', 'FFDD86', 'Nhưng hãy nhìn mấy|nét cong màu trắng.'], ['bc', 'word', 'FFDD86', 'Một vòng bên này,|một vòng bên kia, cứ thế'], ['bc', 'word', 'FFDD86', '*xen kẽ|nhau như có ai'], ['bc', 'word', 'FFDD86', 'vừa đi qua và tết|tóc cho cả tầng mây.']], 3: [['tc', 'word', 'FFDD86', 'Mình lấy đầu bút|đánh dấu tâm từng vòng,'], ['tc', 'word', 'FFDD86', 'nối riêng những vòng bên trái|rồi những vòng bên phải.'], ['tc', 'word', 'FFDD86', 'Đi ngược theo hai hàng ấy|về chỗ chúng bắt đầu,'], ['tc', 'word', 'FFDD86', 'ta tới sát mảnh giấy đang che.'], ['bc', 'word', 'FFDD86', 'Bên dưới là một ngọn núi lửa|phủ băng nằm giữa biển,'], ['bc', 'word', 'FFDD86', 'cách bờ phía tây Nam Cực|khoảng bốn trăm cây số.'], ['bc', 'word', 'FFDD86', 'Nó|*đứng yên'], ['bc', 'word', 'FFDD86', 'ngay đầu của cả chuỗi xoáy.']], 4: [['bc', 'word', 'FFDD86', 'Để xem một vật đứng|yên có thể làm gì, mình'], ['bc', 'word', 'FFDD86', 'đưa bạn xuống một con suối.'], ['bc', 'word', 'FFDD86', 'Nhìn chỗ dòng nước gặp|một hòn đá nhô khỏi mặt suối.'], ['bc', 'word', 'FFDD86', 'Nước phía trước phải|rẽ sang hai bên.'], ['tc', 'word', 'FFDD86', 'Ở sau lưng|hòn đá có một vùng'], ['tc', 'word', 'FFDD86', '*nước chậm,|còn sát bên cạnh,'], ['tc', 'word', 'FFDD86', 'nước vừa lách qua|vẫn đang chạy khá nhanh.'], ['tc', 'word', 'FFDD86', 'Ranh giới ấy rất dễ cuộn lên.']], 5: [['tc', 'word', 'FFDD86', 'Nếu hai bên giống nhau thì|tại sao các vòng chẳng đứng'], ['tc', 'word', 'FFDD86', 'thành từng cặp ngay ngắn?'], ['tc', 'word', 'FFDD86', 'Giả sử một bên có|xoáy lớn hơn chút xíu.'], ['tc', 'word', 'FFDD86', 'Nó kéo dòng phía|sau lệch về phía mình,'], ['tc', 'word', 'FFDD86', 'rồi bị cuốn đi.'], ['tc', 'word', 'FFDD86', 'Dòng đổi chỗ, bên kia|lại có dịp cuộn mạnh lên.'], ['tc', 'word', 'FFDD86', 'Trong những điều kiện phù hợp,|hai phía cứ'], ['tc', 'word', 'FFDD86', '*thay phiên|nhau thả từng'], ['tc', 'word', 'FFDD86', 'vòng xoáy xuống dòng.']], 6: [['tc', 'word', 'FFDD86', 'Trở lên bầu trời,|hòn đảo đóng vai hòn đá,'], ['tc', 'word', 'FFDD86', 'còn thứ chảy qua là|cả một lớp không khí.'], ['tc', 'word', 'FFDD86', 'Bình thường bạn đứng trên đảo|nhìn ra xa có khi chẳng'], ['tc', 'word', 'FFDD86', 'thấy đường đi của gió.'], ['bc', 'word', 'FFDD86', 'Nhưng hôm vệ tinh bay qua,|có cả một lớp'], ['bc', 'word', 'FFDD86', 'mây nằm đúng chỗ.'], ['bc', 'word', 'FFDD86', 'Những giọt nước nhỏ trong|mây đã giúp vẽ hộ'], ['bc', 'word', 'FFDD86', 'những đường cong vô hình ấy.']], 7: [['bc', 'word', 'FFDD86', 'Một hòn đảo như|thế có vẽ được bức'], ['bc', 'word', 'FFDD86', 'tranh này mỗi ngày không?'], ['bc', 'word', 'FFDD86', 'Thử đẩy gió|mạnh lên thật nhiều.'], ['bc', 'word', 'FFDD86', 'Dòng phía sau có thể|trở nên hỗn loạn đến mức'], ['tc', 'word', 'FFDD86', 'các xoáy khó giữ hình.'], ['tc', 'word', 'FFDD86', 'Cũng có hôm dòng khí|vẫn cuộn rất đẹp mà'], ['tc', 'word', 'FFDD86', '*trời lại quang,|chẳng có tầng mây nào'], ['tc', 'word', 'FFDD86', 'để ta lần theo từ trên cao.'], ['tc', 'word', 'FFDD86', 'Máy ảnh khi ấy chỉ thấy biển.']], 8: [['tc', 'word', 'FFDD86', 'Mình che hòn đảo|lại lần cuối nhé.'], ['tc', 'word', 'FFDD86', 'Bây giờ bạn đã có thể|chỉ ngược về phía nơi'], ['tc', 'word', 'FFDD86', 'gió đi tới, tìm ra|chỗ từng làm nó rẽ đôi.'], ['tc', 'word', 'FFDD86', 'Hôm chụp bức ảnh này,|nếu vệ tinh chỉ kịp giữ'], ['tc', 'word', 'FFDD86', 'lại phần trời phía sau hòn đảo,|hóa ra chính phần trời ấy'], ['tc', 'word', 'FFDD86', 'đã vẽ cho mình một tấm|*biển chỉ đường'], ['tc', 'word', 'FFDD86', 'về nơi hòn đảo đang nằm.']]}
GIU_CUM = {1: ['ảnh vệ tinh', 'vệ tinh'], 2: ['màu trắng'], 3: ['Nam Cực', 'núi lửa'], 4: ['hòn đá', 'dòng nước', 'có thể'], 5: ['vòng xoáy'], 6: ['không khí', 'giọt nước', 'vệ tinh'], 7: ['hỗn loạn', 'tầng mây', 'có thể'], 8: ['hòn đảo', 'vệ tinh', 'có thể']}
CANH = [
    (1, 'Mây trên biển và góc ảnh bị che.', khung1, 9.05, False, False),
    (2, 'Các sợi mây cuộn thành hai dãy.', khung2, 10.1, 0.18, False),
    (3, 'Sáu vệt xoáy và đỉnh băng.', khung3, 20.866666666666667, 0.18, False),
    (4, 'Đá nổi trong suối và hạt nước sáng.', khung4, 19.583333333333332, 0.18, False),
    (5, 'Dòng lượn trái rồi phải ngay sau hòn đá.', khung5, 21.45, 0.18, False),
    (6, 'Đỉnh đảo nổi khỏi mặt biển.', khung6, 19.4, 0.18, False),
    (7, 'Ba trạng thái của dòng sau đảo.', khung7, 19.866666666666667, 0.18, False),
    (8, 'Tấm ảnh ban đầu và góc che.', khung8, 19.566666666666666, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'bi_an', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 0.62, 'am': 'paper', 'muc': -35, 'ly_do': 'Góc giấy che đảo'}, {'khung': 3, 't_hh': 2.54, 'am': 'swish', 'muc': -35, 'ly_do': 'Lần theo hai dãy'}, {'khung': 3, 't_hh': 10.72, 'am': 'paper', 'muc': -35, 'ly_do': 'Mở ảnh đảo'}, {'khung': 4, 't_hh': 3.02, 'am': 'swish', 'muc': -35, 'ly_do': 'Hạ góc nhìn xuống suối'}, {'khung': 4, 't_hh': 16.59, 'am': 'blip', 'muc': -35, 'ly_do': 'Vệt cuộn đầu tiên'}, {'khung': 5, 't_hh': 6.11, 'am': 'blip', 'muc': -35, 'ly_do': 'Xoáy một phía'}, {'khung': 6, 't_hh': 10.18, 'am': 'swish', 'muc': -35, 'ly_do': 'Lộ lớp mây bạc'}, {'khung': 7, 't_hh': 4.3, 'am': 'swish', 'muc': -35, 'ly_do': 'Gió tăng'}, {'khung': 7, 't_hh': 15.39, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Bầu trời lặng'}, {'khung': 8, 't_hh': 1.17, 'am': 'paper', 'muc': -35, 'ly_do': 'Mảnh giấy trở lại'}, {'khung': 8, 't_hh': 12.16, 'am': 'reveal', 'muc': -35, 'ly_do': 'Trả ảnh gốc'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 0.8666666666666667
KHUNG[1][2].hold_after = 1.1833333333333333
KHUNG[2][2].hold_after = 1.1833333333333333
KHUNG[3][2].hold_after = 1.1833333333333333
KHUNG[4][2].hold_after = 1.1833333333333333
KHUNG[5][2].hold_after = 1.1833333333333333
KHUNG[6][2].hold_after = 1.1833333333333333
KHUNG[7][2].hold_after = 1.3666666666666667
