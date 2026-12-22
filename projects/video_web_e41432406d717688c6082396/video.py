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
TEN = 'Một chiếc bật lửa đã làm lộ trí nhớ của kim loại thế nào?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Trên bàn họp có một dải kim loại gấp nếp như chiếc đàn xếp. Người thứ nhất kéo ra, bóp lại, chuyền cho người thứ hai. Cứ thế qua bao nhiêu bàn tay, nó vẫn chưa gãy. Mọi chuyện đang diễn ra đúng như người mang nó đến mong đợi. Cho đến khi một người trong phòng lấy ra chiếc bật lửa.', 0.0, 19.0)], 2: [('Câu chuyện được kể lại từ một phòng thí nghiệm của Hải quân Mỹ vào đầu thập niên sáu mươi. Nhà nghiên cứu William Buehler đang làm việc với một hợp kim của niken và titan. Muốn cho mọi người thấy nó chịu được bao nhiêu lần uốn tới uốn lui, ông chuẩn bị dải kim loại có rất nhiều nếp gấp sát nhau.', 0.0, 19.383333333333333)], 3: [('Hôm họp, người trợ lý mang mẫu đến thay ông. Một người dự họp dùng bật lửa hơ dải kim loại đang ép sát nếp. Dải kim loại tự duỗi ra. Chỉ cần nóng lên thôi, sao những chỗ đã bị gập lại biết đường mở ra cho đúng?', 0.0, 14.083333333333334)], 4: [('Nếu là dây chun, bạn buông tay thì nó bật trở lại ngay. Nếu là một đoạn dây kim loại thường đã bị bẻ gập hẳn, bạn buông tay, nếp gập cứ ở đó. Hợp kim có tên Nitinol này lại có thể giữ dáng bạn vừa nắn cho tới khi đủ nóng. Chìa khóa nằm ở một lần đổi chỗ của các nguyên tử.', 0.0, 18.466666666666665)], 5: [('Lấy một sợi hợp kim đã được xử lý để có hình bông hoa khi ấm. Lúc nguội xuống qua vùng chuyển đổi, các nguyên tử dịch đi rất ít, nhưng cả mạng tinh thể đổi cách sắp xếp. Nhiều vùng nhỏ bên trong có thể nghiêng theo các hướng khác nhau. Bạn hãy để ý một vùng ngay chỗ cánh hoa cong nhất.', 0.0, 19.3)], 6: [('Khi mình nắn cánh hoa ra thẳng, những vùng có hướng thuận với lực tác dụng lớn dần, chiếm chỗ của các vùng kia. Cả sợi dây đổi dáng theo. Bỏ tay ra, sự sắp xếp này có thể giữ nguyên. Nếu chỉ nhìn từ ngoài, lúc này chẳng có dấu vết gì cho thấy dây từng là một bông hoa.', 0.0, 17.75)], 7: [('Nhưng khi đủ ấm, tinh thể đổi trở về kiểu ban đầu. Phần biến dạng do các vùng vừa đổi hướng được thu hồi, cánh hoa cong trở lại. Giờ thử một câu khó hơn. Nếu để nguội, bông hoa có tự duỗi thành sợi dây thẳng không? Với kiểu nhớ hình một chiều này, câu trả lời thường là không.', 0.0, 19.033333333333335)], 8: [('Muốn xem lại màn biểu diễn, ta phải dùng tay nắn nó lần nữa. Nghĩ đến cuộc họp đầu phim, có một chi tiết thật hay. Mọi người thử gập dải kim loại thật nhiều lần. Người cầm chiếc bật lửa tình cờ hỏi được điều ngược lại. Liệu nó có thể tự gỡ những nếp gập ấy không?', 0.0, 17.65)]}
DAN_CHU = {1: [['tc', 'word', 'FFCD89', 'Trên bàn họp có|một dải kim loại gấp'], ['tc', 'word', 'FFCD89', 'nếp như chiếc đàn xếp.'], ['tc', 'word', 'FFCD89', 'Người thứ nhất kéo ra, bóp lại,|chuyền cho người thứ hai.'], ['tc', 'word', 'FFCD89', 'Cứ thế qua bao|nhiêu bàn tay, nó vẫn'], ['bc', 'word', 'FFCD89', '*chưa gãy.'], ['bc', 'word', 'FFCD89', 'Mọi chuyện đang diễn|ra đúng như người'], ['bc', 'word', 'FFCD89', 'mang nó đến mong đợi.'], ['bc', 'word', 'FFCD89', 'Cho đến khi một người trong|phòng lấy ra chiếc bật lửa.']], 2: [['tc', 'word', 'FFCD89', 'Câu chuyện được kể|lại từ một phòng thí'], ['tc', 'word', 'FFCD89', 'nghiệm của Hải quân Mỹ|vào đầu thập niên sáu mươi.'], ['tc', 'word', 'FFCD89', 'Nhà nghiên cứu William|Buehler đang làm việc'], ['tc', 'word', 'FFCD89', 'với một hợp kim của|*niken và titan.'], ['bc', 'word', 'FFCD89', 'Muốn cho mọi người thấy|nó chịu được bao nhiêu'], ['bc', 'word', 'FFCD89', 'lần uốn tới uốn lui,|ông chuẩn bị dải kim loại'], ['bc', 'word', 'FFCD89', 'có rất nhiều nếp gấp sát nhau.']], 3: [['tc', 'word', 'FFCD89', 'Hôm họp, người trợ lý|mang mẫu đến thay ông.'], ['tc', 'word', 'FFCD89', 'Một người dự họp|dùng bật lửa hơ dải'], ['tc', 'word', 'FFCD89', 'kim loại đang ép sát nếp.'], ['bc', 'word', 'FFCD89', 'Dải kim loại|*tự duỗi ra.'], ['bc', 'word', 'FFCD89', 'Chỉ cần nóng lên thôi,|sao những chỗ đã bị gập'], ['bc', 'word', 'FFCD89', 'lại biết đường mở ra cho đúng?']], 4: [['tc', 'word', 'FFCD89', 'Nếu là dây chun,|bạn buông tay thì'], ['tc', 'word', 'FFCD89', 'nó bật trở lại ngay.'], ['tc', 'word', 'FFCD89', 'Nếu là một đoạn dây|kim loại thường đã bị'], ['tc', 'word', 'FFCD89', 'bẻ gập hẳn, bạn buông tay,|nếp gập cứ ở đó.'], ['bc', 'word', 'FFCD89', 'Hợp kim có tên|*Nitinol'], ['bc', 'word', 'FFCD89', 'này lại có thể|giữ dáng bạn vừa nắn'], ['bc', 'word', 'FFCD89', 'cho tới khi đủ nóng.'], ['bc', 'word', 'FFCD89', 'Chìa khóa nằm ở một lần|đổi chỗ của các nguyên tử.']], 5: [['tc', 'word', 'FFCD89', 'Lấy một sợi hợp kim|đã được xử lý để có hình'], ['tc', 'word', 'FFCD89', '*bông hoa|khi ấm.'], ['tc', 'word', 'FFCD89', 'Lúc nguội xuống qua|vùng chuyển đổi, các nguyên'], ['tc', 'word', 'FFCD89', 'tử dịch đi rất ít,|nhưng cả mạng tinh thể'], ['bc', 'word', 'FFCD89', 'đổi cách sắp xếp.'], ['bc', 'word', 'FFCD89', 'Nhiều vùng nhỏ bên|trong có thể nghiêng'], ['bc', 'word', 'FFCD89', 'theo các hướng khác nhau.'], ['bc', 'word', 'FFCD89', 'Bạn hãy để ý một vùng|ngay chỗ cánh hoa cong nhất.']], 6: [['tc', 'word', 'FFCD89', 'Khi mình nắn|cánh hoa ra thẳng,'], ['tc', 'word', 'FFCD89', 'những vùng có hướng thuận|với lực tác dụng lớn dần,'], ['tc', 'word', 'FFCD89', 'chiếm chỗ của các vùng kia.'], ['tc', 'word', 'FFCD89', 'Cả sợi dây đổi dáng theo.'], ['tc', 'word', 'FFCD89', 'Bỏ tay ra,|sự sắp xếp này có thể'], ['bc', 'word', 'FFCD89', '*giữ nguyên.'], ['bc', 'word', 'FFCD89', 'Nếu chỉ nhìn từ ngoài,|lúc này chẳng có dấu'], ['bc', 'word', 'FFCD89', 'vết gì cho thấy dây|từng là một bông hoa.']], 7: [['tc', 'word', 'FFCD89', 'Nhưng khi đủ ấm,|tinh thể đổi trở'], ['tc', 'word', 'FFCD89', 'về kiểu ban đầu.'], ['tc', 'word', 'FFCD89', 'Phần biến dạng do các vùng|vừa đổi hướng được thu hồi,'], ['tc', 'word', 'FFCD89', 'cánh hoa cong trở lại.'], ['tc', 'word', 'FFCD89', 'Giờ thử một câu khó hơn.'], ['bc', 'word', 'FFCD89', 'Nếu để nguội,|bông hoa có tự duỗi'], ['bc', 'word', 'FFCD89', 'thành sợi dây thẳng không?'], ['bc', 'word', 'FFCD89', 'Với kiểu nhớ hình|*một chiều'], ['bc', 'word', 'FFCD89', 'này, câu trả|lời thường là không.']], 8: [['tc', 'word', 'FFCD89', 'Muốn xem lại màn biểu diễn,|ta phải dùng tay'], ['tc', 'word', 'FFCD89', 'nắn nó lần nữa.'], ['tc', 'word', 'FFCD89', 'Nghĩ đến cuộc họp đầu phim,|có một chi tiết thật hay.'], ['tc', 'word', 'FFCD89', 'Mọi người thử gập dải|kim loại thật nhiều lần.'], ['bc', 'word', 'FFCD89', 'Người cầm chiếc bật lửa tình|cờ hỏi được điều ngược lại.'], ['bc', 'word', 'FFCD89', 'Liệu nó có thể|*tự gỡ'], ['bc', 'word', 'FFCD89', 'những nếp gập ấy không?']]}
GIU_CUM = {1: ['kim loại'], 2: ['hợp kim', 'kim loại'], 3: ['kim loại'], 4: ['hợp kim', 'kim loại', 'có thể'], 5: ['hợp kim', 'tinh thể', 'có thể'], 6: ['có thể'], 7: ['tinh thể'], 8: ['kim loại', 'có thể']}
CANH = [
    (1, 'Dải bạc xếp nếp trên bàn họp', khung1, 19.0, False, False),
    (2, 'Ký hiệu hai thành phần trên bàn', khung2, 19.383333333333333, 0.18, False),
    (3, 'Bật lửa ở dưới dải nếp', khung3, 14.083333333333334, 0.18, False),
    (4, 'Ba dây cùng bị kéo lệch', khung4, 18.466666666666665, 0.18, False),
    (5, 'Bông hoa dây kim loại', khung5, 19.3, 0.18, False),
    (6, 'Hai hướng nghiêng gần bằng', khung6, 17.75, 0.18, False),
    (7, 'Dây đã nắn thẳng', khung7, 19.033333333333335, 0.18, False),
    (8, 'Mẫu dây hình hoa quay về cạnh kim loại', khung8, 17.65, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'lich_su', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 5.48, 'am': 'thud', 'muc': -35, 'ly_do': 'Kim loại co nhẹ'}, {'khung': 3, 't_hh': 4.42, 'am': 'pop', 'muc': -35, 'ly_do': 'Tiếng bật'}, {'khung': 4, 't_hh': 13.4, 'am': 'swish', 'muc': -35, 'ly_do': 'Tiếng đàn hồi'}, {'khung': 6, 't_hh': 3.68, 'am': 'swish', 'muc': -35, 'ly_do': 'Lướt theo miền'}, {'khung': 7, 't_hh': 0.6, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Âm sáng khi cánh cong'}, {'khung': 8, 't_hh': 2.42, 'am': 'ding', 'muc': -35, 'ly_do': 'Điểm chuông nhẹ'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 1.0
KHUNG[1][2].hold_after = 0.95
KHUNG[2][2].hold_after = 1.15
KHUNG[3][2].hold_after = 1.3666666666666667
KHUNG[4][2].hold_after = 1.3
KHUNG[5][2].hold_after = 1.35
KHUNG[6][2].hold_after = 1.4166666666666667
KHUNG[7][2].hold_after = 1.3333333333333333
