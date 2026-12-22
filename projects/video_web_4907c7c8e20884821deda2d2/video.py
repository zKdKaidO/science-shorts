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
TEN = 'Bạn có thể làm mất một chấm đen mà vẫn thấy nét bút đi qua nó?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Trong đoạn phim này mình sẽ làm biến mất một chấm đen. Bạn có thể nghi mình dùng phần mềm xóa nó. Cho nên mình muốn bạn tự cầm bút, tự vẽ chấm ấy lên giấy của bạn. Đến phần hay nhất, mình còn muốn bạn kẻ một nét xuyên qua nó. Chấm sẽ biến mất, nhưng đường kẻ thì có thể vẫn nguyên.', 0.0, 18.466666666666665)], 2: [('Lấy một tờ giấy sáng màu. Ở bên trái, chấm một chấm đen tròn cỡ hạt đậu nhỏ. Sang bên phải khoảng nửa gang tay, vẽ một dấu cộng. Hai dấu nằm ngang nhau nhé. Giờ cầm tờ giấy ngang tầm mắt, đưa ra xa chừng một cánh tay. Nếu cần vẽ cho xong, bạn cứ dừng hình ở đây.', 0.0, 18.066666666666666)], 3: [('Nhắm mắt phải lại. Mắt trái nhìn đúng vào giữa dấu cộng bên phải. Bạn vẫn biết bên trái có một chấm đen chứ? Giờ đưa tờ giấy từ từ lại gần mặt. Mắt cứ nhìn dấu cộng. Đừng đuổi theo chấm đen. Chậm thôi. Tới một chỗ, nó sẽ biến mất. Lại gần thêm một chút, nó trở về.', 0.0, 18.516666666666666)], 4: [('Nếu lỡ đi qua, thử lùi tờ giấy ra một chút rồi tiến lại. Khi tìm được chỗ mất chấm, giữ tay thật yên và mở mắt phải. Chấm đen lại ở đấy. Nhắm mắt phải, nó biến mất. Điều kỳ quặc là lúc nó biến mất, bạn thấy gì ở chỗ nó vừa đứng? Một khoảng giấy trắng, phải không?', 0.0, 17.666666666666668)], 5: [('Đằng sau mắt có một lớp mô tiếp nhận ánh sáng gọi là võng mạc. Trên đó có một chỗ rất đặc biệt. Các sợi thần kinh từ nhiều nơi gom lại, cùng đi ra khỏi mắt để mang tín hiệu về não. Ngay tại lối ra này lại chẳng có tế bào nào để thu ánh sáng. Ta gọi đó là điểm mù.', 0.0, 16.75)], 6: [('Khi mắt nhìn cố định vào dấu cộng, ảnh của dấu cộng ở yên. Bạn đưa giấy lại gần, góc nhìn giữa hai dấu mở rộng ra. Ảnh chấm đen đi ngang qua đúng cái lối ra kia. Ở đó mắt không báo về một chấm đen. Nhưng nó cũng đâu báo về một mẩu giấy trắng.', 0.0, 16.15)], 7: [('Bây giờ làm lượt cuối. Kẻ một đường ngang mảnh đi qua tâm chấm đen và dấu cộng, kéo dài ra hai bên. Nhắm mắt phải, nhìn dấu cộng như cũ. Đưa giấy về khoảng cách ban nãy. Nếu cả chấm đen rơi gọn vào điểm mù, bạn có thể thấy một đường thẳng liền mạch chạy qua đúng chỗ chấm vừa mất.', 0.0, 19.8)], 8: [('Cùng một khoảng thiếu tín hiệu, ban đầu bạn thấy giấy trắng. Thêm hai đầu nét bút ở hai bên, bạn lại thấy đường thẳng. Não đã dùng cảnh vật xung quanh để điền vào chỗ trống. Nãy giờ, người cầm bút là bạn. Còn đoạn nét bút thú vị nhất lại nằm ở chỗ mắt chẳng nhìn thấy gì.', 0.0, 17.65)]}
DAN_CHU = {1: [['tc', 'word', 'B8F4DF', 'Trong đoạn phim này mình|sẽ làm biến mất một'], ['tc', 'word', 'B8F4DF', '*chấm đen.'], ['tc', 'word', 'B8F4DF', 'Bạn có thể nghi mình|dùng phần mềm xóa nó.'], ['tc', 'word', 'B8F4DF', 'Cho nên mình muốn bạn|tự cầm bút, tự vẽ'], ['bc', 'word', 'B8F4DF', 'chấm ấy lên giấy của bạn.'], ['bc', 'word', 'B8F4DF', 'Đến phần hay nhất,|mình còn muốn bạn kẻ'], ['bc', 'word', 'B8F4DF', 'một nét xuyên qua nó.'], ['bc', 'word', 'B8F4DF', 'Chấm sẽ biến mất,|nhưng đường kẻ'], ['bc', 'word', 'B8F4DF', 'thì có thể vẫn nguyên.']], 2: [['tc', 'word', 'B8F4DF', 'Lấy một tờ giấy sáng màu.'], ['tc', 'word', 'B8F4DF', 'Ở bên trái, chấm một chấm|đen tròn cỡ hạt đậu nhỏ.'], ['tc', 'word', 'B8F4DF', 'Sang bên phải khoảng|*nửa gang tay,'], ['tc', 'word', 'B8F4DF', 'vẽ một dấu cộng.'], ['bc', 'word', 'B8F4DF', 'Hai dấu nằm ngang nhau nhé.'], ['bc', 'word', 'B8F4DF', 'Giờ cầm tờ giấy|ngang tầm mắt, đưa ra'], ['bc', 'word', 'B8F4DF', 'xa chừng một cánh tay.'], ['bc', 'word', 'B8F4DF', 'Nếu cần vẽ cho xong,|bạn cứ dừng hình ở đây.']], 3: [['tc', 'word', 'B8F4DF', 'Nhắm mắt phải lại.'], ['tc', 'word', 'B8F4DF', '*Mắt trái|nhìn đúng vào giữa'], ['tc', 'word', 'B8F4DF', 'dấu cộng bên phải.'], ['tc', 'word', 'B8F4DF', 'Bạn vẫn biết bên trái|có một chấm đen chứ?'], ['tc', 'word', 'B8F4DF', 'Giờ đưa tờ giấy|từ từ lại gần mặt.'], ['bc', 'word', 'B8F4DF', 'Mắt cứ nhìn dấu cộng.'], ['bc', 'word', 'B8F4DF', 'Đừng đuổi theo chấm đen.'], ['bc', 'word', 'B8F4DF', 'Chậm thôi.'], ['bc', 'word', 'B8F4DF', 'Tới một chỗ,|nó sẽ biến mất.'], ['bc', 'word', 'B8F4DF', 'Lại gần thêm một chút,|nó trở về.']], 4: [['tc', 'word', 'B8F4DF', 'Nếu lỡ đi qua,|thử lùi tờ giấy ra'], ['tc', 'word', 'B8F4DF', 'một chút rồi tiến lại.'], ['tc', 'word', 'B8F4DF', 'Khi tìm được chỗ mất chấm,|giữ tay thật yên'], ['tc', 'word', 'B8F4DF', 'và mở mắt phải.'], ['tc', 'word', 'B8F4DF', 'Chấm đen lại ở đấy.'], ['bc', 'word', 'B8F4DF', 'Nhắm mắt phải, nó biến mất.'], ['bc', 'word', 'B8F4DF', 'Điều kỳ quặc là lúc|nó biến mất, bạn thấy'], ['bc', 'word', 'B8F4DF', 'gì ở chỗ nó vừa đứng?'], ['bc', 'word', 'B8F4DF', 'Một khoảng|*giấy trắng,'], ['bc', 'word', 'B8F4DF', 'phải không?']], 5: [['tc', 'word', 'B8F4DF', 'Đằng sau mắt có|một lớp mô tiếp nhận'], ['tc', 'word', 'B8F4DF', 'ánh sáng gọi là võng mạc.'], ['tc', 'word', 'B8F4DF', 'Trên đó có|một chỗ rất đặc biệt.'], ['tc', 'word', 'B8F4DF', 'Các sợi thần kinh|từ nhiều nơi gom lại,'], ['bc', 'word', 'B8F4DF', 'cùng đi ra khỏi mắt|để mang tín hiệu về não.'], ['bc', 'word', 'B8F4DF', 'Ngay tại lối ra này|lại chẳng có tế bào nào'], ['bc', 'word', 'B8F4DF', 'để thu ánh sáng.'], ['bc', 'word', 'B8F4DF', 'Ta gọi đó là|*điểm mù.']], 6: [['tc', 'word', 'B8F4DF', 'Khi mắt nhìn cố|định vào dấu cộng,'], ['tc', 'word', 'B8F4DF', 'ảnh của dấu cộng ở yên.'], ['tc', 'word', 'B8F4DF', 'Bạn đưa giấy lại gần,|*góc nhìn'], ['tc', 'word', 'B8F4DF', 'giữa hai dấu mở rộng ra.'], ['bc', 'word', 'B8F4DF', 'Ảnh chấm đen đi ngang|qua đúng cái lối ra kia.'], ['bc', 'word', 'B8F4DF', 'Ở đó mắt không báo|về một chấm đen.'], ['bc', 'word', 'B8F4DF', 'Nhưng nó cũng đâu báo|về một mẩu giấy trắng.']], 7: [['tc', 'word', 'B8F4DF', 'Bây giờ làm lượt cuối.'], ['tc', 'word', 'B8F4DF', 'Kẻ một đường ngang|mảnh đi qua tâm'], ['tc', 'word', 'B8F4DF', 'chấm đen và dấu cộng,|kéo dài ra hai bên.'], ['tc', 'word', 'B8F4DF', 'Nhắm mắt phải,|nhìn dấu cộng như cũ.'], ['tc', 'word', 'B8F4DF', 'Đưa giấy về|khoảng cách ban nãy.'], ['bc', 'word', 'B8F4DF', 'Nếu cả chấm đen rơi|gọn vào điểm mù, bạn'], ['bc', 'word', 'B8F4DF', 'có thể thấy một đường thẳng|*liền mạch'], ['bc', 'word', 'B8F4DF', 'chạy qua đúng|chỗ chấm vừa mất.']], 8: [['tc', 'word', 'B8F4DF', 'Cùng một khoảng|thiếu tín hiệu,'], ['tc', 'word', 'B8F4DF', 'ban đầu bạn thấy giấy trắng.'], ['tc', 'word', 'B8F4DF', 'Thêm hai đầu nét|bút ở hai bên,'], ['tc', 'word', 'B8F4DF', 'bạn lại thấy đường thẳng.'], ['bc', 'word', 'B8F4DF', 'Não đã dùng cảnh vật xung|quanh để điền vào chỗ trống.'], ['bc', 'word', 'B8F4DF', 'Nãy giờ, người cầm bút là bạn.'], ['bc', 'word', 'B8F4DF', 'Còn đoạn nét bút thú|vị nhất lại nằm ở chỗ'], ['bc', 'word', 'B8F4DF', 'mắt chẳng nhìn thấy gì.']]}
GIU_CUM = {1: ['có thể'], 2: [], 3: [], 4: [], 5: ['tín hiệu', 'tế bào', 'điểm mù', 'võng mạc', 'ánh sáng'], 6: [], 7: ['khoảng cách', 'điểm mù', 'có thể'], 8: ['tín hiệu']}
CANH = [
    (1, 'Tờ giấy với hai dấu cố định', khung1, 18.466666666666665, False, False),
    (2, 'Giấy sáng với chấm mực bên trái', khung2, 18.066666666666666, 0.18, False),
    (3, 'Thẻ và hai mắt với bên phải nhắm', khung3, 18.516666666666666, 0.18, False),
    (4, 'Thẻ và mí mắt phải khép', khung4, 17.666666666666668, 0.18, False),
    (5, 'Mặt cắt nhãn cầu với dải võng mạc', khung5, 16.75, 0.18, False),
    (6, 'Hai tia từ hai điểm qua mắt', khung6, 16.15, 0.18, False),
    (7, 'Giấy thật với chấm và dấu cộng', khung7, 19.8, 0.18, False),
    (8, 'Tờ giấy gốc trên hình cảm nhận', khung8, 17.65, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'bi_an', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 12.3, 'am': 'scribble', 'muc': -35, 'ly_do': 'Bút kẻ trên giấy'}, {'khung': 2, 't_hh': 8, 'am': 'pop', 'muc': -35, 'ly_do': 'Chấm bút'}, {'khung': 3, 't_hh': 7.62, 'am': 'swish', 'muc': -35, 'ly_do': 'Lướt khi đưa giấy'}, {'khung': 4, 't_hh': 6.26, 'am': 'pop', 'muc': -35, 'ly_do': 'Tiếng chạm nhẹ'}, {'khung': 6, 't_hh': 4.52, 'am': 'swish', 'muc': -35, 'ly_do': 'Quét dọc tia'}, {'khung': 7, 't_hh': 2.4, 'am': 'scribble', 'muc': -35, 'ly_do': 'Tiếng bút chì'}, {'khung': 8, 't_hh': 3.62, 'am': 'reveal', 'muc': -35, 'ly_do': 'Tiếng bút khép lại'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 1.0166666666666666
KHUNG[1][2].hold_after = 1.5166666666666666
KHUNG[2][2].hold_after = 1.85
KHUNG[3][2].hold_after = 1.1666666666666667
KHUNG[4][2].hold_after = 0.6333333333333333
KHUNG[5][2].hold_after = 0.85
KHUNG[6][2].hold_after = 2.0
KHUNG[7][2].hold_after = 1.0
