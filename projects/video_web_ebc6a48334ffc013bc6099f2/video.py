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
TEN = 'Chỉ bấm một lần, ai gõ tiếng chuông thứ hai?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Đến giờ ra chơi rồi. Hôm nay bạn được bấm chuông. Ấn nút đỏ đi. Giữ nguyên nhé. Ơ, hết rồi à? Mấy bạn ngồi bàn cuối còn tưởng ai đánh rơi cái thìa. Mình cần cả một hồi chuông cơ. Trên bàn lại chỉ còn thừa mỗi con vít này. Bạn đoán nó lắp vào đâu?', 0.0, 15.866666666666667)], 2: [('Tua lại từ đầu nhé. Nhìn chiếc chuông thật này. Bạn thấy đầu tròn bé xíu ngay sát vành chuông không? Đấy là đầu búa. Mình gắn một đầu búa như thế vào lá thép mỏng. Kéo lá thép sang phải, búa gõ vào chuông. Buông tay ra, lá thép tự bật về chỗ cũ như một chiếc lò xo.', 0.0, 17.116666666666667)], 3: [('Giờ làm sao để bạn đứng tận ngoài hành lang mà vẫn kéo được lá thép này? Mình quấn dây đồng có bọc cách điện quanh một lõi sắt, đặt sát bên phải lá thép. Mình nối cuộn dây với pin qua cái nút đỏ. Bạn ấn thử xem. Dòng điện chạy qua cuộn dây, biến lõi sắt thành nam châm. Lá thép bị hút sang phải.', 0.0, 19.183333333333334)], 4: [('Vẫn chỉ một tiếng. Bạn thử ấn mạnh hơn xem. Búa vẫn đứng im. Tay bạn còn giữ nút thì nam châm còn hút. Lá thép muốn bật về cũng chịu. Nhả tay thử xem. Búa về rồi. Ấn lần nữa. Thêm một tiếng. Nhanh lên chút nữa nào. Đấy, nghe ra hồi chuông rồi. Mỏi tay chưa?', 0.0, 16.616666666666667)], 5: [('Cho hai bên chạy chậm lại nhé. Bên trái là ngón tay bạn. Bên phải là cái búa. Ngón tay tiến, búa tiến. Ngón tay lùi, búa lùi. Khoan đã. Hóa ra mình có sẵn một ngón tay thứ hai ở ngay trong chuông. Thử biến chính lá thép gắn búa thành một cái công tắc xem sao.', 0.0, 16.933333333333334)], 6: [('Mình tách đoạn dây về pin làm hai. Một đầu nối với lá thép. Đầu kia nối vào con vít lúc nãy. Vặn vít vào cho vừa chạm lưng lá thép. Giờ đường về pin đi qua đúng chỗ hai miếng kim loại chạm nhau. Bạn ấn nút đỏ nhé. Nam châm hút lá thép. Lá thép rời đầu vít, mạch điện bị ngắt. Khoan, dừng hình!', 0.0, 19.133333333333333)], 7: [('Nhìn kỹ này. Giữa búa và vành chuông vẫn còn một khe nhỏ. Đã ngắt điện rồi thì ai đẩy búa đi nốt đoạn ấy? Bạn thử đẩy một viên bi rồi nhấc ngón tay lên. Viên bi vẫn lăn, đúng không? Đầu búa cũng vậy. Nó đã có đà để đi nốt đoạn cuối. Mình cho chạy tiếp nhé. Nghe thấy chưa?', 0.0, 17.533333333333335)], 8: [('Lực hút yếu đi, lá thép bật về. Và nó chạm đúng vào đâu? Đầu vít. Mạch lại kín, nam châm lại hút. Đây rồi, tiếng thứ hai. Cứ thế, lá thép tự ngắt rồi lại nối mạch. Bên phải, cái búa gõ liên hồi. Còn bên trái, ngón tay bạn mới bấm đúng một lần. Này, cả lớp ra sân hết rồi. Bạn nhả tay được rồi đấy!', 0.0, 18.666666666666668)]}
DAN_CHU = {1: [['bc', 'word', 'FFDA72', 'Đến giờ ra chơi rồi.'], ['bc', 'word', 'FFDA72', 'Hôm nay bạn|được bấm chuông.'], ['bc', 'word', 'FFDA72', 'Ấn nút đỏ đi.'], ['bc', 'word', 'FFDA72', 'Giữ nguyên nhé.'], ['bc', 'word', 'FFDA72', 'Ơ, hết rồi à?'], ['bc', 'word', 'FFDA72', 'Mấy bạn ngồi bàn cuối còn|tưởng ai đánh rơi cái thìa.'], ['tc', 'word', 'FFDA72', 'Mình cần cả|một hồi chuông cơ.'], ['tc', 'word', 'FFDA72', 'Trên bàn lại chỉ còn|thừa mỗi con vít này.'], ['tc', 'word', 'FFDA72', 'Bạn đoán nó lắp vào đâu?']], 2: [['tc', 'word', 'FFDA72', 'Tua lại từ đầu nhé.'], ['tc', 'word', 'FFDA72', 'Nhìn chiếc chuông thật này.'], ['tc', 'word', 'FFDA72', 'Bạn thấy đầu tròn bé xíu|ngay sát vành chuông không?'], ['tc', 'word', 'FFDA72', 'Đấy là|*đầu búa.'], ['tc', 'word', 'FFDA72', 'Mình gắn một|*đầu búa'], ['bc', 'word', 'FFDA72', 'như thế vào lá thép mỏng.'], ['bc', 'word', 'FFDA72', 'Kéo lá thép sang phải,|búa gõ vào chuông.'], ['bc', 'word', 'FFDA72', 'Buông tay ra,|lá thép tự bật về chỗ'], ['bc', 'word', 'FFDA72', 'cũ như một chiếc lò xo.']], 3: [['tl', 'word', 'FFDA72', 'Giờ làm sao để bạn|đứng tận ngoài hành lang'], ['tl', 'word', 'FFDA72', 'mà vẫn kéo được lá thép này?'], ['tl', 'word', 'FFDA72', 'Mình quấn dây đồng có|bọc cách điện quanh một'], ['tl', 'word', 'FFDA72', '*lõi sắt,|đặt sát bên phải lá thép.'], ['tl', 'word', 'FFDA72', 'Mình nối cuộn dây|với pin qua cái nút đỏ.'], ['bc', 'word', 'FFDA72', 'Bạn ấn thử xem.'], ['bc', 'word', 'FFDA72', 'Dòng điện chạy|qua cuộn dây, biến'], ['bc', 'word', 'FFDA72', '*lõi sắt|thành nam châm.'], ['bc', 'word', 'FFDA72', 'Lá thép bị hút sang phải.']], 4: [['bc', 'word', 'FFDA72', 'Vẫn chỉ một tiếng.'], ['bc', 'word', 'FFDA72', 'Bạn thử ấn mạnh hơn xem.'], ['bc', 'word', 'FFDA72', 'Búa vẫn|*đứng im.'], ['bc', 'word', 'FFDA72', 'Tay bạn còn giữ nút|thì nam châm còn hút.'], ['bc', 'word', 'FFDA72', 'Lá thép muốn bật về cũng chịu.'], ['tr', 'word', 'FFDA72', 'Nhả tay thử xem.'], ['tr', 'word', 'FFDA72', 'Búa về rồi.'], ['tr', 'word', 'FFDA72', 'Ấn lần nữa.'], ['tr', 'word', 'FFDA72', 'Thêm một tiếng.'], ['tr', 'word', 'FFDA72', 'Nhanh lên chút nữa nào.'], ['tr', 'word', 'FFDA72', 'Đấy, nghe ra hồi chuông rồi.'], ['tr', 'word', 'FFDA72', 'Mỏi tay chưa?']], 5: [['tc', 'word', '7CFAF1', 'Cho hai bên chạy chậm lại nhé.'], ['tc', 'word', '7CFAF1', 'Bên trái là ngón tay bạn.'], ['tc', 'word', '7CFAF1', 'Bên phải là cái búa.'], ['tc', 'word', '7CFAF1', 'Ngón tay tiến, búa tiến.'], ['tc', 'word', '7CFAF1', 'Ngón tay lùi, búa lùi.'], ['tc', 'word', '7CFAF1', 'Khoan đã.'], ['bl', 'word', '7CFAF1', 'Hóa ra mình có sẵn một|*ngón tay thứ hai'], ['bl', 'word', '7CFAF1', 'ở ngay trong chuông.'], ['bl', 'word', '7CFAF1', 'Thử biến chính lá thép|gắn búa thành một cái'], ['bl', 'word', '7CFAF1', 'công tắc xem sao.']], 6: [['bl', 'word', 'FFDA72', 'Mình tách đoạn dây|về pin làm hai.|Một đầu nối với lá thép.'], ['bl', 'word', 'FFDA72', 'Đầu kia nối vào|con vít lúc nãy.'], ['bl', 'word', 'FFDA72', 'Vặn vít vào cho|vừa chạm lưng lá thép.'], ['bl', 'word', 'FFDA72', 'Giờ đường về pin|đi qua đúng chỗ hai'], ['tc', 'word', 'FFDA72', 'miếng kim loại chạm nhau.'], ['tc', 'word', 'FFDA72', 'Bạn ấn nút đỏ nhé.'], ['tc', 'word', 'FFDA72', 'Nam châm hút lá thép.'], ['tc', 'word', 'FFDA72', 'Lá thép rời đầu vít, mạch điện|*bị ngắt.'], ['tc', 'word', 'FFDA72', 'Khoan, dừng hình!']], 7: [['tc', 'word', '7CFAF1', 'Nhìn kỹ này.'], ['tc', 'word', '7CFAF1', 'Giữa búa và vành chuông|vẫn còn một khe nhỏ.'], ['tc', 'word', '7CFAF1', 'Đã ngắt điện rồi thì ai|đẩy búa đi nốt đoạn ấy?'], ['tc', 'word', '7CFAF1', 'Bạn thử đẩy một viên bi|rồi nhấc ngón tay lên.'], ['bc', 'word', '7CFAF1', 'Viên bi vẫn lăn, đúng không?'], ['bc', 'word', '7CFAF1', 'Đầu búa cũng vậy.'], ['bc', 'word', '7CFAF1', 'Nó đã|*có đà'], ['bc', 'word', '7CFAF1', 'để đi nốt đoạn cuối.'], ['bc', 'word', '7CFAF1', 'Mình cho chạy tiếp nhé.'], ['bc', 'word', '7CFAF1', 'Nghe thấy chưa?']], 8: [['bc', 'word', 'FFDA72', 'Lực hút yếu đi,|lá thép bật về.'], ['bc', 'word', 'FFDA72', 'Và nó chạm đúng vào đâu?'], ['bc', 'word', 'FFDA72', 'Đầu vít.'], ['bc', 'word', 'FFDA72', 'Mạch lại kín,|nam châm lại hút.'], ['bc', 'word', 'FFDA72', 'Đây rồi, tiếng|*thứ hai.'], ['tl', 'word', 'FFDA72', 'Cứ thế, lá thép tự ngắt|rồi lại nối mạch.'], ['tl', 'word', 'FFDA72', 'Bên phải, cái búa gõ liên hồi.'], ['tl', 'word', 'FFDA72', 'Còn bên trái,|ngón tay bạn mới bấm đúng'], ['tl', 'word', 'FFDA72', '*một lần.'], ['tl', 'word', 'FFDA72', 'Này, cả lớp ra sân hết rồi.'], ['tl', 'word', 'FFDA72', 'Bạn nhả tay được rồi đấy!']]}
GIU_CUM = {1: ['nút đỏ', 'con vít'], 2: ['đầu búa', 'lá thép'], 3: ['dây đồng', 'lõi sắt', 'nam châm'], 4: ['đứng im', 'Mỏi tay'], 5: ['ngón tay', 'lá thép', 'công tắc'], 6: ['lá thép', 'con vít', 'mạch điện', 'kim loại'], 7: ['viên bi', 'Đầu búa'], 8: ['Đầu vít', 'một lần']}
CANH = [
    (1, 'Một tiếng rồi im', khung1, 15.866666666666667, False, False),
    (2, 'Tìm chiếc búa', khung2, 17.116666666666667, 0.18, False),
    (3, 'Một bàn tay ở xa', khung3, 19.183333333333334, 0.18, False),
    (4, 'Bấm đến mỏi tay', khung4, 16.616666666666667, 0.18, False),
    (5, 'Ngón tay thứ hai', khung5, 16.933333333333334, 0.18, False),
    (6, 'Con vít còn thừa', khung6, 19.133333333333333, 0.18, False),
    (7, 'Điện ngắt trước tiếng chuông', khung7, 17.533333333333335, 0.18, False),
    (8, 'Ai bấm lần thứ hai?', khung8, 18.666666666666668, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'nhe_nhang', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 0.5833333333333334
KHUNG[2][2].hold_after = 0.43333333333333335
KHUNG[3][2].hold_after = 0.48333333333333334
KHUNG[4][2].hold_after = 0.48333333333333334
KHUNG[5][2].hold_after = 0.65
KHUNG[6][2].hold_after = 0.43333333333333335
KHUNG[7][2].hold_after = 0.7166666666666667
