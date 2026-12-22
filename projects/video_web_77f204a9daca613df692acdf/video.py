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
TEN = 'Mực khó rửa lại dễ tách khi tái chế giấy bằng bọt khí?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Trước mặt bạn là hai tờ giấy trắng vừa in xong cùng một dòng chữ đen. Một tờ in bằng máy laser, dùng nhiệt để gắn mực lên giấy. Tờ kia dùng một loại mực gốc nước dễ phân tán khi gặp nước. Giờ giao cho bạn một bể nước để thu lại giấy sạch. Bạn muốn nhận tờ nào?', 0.0, 17.65)], 2: [('Mình sẽ nhận tờ in laser. Nghe có vẻ mình chọn việc khó. Mực ấy bám chắc đến mức bạn có thể nhỏ nước lên chữ mà cả câu vẫn còn đọc được. Nhưng công việc hôm nay có hai phần. Làm cho mực rời khỏi tờ giấy là phần đầu. Phần sau mới quyết định ai thắng.', 0.0, 16.766666666666666)], 3: [('Phóng thật gần một nét chữ. Bên dưới, các sợi nhỏ nằm đan vào nhau như một tấm thảm. Trong máy đánh tơi, nước và chuyển động cơ học gỡ tấm thảm ấy ra. Nhiều mảnh mực cũng bong khỏi sợi. Đến đây bạn có thể tự tin bảo rằng chẳng còn một chữ nào trên giấy nữa. Đúng. Nhưng tất cả mực vẫn đang ở chung bể với giấy.', 0.0, 20.733333333333334)], 4: [('Ở một thiết bị thử nghiệm tại Đại học Western Michigan, hỗn hợp bột giấy vào công đoạn tiếp theo loãng đến mức, nếu lấy một trăm ký hỗn hợp, phần xơ khô chỉ cỡ một ký. Giữa ngần ấy nước, làm cách nào nhặt riêng những hạt đen bé xíu ra mà chừa lại những sợi giấy?', 0.0, 17.916666666666668)], 5: [('Họ bơm thêm không khí. Để ý một bóng khí đang đi lên. Với những điều kiện xử lý thích hợp, các hạt mực ít ưa nước có thể bám vào mặt bóng. Bây giờ chỉ cần ngồi đợi. Bóng tự nổi lên, chở theo mực. Rất nhiều sợi giấy thấm nước vẫn ở lại phía dưới. Cách tách này gọi là tuyển nổi.', 0.0, 18.666666666666668)], 6: [('Mỗi vòng quay, một chiếc gạt hớt lớp bọt bẩn sang máng bên cạnh. Đây mới là lúc dòng chữ thực sự rời khỏi bể. Theo mô tả của trường, thiết bị ấy làm việc rất tốt với các hạt mực nhỏ từ giấy văn phòng in laser. Bây giờ đến lượt tờ giấy thứ hai.', 0.0, 16.383333333333333)], 7: [('Một số loại mực gốc nước khi đánh tơi lại cho vô số hạt cực mịn, rất ưa nước. Chúng khó đi theo bọt khí. Có hạt còn bám trở lại lên sợi, chui cả vào khoảng rỗng bên trong. Tờ giấy có thể mất chữ rất nhanh, nhưng đến lúc muốn lấy xơ sạch ra, nhà máy lại phải giải một bài khó hơn.', 0.0, 18.5)], 8: [('Vậy nếu chỉ thi xem ai xóa chữ nhanh hơn, có khi bạn thắng. Nhưng nhà máy cần biết sau khi biến mất khỏi trang giấy, nét chữ đã đi đâu. Mình muốn nhìn thấy nó thêm một lần nữa, đen kịt trên lớp bọt đang bị gạt ra ngoài.', 0.0, 14.166666666666666)]}
DAN_CHU = {1: [['tc', 'word', '7EEFE9', 'Trước mặt bạn là hai|tờ giấy trắng vừa in'], ['tc', 'word', '7EEFE9', 'xong cùng một dòng chữ đen.'], ['tc', 'word', '7EEFE9', 'Một tờ in bằng|*máy laser,'], ['tc', 'word', '7EEFE9', 'dùng nhiệt để gắn|mực lên giấy.'], ['bc', 'word', '7EEFE9', 'Tờ kia dùng một loại|mực gốc nước dễ'], ['bc', 'word', '7EEFE9', 'phân tán khi gặp nước.'], ['bc', 'word', '7EEFE9', 'Giờ giao cho bạn một bể nước|để thu lại giấy sạch.'], ['bc', 'word', '7EEFE9', 'Bạn muốn nhận tờ nào?']], 2: [['tc', 'word', '7EEFE9', 'Mình sẽ nhận tờ in laser.|Nghe có vẻ|mình chọn việc khó.'], ['tc', 'word', '7EEFE9', 'Mực ấy|*bám chắc'], ['tc', 'word', '7EEFE9', 'đến mức bạn có thể|nhỏ nước lên chữ mà'], ['bc', 'word', '7EEFE9', 'cả câu vẫn còn đọc được.'], ['bc', 'word', '7EEFE9', 'Nhưng công việc hôm|nay có hai phần.'], ['bc', 'word', '7EEFE9', 'Làm cho mực rời khỏi|tờ giấy là phần đầu.'], ['bc', 'word', '7EEFE9', 'Phần sau mới|quyết định ai thắng.']], 3: [['tc', 'word', '7EEFE9', 'Phóng thật gần một nét chữ.'], ['tc', 'word', '7EEFE9', 'Bên dưới, các sợi nhỏ nằm đan|vào nhau như một tấm thảm.'], ['tc', 'word', '7EEFE9', 'Trong máy đánh tơi,|nước và chuyển động cơ'], ['tc', 'word', '7EEFE9', 'học gỡ tấm thảm ấy ra.'], ['tc', 'word', '7EEFE9', 'Nhiều|*mảnh mực'], ['bc', 'word', '7EEFE9', 'cũng bong khỏi sợi.'], ['bc', 'word', '7EEFE9', 'Đến đây bạn có thể|tự tin bảo rằng chẳng còn'], ['bc', 'word', '7EEFE9', 'một chữ nào trên giấy nữa.'], ['bc', 'word', '7EEFE9', 'Đúng.'], ['bc', 'word', '7EEFE9', 'Nhưng tất cả mực vẫn|đang ở chung bể với giấy.']], 4: [['tc', 'word', '7EEFE9', 'Ở một thiết bị thử nghiệm|tại Đại học Western Michigan,'], ['tc', 'word', '7EEFE9', 'hỗn hợp bột giấy vào công|đoạn tiếp theo loãng đến mức,'], ['tc', 'word', '7EEFE9', 'nếu lấy một trăm ký hỗn hợp,|phần xơ khô chỉ cỡ'], ['bc', 'word', '7EEFE9', '*một ký.'], ['bc', 'word', '7EEFE9', 'Giữa ngần ấy nước,|làm cách nào nhặt riêng'], ['bc', 'word', '7EEFE9', 'những hạt đen bé xíu ra|mà chừa lại những sợi giấy?']], 5: [['tc', 'word', '7EEFE9', 'Họ bơm thêm không khí.'], ['tc', 'word', '7EEFE9', 'Để ý một bóng|khí đang đi lên.'], ['tc', 'word', '7EEFE9', 'Với những điều kiện|xử lý thích hợp,'], ['tc', 'word', '7EEFE9', 'các hạt mực ít ưa nước|có thể bám vào mặt bóng.'], ['bc', 'word', '7EEFE9', 'Bây giờ chỉ cần ngồi đợi.'], ['bc', 'word', '7EEFE9', 'Bóng tự nổi lên,|chở theo mực.'], ['bc', 'word', '7EEFE9', 'Rất nhiều sợi giấy thấm|nước vẫn ở lại phía dưới.'], ['bc', 'word', '7EEFE9', 'Cách tách này gọi là|*tuyển nổi.']], 6: [['tc', 'word', '7EEFE9', 'Mỗi vòng quay,|một chiếc gạt hớt lớp'], ['tc', 'word', '7EEFE9', 'bọt bẩn sang máng bên cạnh.'], ['tc', 'word', '7EEFE9', 'Đây mới là lúc|dòng chữ thực sự'], ['tc', 'word', '7EEFE9', '*rời khỏi bể.'], ['bc', 'word', '7EEFE9', 'Theo mô tả của trường,|thiết bị ấy làm việc'], ['bc', 'word', '7EEFE9', 'rất tốt với các hạt mực|nhỏ từ giấy văn phòng in laser.'], ['bc', 'word', '7EEFE9', 'Bây giờ đến lượt|tờ giấy thứ hai.']], 7: [['tc', 'word', '7EEFE9', 'Một số loại mực|gốc nước khi đánh tơi'], ['tc', 'word', '7EEFE9', 'lại cho vô số hạt|*cực mịn,'], ['tc', 'word', '7EEFE9', 'rất ưa nước.'], ['tc', 'word', '7EEFE9', 'Chúng khó đi theo bọt khí.'], ['tc', 'word', '7EEFE9', 'Có hạt còn bám trở|lại lên sợi, chui cả'], ['bc', 'word', '7EEFE9', 'vào khoảng rỗng bên trong.'], ['bc', 'word', '7EEFE9', 'Tờ giấy có thể|mất chữ rất nhanh,'], ['bc', 'word', '7EEFE9', 'nhưng đến lúc muốn|lấy xơ sạch ra,'], ['bc', 'word', '7EEFE9', 'nhà máy lại phải|giải một bài khó hơn.']], 8: [['tc', 'word', '7EEFE9', 'Vậy nếu chỉ thi xem|ai xóa chữ nhanh hơn,'], ['tc', 'word', '7EEFE9', 'có khi bạn thắng.'], ['tc', 'word', '7EEFE9', 'Nhưng nhà máy cần biết sau|khi biến mất khỏi trang giấy,'], ['tc', 'word', '7EEFE9', 'nét chữ đã|*đi đâu.'], ['bc', 'word', '7EEFE9', 'Mình muốn nhìn thấy|nó thêm một lần nữa,'], ['bc', 'word', '7EEFE9', 'đen kịt trên lớp bọt|đang bị gạt ra ngoài.']]}
GIU_CUM = {1: [], 2: ['có thể'], 3: ['có thể'], 4: [], 5: ['có thể'], 6: [], 7: ['bọt khí', 'có thể'], 8: []}
CANH = [
    (1, 'Hai mảnh giấy cùng in một chữ', khung1, 17.65, False, False),
    (2, 'Nét chữ còn trên giấy', khung2, 16.766666666666666, 0.18, False),
    (3, 'Nét đen trên thảm sợi', khung3, 20.733333333333334, 0.18, False),
    (4, 'Bể nước chia thành một trăm ô', khung4, 17.916666666666668, 0.18, False),
    (5, 'Bọt rời đáy bể', khung5, 18.666666666666668, 0.18, False),
    (6, 'Lớp bọt đen sát mặt nước', khung6, 16.383333333333333, 0.18, False),
    (7, 'Hai bên cùng nổi bóng khí', khung7, 18.5, 0.18, False),
    (8, 'Hai mẫu xơ và lớp bọt đen', khung8, 14.166666666666666, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 9.64, 'am': 'paper', 'muc': -35, 'ly_do': 'Chạm giấy'}, {'khung': 2, 't_hh': 6.44, 'am': 'bubble', 'muc': -35, 'ly_do': 'Giọt rơi'}, {'khung': 3, 't_hh': 6.2, 'am': 'swish', 'muc': -35, 'ly_do': 'Xoáy nước'}, {'khung': 5, 't_hh': 7.42, 'am': 'bubble', 'muc': -35, 'ly_do': 'Bọt đi lên'}, {'khung': 6, 't_hh': 1.7, 'am': 'swish', 'muc': -35, 'ly_do': 'Cánh gạt'}, {'khung': 8, 't_hh': 11.78, 'am': 'ding', 'muc': -35, 'ly_do': 'Chốt đường đi hạt mực'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 1.1
KHUNG[1][2].hold_after = 0.95
KHUNG[2][2].hold_after = 1.0333333333333334
KHUNG[3][2].hold_after = 1.4666666666666666
KHUNG[4][2].hold_after = 1.1666666666666667
KHUNG[5][2].hold_after = 0.9666666666666667
KHUNG[6][2].hold_after = 1.3333333333333333
KHUNG[7][2].hold_after = 1.25
