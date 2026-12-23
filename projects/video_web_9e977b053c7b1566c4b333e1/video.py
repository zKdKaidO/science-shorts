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
TEN = 'Vì sao kính thiên văn phải che mất ngôi sao đang ngắm?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Bạn thấy chấm sáng bé xíu cạnh đèn pha bên trái không? Mình che đèn lại nhé. Thấy rồi chứ? Cái chấm ấy sáng suốt từ đầu. Giờ mình bỏ tay ra, và lần này cho bạn hẳn một chiếc kính thiên văn. Bạn định phóng to chỗ nào?', 0.0, 14.083333333333334)], 2: [('Mình thử phóng to ngay chỗ vừa thấy cái chấm. Rắc rối là mảng sáng lóa cũng to theo. Mà ngoài vũ trụ, tình thế còn khó hơn rất nhiều. Một ngôi sao có thể sáng gấp hàng trăm triệu lần hành tinh đang quay quanh nó. Chỉ cần một chút ánh sao tràn sang, hành tinh đã chìm nghỉm.', 0.0, 17.85)], 3: [('Đây là ngôi sao mà nhóm vận hành kính thiên văn Roman chọn để thử. Ngôi sao này tên là Beta Carinae. Có điều này mới lạ. Họ muốn tập chụp hành tinh, nhưng lại thích ngôi sao này vì đến hôm ấy, chưa ai biết có hành tinh nào quanh nó cả. Lát nữa bạn sẽ thấy vì sao.', 0.0, 16.433333333333334)], 4: [('Đầu tiên, họ làm gần giống bàn tay mình lúc nãy. Bên trong kính có những tấm chắn được đặt rất chính xác. Ánh sáng đến từ chính giữa bị chặn đi phần lớn. Ánh sáng đến từ một điểm lệch sang bên, như vị trí một hành tinh, vẫn có đường đi tiếp tới máy ảnh. Mình tưởng che đến đấy là có thể bấm máy được rồi.', 0.0, 19.383333333333333)], 5: [('Nhưng bạn nhìn những đốm sáng còn sót lại này. Chúng ở đâu ra? Ánh sáng có tính chất sóng. Khi đi qua mép một vật cản, nó có thể lan cả vào vùng khuất. Chỉ một sai lệch cực nhỏ trên mặt gương cũng làm ánh sao lọt sang đúng nơi mình muốn tìm hành tinh.', 0.0, 15.866666666666667)], 6: [('Muốn dọn mấy đốm ấy, các kỹ sư dùng hai chiếc gương có thể đổi hình. Mỗi chiếc chỉ rộng chừng năm xăng ti mét, vậy mà phía sau có hơn một nghìn sáu trăm bộ phận tí hon có thể đẩy từng chỗ trên mặt gương. Chỉnh một chút, đường đi của ánh sáng thay đổi theo.', 0.0, 16.3)], 7: [('Họ chụp một tấm, xem ánh sao còn lọt vào đâu, chỉnh gương, rồi chụp lại. Mỗi lượt mất khoảng một giờ. Bạn đang nhìn kết quả của hàng chục lượt như thế, tua thật nhanh. Cuối cùng, cứ một triệu phần ánh sáng ban đầu của ngôi sao, phần lọt qua còn chưa đến một phần.', 0.0, 17.1)], 8: [('Vậy hành tinh đâu? Lần này, vùng tối ấy chính là thứ họ cần chụp. Chọn một ngôi sao chưa thấy hành tinh đi kèm giúp họ đỡ phải phân vân, đốm sáng còn dư là ánh chói hay một hành tinh thật. Còn lần sau, khi chĩa kính về một ngôi sao khác, chính khoảng tối này là chỗ đáng nhìn nhất.', 0.0, 18.2)]}
DAN_CHU = {1: [['tl', 'word', 'FFD381', 'Bạn thấy|*chấm sáng'], ['tl', 'word', 'FFD381', 'bé xíu cạnh|đèn pha bên trái không?'], ['tl', 'word', 'FFD381', 'Mình che đèn lại nhé.'], ['tl', 'word', 'FFD381', 'Thấy rồi chứ?'], ['tl', 'word', 'FFD381', 'Cái chấm ấy sáng suốt từ đầu.'], ['tl', 'word', 'FFD381', 'Giờ mình bỏ tay ra,|và lần này cho bạn'], ['tl', 'word', 'FFD381', 'hẳn một chiếc kính thiên văn.'], ['tl', 'word', 'FFD381', 'Bạn định phóng to chỗ nào?']], 2: [['tc', 'word', '98D8FF', 'Mình thử phóng to ngay|chỗ vừa thấy cái chấm.'], ['tc', 'word', '98D8FF', 'Rắc rối là mảng|sáng lóa cũng to theo.'], ['tc', 'word', '98D8FF', 'Mà ngoài vũ trụ,|tình thế còn khó hơn rất nhiều.'], ['tc', 'word', '98D8FF', 'Một ngôi sao có thể sáng gấp|*hàng trăm triệu'], ['tc', 'word', '98D8FF', 'lần hành tinh|đang quay quanh nó.'], ['tc', 'word', '98D8FF', 'Chỉ cần một chút|ánh sao tràn sang,'], ['tc', 'word', '98D8FF', 'hành tinh đã chìm nghỉm.']], 3: [['bc', 'word', 'FFD381', 'Đây là ngôi sao|mà nhóm vận hành kính'], ['bc', 'word', 'FFD381', 'thiên văn Roman chọn để thử.'], ['bc', 'word', 'FFD381', 'Ngôi sao này tên là|*Beta Carinae.'], ['bc', 'word', 'FFD381', 'Có điều này mới lạ.'], ['bc', 'word', 'FFD381', 'Họ muốn tập chụp hành tinh,|nhưng lại thích ngôi sao này'], ['bc', 'word', 'FFD381', 'vì đến hôm ấy,|chưa ai biết có'], ['bc', 'word', 'FFD381', 'hành tinh nào quanh nó cả.'], ['bc', 'word', 'FFD381', 'Lát nữa bạn sẽ thấy vì sao.']], 4: [['tc', 'word', '98D8FF', 'Đầu tiên, họ làm gần|giống bàn tay mình lúc nãy.'], ['tc', 'word', '98D8FF', 'Bên trong kính|có những tấm chắn'], ['tc', 'word', '98D8FF', 'được đặt rất chính xác.'], ['tc', 'word', '98D8FF', 'Ánh sáng đến từ chính|giữa bị chặn đi phần lớn.'], ['tc', 'word', '98D8FF', 'Ánh sáng đến từ một điểm|lệch sang bên,'], ['tc', 'word', '98D8FF', 'như vị trí một hành tinh,|vẫn có đường'], ['tc', 'word', '98D8FF', '*đi tiếp|tới máy ảnh.'], ['tc', 'word', '98D8FF', 'Mình tưởng che đến đấy là|có thể bấm máy được rồi.']], 5: [['tr', 'word', 'FFD381', 'Nhưng bạn nhìn những đốm|sáng còn sót lại này.'], ['tr', 'word', 'FFD381', 'Chúng ở đâu ra?'], ['tr', 'word', 'FFD381', 'Ánh sáng có tính chất sóng.'], ['tr', 'word', 'FFD381', 'Khi đi qua mép|một vật cản, nó có thể'], ['tr', 'word', 'FFD381', '*lan cả|vào vùng khuất.'], ['tr', 'word', 'FFD381', 'Chỉ một sai lệch cực|nhỏ trên mặt gương cũng làm'], ['tr', 'word', 'FFD381', 'ánh sao lọt sang đúng|nơi mình muốn tìm hành tinh.']], 6: [['tc', 'word', '98D8FF', 'Muốn dọn mấy đốm ấy,|các kỹ sư dùng'], ['tc', 'word', '98D8FF', '*hai chiếc gương|có thể đổi hình.'], ['tc', 'word', '98D8FF', 'Mỗi chiếc chỉ rộng|chừng năm xăng ti mét,'], ['tc', 'word', '98D8FF', 'vậy mà phía sau có|hơn một nghìn sáu trăm'], ['tc', 'word', '98D8FF', 'bộ phận tí hon có thể|đẩy từng chỗ trên mặt gương.'], ['tc', 'word', '98D8FF', 'Chỉnh một chút, đường đi|của ánh sáng thay đổi theo.']], 7: [['tl', 'word', 'FFD381', 'Họ chụp một tấm,|xem ánh sao còn lọt vào đâu,'], ['tl', 'word', 'FFD381', 'chỉnh gương, rồi chụp lại.'], ['tl', 'word', 'FFD381', 'Mỗi lượt mất khoảng một giờ.'], ['tl', 'word', 'FFD381', 'Bạn đang nhìn kết quả|của hàng chục lượt như thế,'], ['tl', 'word', 'FFD381', 'tua thật nhanh.'], ['tl', 'word', 'FFD381', 'Cuối cùng, cứ một triệu|phần ánh sáng ban'], ['tl', 'word', 'FFD381', 'đầu của ngôi sao,|phần lọt qua còn chưa đến'], ['tl', 'word', 'FFD381', '*một phần.']], 8: [['tc', 'word', '98D8FF', 'Vậy hành tinh đâu?'], ['tc', 'word', '98D8FF', 'Lần này,|*vùng tối'], ['tc', 'word', '98D8FF', 'ấy chính là thứ họ cần chụp.'], ['tc', 'word', '98D8FF', 'Chọn một ngôi sao chưa|thấy hành tinh đi kèm'], ['tc', 'word', '98D8FF', 'giúp họ đỡ phải phân vân,|đốm sáng còn dư là ánh'], ['tc', 'word', '98D8FF', 'chói hay một hành tinh thật.'], ['tc', 'word', '98D8FF', 'Còn lần sau,|khi chĩa kính về'], ['tc', 'word', '98D8FF', 'một ngôi sao khác,|chính khoảng tối này'], ['tc', 'word', '98D8FF', 'là chỗ đáng nhìn nhất.']]}
GIU_CUM = {1: ['đèn pha'], 2: ['hành tinh', 'ngôi sao', 'có thể'], 3: ['Beta Carinae', 'hành tinh', 'ngôi sao'], 4: ['tấm chắn', 'ánh sáng', 'hành tinh', 'có thể'], 5: ['Ánh sáng', 'ánh sáng', 'hành tinh', 'có thể'], 6: ['xăng ti mét', 'ánh sáng', 'có thể'], 7: ['một triệu', 'ánh sáng', 'ngôi sao'], 8: ['ngôi sao', 'hành tinh']}
CANH = [
    (1, 'Đèn pha', khung1, 14.083333333333334, False, False),
    (2, 'Phóng to chỗ lóa', khung2, 17.85, 0.18, False),
    (3, 'Mục tiêu kỳ lạ', khung3, 16.433333333333334, 0.18, False),
    (4, 'Tấm chắn', khung4, 19.383333333333333, 0.18, False),
    (5, 'Đốm còn sót', khung5, 15.866666666666667, 0.18, False),
    (6, 'Mặt gương đổi hình', khung6, 16.3, 0.18, False),
    (7, 'Tua nhanh hàng chục giờ', khung7, 17.1, 0.18, False),
    (8, 'Điểm đáng nhìn', khung8, 18.2, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'khong_gian', 'duck_db': -12}, 'ambience': 'khong_gian', 'sfx': {'cue': [{'khung': 1, 't_hh': 3.36, 'am': 'tick', 'muc': -33, 'ly_do': 'Giữ độ sáng chấm cam cố định cạnh đèn trái'}, {'khung': 2, 't_hh': 4.1, 'am': 'whoosh', 'muc': -33, 'ly_do': 'Phóng cùng lúc điểm nhỏ và quầng trắng trên ảnh'}, {'khung': 3, 't_hh': 4.26, 'am': 'shimmer', 'muc': -33, 'ly_do': 'Đưa ảnh mở chuỗi của Roman lên khung dọc'}, {'khung': 4, 't_hh': 8.4, 'am': 'tick', 'muc': -33, 'ly_do': 'Hai chùm tia đi từ các hướng khác nhau qua hệ quang'}, {'khung': 6, 't_hh': 11.08, 'am': 'pop', 'muc': -33, 'ly_do': 'Cho thấy hai gương'}, {'khung': 7, 't_hh': 12.06, 'am': 'tick', 'muc': -33, 'ly_do': 'Dùng chuỗi quan sát thật trong [1] theo đúng thứ tự, khóa vị trí'}, {'khung': 8, 't_hh': 1.94, 'am': 'ding', 'muc': -33, 'ly_do': 'Lặp chiếc đèn và chấm cam một nhịp rồi cắt hẳn sang ảnh cuối'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
