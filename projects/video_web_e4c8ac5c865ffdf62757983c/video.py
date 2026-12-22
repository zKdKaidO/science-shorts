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
TEN = 'Sao con rầy cần cả một cái máy bắn để đi vệ sinh?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Ở dưới gốc cây có những chấm nước li ti rơi xuống. Trời vẫn nắng. Mình đưa máy lên cao hơn một chút, chỗ con rầy đèn lồng đốm đang đậu.', 0.0, 8.833333333333334)], 2: [('Sau đuôi nó có một giọt nước lớn dần. Bạn chờ xem nó rơi thẳng xuống nhé. Ơ, biến mất rồi! Tua ngược lại mới thấy giọt ấy vừa bị bắn hẳn ra xa.', 0.0, 9.3)], 3: [('Con rầy chọc vòi vào cây để hút nhựa. Một phần chất lỏng đi qua cơ thể rồi ra ngoài, mang theo khá nhiều đường. Nếu có nhiều con cùng đậu phía trên, chất thải dính ấy có thể phủ lên cả lá và cành bên dưới. Nhưng khoan lo cho chiếc lá. Làm sao chính con rầy gỡ được giọt dính ấy ra khỏi người mình trước đã?', 0.0, 19.85)], 4: [('Mình nhúng đầu một chiếc đũa vào nước rồi nhấc lên. Bạn thấy giọt nước treo dưới đầu đũa chứ? Trái Đất vẫn kéo nó xuống đấy. Chỉ có điều sức căng ở mặt nước cùng với chỗ nước bám vào đũa đủ giữ giọt nhỏ này lại. Thêm nước cho giọt lớn dần, đến một lúc sức nặng thắng thế và giọt mới rơi.', 0.0, 18.666666666666668)], 5: [('Bây giờ tưởng tượng cả người bạn cũng chỉ lớn hơn giọt ấy có một chút. Mỗi lần chờ cho nó đủ nặng để tự rơi, bạn phải đeo một khối chất lỏng ngày càng cồng kềnh. Để xem con rầy giải quyết thế nào, nhóm nghiên cứu đã vừa quay tốc độ cao, vừa dùng ảnh chụp cắt lớp để nhìn cấu tạo phần đuôi.', 0.0, 18.416666666666668)], 6: [('Ngay cạnh chỗ giọt dịch hình thành có một phần phụ nhỏ có thể cử động. Ở con non, nó xoay gần giống cánh cửa quanh bản lề, gạt ép giọt ra ngoài. Nếu dừng phim ở đây, có lẽ mình sẽ vẽ cho con trưởng thành một cánh cửa lớn hơn. Nhưng ảnh cắt lớp còn cho thấy một thay đổi rất đáng chú ý ngay tại bản lề.', 0.0, 18.983333333333334)], 7: [('Khi lớn, phần phụ ấy dài ra và ở gốc có một cấu trúc đàn hồi. Trong lúc giọt dịch tụ lại, phần phụ ngả ra sau, nén cấu trúc này. Nó giống như lúc bạn dùng ngón tay bẻ nhẹ một chiếc thước nhựa mềm. Bạn có thể bẻ từ từ, nhưng ngay khi buông tay, đầu thước bật về rất nhanh, mang theo thứ đang nằm trên đó.', 0.0, 19.066666666666666)], 8: [('Giờ mình tua thật chậm lần cuối. Giọt dịch đang phình ra, cái cần lùi lại, rồi vút một cái, giọt đã rời khỏi con rầy. Bạn nhìn xuống đầu đũa của mình đi. Giọt nước ban nãy phải lớn đến mức thắng được lực đang níu nó. Con rầy thì có cách khác. Nó tích sẵn một cú hất ngay trong lúc chờ giọt nước lớn lên.', 0.0, 19.25)]}
DAN_CHU = {1: [['tc', 'word', 'FFE490', 'Ở dưới gốc cây có những chấm|nước li ti rơi xuống.'], ['tc', 'word', 'FFE490', 'Trời vẫn nắng.'], ['tc', 'word', 'FFE490', 'Mình đưa máy lên cao|hơn một chút, chỗ con'], ['tc', 'word', 'FFE490', 'rầy đèn lồng đốm đang đậu.']], 2: [['bc', 'word', 'FFDF74', 'Sau đuôi nó có|một giọt nước lớn dần.'], ['bc', 'word', 'FFDF74', 'Bạn chờ xem nó|rơi thẳng xuống nhé.'], ['bc', 'word', 'FFDF74', 'Ơ, biến mất rồi!'], ['bc', 'word', 'FFDF74', 'Tua ngược lại mới thấy giọt ấy|vừa bị bắn hẳn ra xa.']], 3: [['tc', 'word', 'B5FDD6', 'Con rầy chọc vòi|vào cây để hút nhựa.'], ['tc', 'word', 'B5FDD6', 'Một phần chất lỏng đi|qua cơ thể rồi ra ngoài,'], ['tc', 'word', 'B5FDD6', 'mang theo khá nhiều đường.'], ['tc', 'word', 'B5FDD6', 'Nếu có nhiều con|cùng đậu phía trên,'], ['bc', 'word', 'B5FDD6', 'chất thải dính ấy|có thể phủ lên cả'], ['bc', 'word', 'B5FDD6', 'lá và cành bên dưới.'], ['bc', 'word', 'B5FDD6', 'Nhưng khoan lo cho chiếc lá.'], ['bc', 'word', 'B5FDD6', 'Làm sao chính con rầy|gỡ được giọt dính ấy'], ['bc', 'word', 'B5FDD6', 'ra khỏi người mình trước đã?']], 4: [['tc', 'word', '81EDFF', 'Mình nhúng đầu một chiếc|đũa vào nước rồi nhấc lên.'], ['tc', 'word', '81EDFF', 'Bạn thấy giọt nước|treo dưới đầu đũa chứ?'], ['tc', 'word', '81EDFF', 'Trái Đất vẫn kéo nó xuống đấy.'], ['tc', 'word', '81EDFF', 'Chỉ có điều sức căng|ở mặt nước cùng với chỗ'], ['tc', 'word', '81EDFF', 'nước bám vào đũa đủ|giữ giọt nhỏ này lại.'], ['tc', 'word', '81EDFF', 'Thêm nước cho giọt lớn dần,|đến một lúc'], ['tc', 'word', '81EDFF', '*sức nặng|thắng thế và giọt mới rơi.']], 5: [['bc', 'word', 'FFDF80', 'Bây giờ tưởng tượng cả|người bạn cũng chỉ lớn'], ['bc', 'word', 'FFDF80', 'hơn giọt ấy có một chút.'], ['bc', 'word', 'FFDF80', 'Mỗi lần chờ cho nó|đủ nặng để tự rơi,'], ['bc', 'word', 'FFDF80', 'bạn phải đeo một khối|chất lỏng ngày càng'], ['bc', 'word', 'FFDF80', '*cồng kềnh.'], ['bc', 'word', 'FFDF80', 'Để xem con rầy giải quyết|thế nào, nhóm nghiên cứu'], ['bc', 'word', 'FFDF80', 'đã vừa quay tốc độ cao,|vừa dùng ảnh chụp cắt lớp'], ['bc', 'word', 'FFDF80', 'để nhìn cấu tạo phần đuôi.']], 6: [['tc', 'word', '9FF0E8', 'Ngay cạnh chỗ giọt dịch|hình thành có một phần'], ['tc', 'word', '9FF0E8', 'phụ nhỏ có thể cử động.'], ['tc', 'word', '9FF0E8', 'Ở con non,|nó xoay gần giống'], ['tc', 'word', '9FF0E8', '*cánh cửa|quanh bản lề,'], ['tc', 'word', '9FF0E8', 'gạt ép giọt ra ngoài.'], ['tc', 'word', '9FF0E8', 'Nếu dừng phim ở đây,|có lẽ mình sẽ vẽ'], ['tc', 'word', '9FF0E8', 'cho con trưởng thành một|*cánh cửa'], ['tc', 'word', '9FF0E8', 'lớn hơn.'], ['tc', 'word', '9FF0E8', 'Nhưng ảnh cắt lớp còn cho|thấy một thay đổi rất đáng'], ['tc', 'word', '9FF0E8', 'chú ý ngay tại bản lề.']], 7: [['bc', 'word', 'FFE397', 'Khi lớn, phần phụ ấy|dài ra và ở gốc'], ['bc', 'word', 'FFE397', 'có một cấu trúc đàn hồi.'], ['bc', 'word', 'FFE397', 'Trong lúc giọt dịch tụ lại,|phần phụ ngả ra sau,'], ['bc', 'word', 'FFE397', 'nén cấu trúc này.'], ['bc', 'word', 'FFE397', 'Nó giống như lúc bạn|dùng ngón tay bẻ nhẹ'], ['bc', 'word', 'FFE397', 'một chiếc thước nhựa mềm.'], ['bc', 'word', 'FFE397', 'Bạn có thể bẻ từ từ,|nhưng ngay khi buông tay,'], ['bc', 'word', 'FFE397', 'đầu thước|*bật về'], ['bc', 'word', 'FFE397', 'rất nhanh, mang theo|thứ đang nằm trên đó.']], 8: [['tc', 'word', 'FFE397', 'Giờ mình tua|thật chậm lần cuối.'], ['tc', 'word', 'FFE397', 'Giọt dịch đang phình ra,|cái cần lùi lại,'], ['tc', 'word', 'FFE397', 'rồi vút một cái,|giọt đã rời khỏi con rầy.'], ['tc', 'word', 'FFE397', 'Bạn nhìn xuống|đầu đũa của mình đi.'], ['tc', 'word', 'FFE397', 'Giọt nước ban nãy|phải lớn đến mức thắng'], ['tc', 'word', 'FFE397', 'được lực đang níu nó.'], ['tc', 'word', 'FFE397', 'Con rầy thì có cách khác.'], ['tc', 'word', 'FFE397', 'Nó|*tích sẵn'], ['tc', 'word', 'FFE397', 'một cú hất ngay trong|lúc chờ giọt nước lớn lên.']]}
GIU_CUM = {1: ['rầy đèn lồng đốm'], 2: ['giọt nước'], 3: ['hút nhựa', 'chất thải', 'có thể'], 4: ['Trái Đất', 'sức căng'], 5: ['tốc độ cao', 'cắt lớp', 'độ cao', 'tốc độ'], 6: ['con non', 'bản lề', 'có thể'], 7: ['đàn hồi', 'thước nhựa', 'có thể'], 8: ['đầu đũa', 'cú hất']}
CANH = [
    (1, 'Mưa dưới tán', khung1, 8.833333333333334, False, False),
    (2, 'Giọt đuôi rầy', khung2, 9.3, 0.18, False),
    (3, 'Rầy bám thân cây', khung3, 19.85, 0.18, False),
    (4, 'Một đầu đũa ướt', khung4, 18.666666666666668, 0.18, False),
    (5, 'Giọt to cạnh rầy', khung5, 18.416666666666668, 0.18, False),
    (6, 'Cần gạt ở rầy non', khung6, 18.983333333333334, 0.18, False),
    (7, 'Gốc đàn hồi', khung7, 19.066666666666666, 0.18, False),
    (8, 'Cú phóng', khung8, 19.25, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 2.29, 'am': 'bubble', 'muc': -35, 'ly_do': 'Giọt nước chạm mặt lá'}, {'khung': 2, 't_hh': 3.96, 'am': 'swish', 'muc': -35, 'ly_do': 'Giọt vút khỏi đuôi ngay trước khi người kể ngạc nhiên'}, {'khung': 2, 't_hh': 5.69, 'am': 'whoosh_rev', 'muc': -35, 'ly_do': 'Tua ngược cú bắn để tìm lại giọt'}, {'khung': 3, 't_hh': 10.47, 'am': 'bubble', 'muc': -35, 'ly_do': 'Giọt dịch rơi xuống lá'}, {'khung': 4, 't_hh': 17.89, 'am': 'bubble', 'muc': -35, 'ly_do': 'Giọt lớn vỡ vào mặt nước'}, {'khung': 5, 't_hh': 15.45, 'am': 'sonar', 'muc': -35, 'ly_do': 'Đường quét ngang chỗ gắn cần'}, {'khung': 6, 't_hh': 8.41, 'am': 'swish', 'muc': -35, 'ly_do': 'Cần gạt ép giọt đi'}, {'khung': 7, 't_hh': 14.86, 'am': 'pop', 'muc': -35, 'ly_do': 'Đầu thước bật về'}, {'khung': 8, 't_hh': 4.88, 'am': 'swish', 'muc': -35, 'ly_do': 'Cần nhả giọt khi xem chậm'}, {'khung': 8, 't_hh': 13, 'am': 'bubble', 'muc': -35, 'ly_do': 'Giọt đã đủ nặng rời đũa'}, {'khung': 8, 't_hh': 18.55, 'am': 'swish', 'muc': -35, 'ly_do': 'Khép bằng lần phóng cuối'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
