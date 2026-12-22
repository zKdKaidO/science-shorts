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
TEN = 'Viên mưa đá đã nhỏ đi trước khi đo. Nó từng lớn đến đâu?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Người nhặt được viên mưa đá này đã làm một việc rất hợp lý. Ông đem nó cất ngay vào tủ đông để chờ người tới đo. Rồi có một chuyện chẳng ai muốn xảy ra trong lúc giữ một kỷ lục bằng nước đá. Nhà ông mất điện.', 0.0, 14.35)], 2: [('Hôm ấy là ngày hai mươi ba tháng bảy năm hai nghìn mười, ở thị trấn Vivian, bang Nam Dakota, nước Mỹ. Lúc nhân viên khí tượng đo được, viên đá vẫn còn rộng hơn hai mươi phân và nặng gần chín lạng. Cả một khối băng như thế vừa rơi từ trên trời xuống. Ban đầu nó còn lớn đến đâu? Cứ cộng lại phần nước đã tan là xong chứ gì? Có điều ai đã hứng nước từ lúc nó chạm đất?', 0.0, 23.866666666666667)], 3: [('Người ta biết nó đã nhỏ đi đáng kể. Nhưng biết tủ đông từng mất điện đâu có nghĩa là biết chính xác bao nhiêu băng đã tan, hay bao nhiêu băng đã chuyển thẳng thành hơi. Vì vậy, hồ sơ ghi kích thước lúc đo. Đáng tiếc thật. Nhưng trong một viên mưa đá, còn có những dấu vết khác rất đáng đọc.', 0.0, 19.05)], 4: [('Mình đổi sang mặt cắt của một viên khác nhé. Ở giữa có một lõi nhỏ. Bao quanh nó là những vành băng, chỗ trắng đục như sữa, chỗ trong đến mức nhìn xuyên qua. Nếu đếm được năm vành, có thể kết luận viên đá đã bị thổi lên rồi rơi xuống trong mây năm lần không?', 0.0, 17.65)], 5: [('Trong mây dông có những luồng khí đi lên đủ mạnh để giữ hạt băng ở trên cao. Xung quanh, rất nhiều giọt nước dù đã lạnh dưới không độ vẫn còn lỏng. Hạt băng va vào chúng. Từng giọt bám lên mặt hạt. Và ngay lúc này, có một cuộc đua quyết định màu của lớp băng sắp hình thành.', 0.0, 18.6)], 6: [('Đó là cuộc đua giữa nước đang đông lại và những bọt khí nhỏ đang tìm đường thoát. Nước đông rất nhanh, nhiều bọt mắc kẹt. Ánh sáng gặp những bọt ấy bị tán ra nhiều hướng, làm cả lớp trắng đục. Nếu trên mặt viên đá còn một màng nước lỏng lâu hơn, khí kịp thoát, lớp băng có thể trong hơn.', 0.0, 19.25)], 7: [('Giờ mình cho viên đá đi ngang qua đám mây. Vẫn gần như cùng độ cao, nhưng bên này có nhiều nước lỏng, bên kia ít hơn. Điều kiện đóng băng đã có thể thay đổi, tạo thêm một vành mới. Viên đá thậm chí chưa cần đi hết một chuyến lên rồi xuống nào cả.', 0.0, 17.083333333333332)], 8: [('Thế nên đếm vành không ra được số chuyến bay, cũng như nhìn lại chiếc tủ đông không tính ra được đường kính ban đầu. Nhưng một bọt khí nhỏ bị nhốt trong băng lại giữ được chuyện xảy ra trên trời. Ngay tại chỗ này, nước đã kịp đóng băng trước khi nó thoát ra.', 0.0, 16.933333333333334)]}
DAN_CHU = {1: [['tc', 'word', 'FFDF89', 'Người nhặt được viên|mưa đá này đã làm'], ['tc', 'word', 'FFDF89', 'một việc rất hợp lý.'], ['tc', 'word', 'FFDF89', 'Ông đem nó cất ngay vào|*tủ đông'], ['bc', 'word', 'FFDF89', 'để chờ người tới đo.'], ['bc', 'word', 'FFDF89', 'Rồi có một chuyện chẳng ai|muốn xảy ra trong lúc giữ'], ['bc', 'word', 'FFDF89', 'một kỷ lục bằng nước đá.'], ['bc', 'word', 'FFDF89', 'Nhà ông mất điện.']], 2: [['tc', 'word', 'FFDF89', 'Hôm ấy là ngày hai mươi ba|tháng bảy năm hai nghìn mười,|ở thị trấn Vivian,'], ['tc', 'word', 'FFDF89', 'bang Nam Dakota, nước Mỹ.'], ['tc', 'word', 'FFDF89', 'Lúc nhân viên khí tượng đo|được, viên đá vẫn còn rộng'], ['tc', 'word', 'FFDF89', '*hơn hai mươi phân|và nặng gần chín lạng.'], ['bc', 'word', 'FFDF89', 'Cả một khối băng như thế|vừa rơi từ trên trời xuống.'], ['bc', 'word', 'FFDF89', 'Ban đầu nó còn lớn đến đâu?'], ['bc', 'word', 'FFDF89', 'Cứ cộng lại phần nước|đã tan là xong chứ gì?'], ['bc', 'word', 'FFDF89', 'Có điều ai đã hứng|nước từ lúc nó chạm đất?']], 3: [['tc', 'word', 'FFDF89', 'Người ta biết nó|đã nhỏ đi đáng kể.'], ['tc', 'word', 'FFDF89', 'Nhưng biết tủ đông|từng mất điện đâu có'], ['tc', 'word', 'FFDF89', 'nghĩa là biết chính xác|bao nhiêu băng đã tan,'], ['tc', 'word', 'FFDF89', 'hay bao nhiêu băng|đã chuyển thẳng thành hơi.'], ['bc', 'word', 'FFDF89', 'Vì vậy, hồ sơ ghi kích thước|*lúc đo.'], ['bc', 'word', 'FFDF89', 'Đáng tiếc thật.'], ['bc', 'word', 'FFDF89', 'Nhưng trong một viên mưa đá,|còn có những dấu'], ['bc', 'word', 'FFDF89', 'vết khác rất đáng đọc.']], 4: [['tc', 'word', 'FFDF89', 'Mình đổi sang mặt cắt|của một viên khác nhé.'], ['tc', 'word', 'FFDF89', 'Ở giữa có một lõi nhỏ.'], ['tc', 'word', 'FFDF89', 'Bao quanh nó|là những vành băng,'], ['tc', 'word', 'FFDF89', 'chỗ trắng đục như sữa, chỗ|trong đến mức nhìn xuyên qua.'], ['bc', 'word', 'FFDF89', 'Nếu đếm được|*năm vành,'], ['bc', 'word', 'FFDF89', 'có thể kết luận viên|đá đã bị thổi lên'], ['bc', 'word', 'FFDF89', 'rồi rơi xuống trong|mây năm lần không?']], 5: [['tc', 'word', 'FFDF89', 'Trong mây dông có|những luồng khí đi'], ['tc', 'word', 'FFDF89', 'lên đủ mạnh để giữ|hạt băng ở trên cao.'], ['tc', 'word', 'FFDF89', 'Xung quanh, rất nhiều giọt|nước dù đã lạnh dưới không độ'], ['tc', 'word', 'FFDF89', '*vẫn còn lỏng.'], ['bc', 'word', 'FFDF89', 'Hạt băng va vào chúng.'], ['bc', 'word', 'FFDF89', 'Từng giọt bám lên mặt hạt.'], ['bc', 'word', 'FFDF89', 'Và ngay lúc này,|có một cuộc đua'], ['bc', 'word', 'FFDF89', 'quyết định màu của lớp|băng sắp hình thành.']], 6: [['tc', 'word', 'FFDF89', 'Đó là cuộc đua giữa nước|đang đông lại và những bọt khí'], ['tc', 'word', 'FFDF89', 'nhỏ đang tìm đường thoát.'], ['tc', 'word', 'FFDF89', 'Nước đông rất nhanh,|nhiều bọt mắc kẹt.'], ['tc', 'word', 'FFDF89', 'Ánh sáng gặp những bọt ấy|bị tán ra nhiều hướng,'], ['bc', 'word', 'FFDF89', 'làm cả lớp|*trắng đục.'], ['bc', 'word', 'FFDF89', 'Nếu trên mặt viên đá|còn một màng nước lỏng'], ['bc', 'word', 'FFDF89', 'lâu hơn, khí kịp thoát,|lớp băng có thể trong hơn.']], 7: [['tc', 'word', 'FFDF89', 'Giờ mình cho viên đá|đi ngang qua đám mây.'], ['tc', 'word', 'FFDF89', 'Vẫn gần như cùng độ cao,|nhưng bên này có nhiều'], ['tc', 'word', 'FFDF89', 'nước lỏng, bên kia ít hơn.'], ['tc', 'word', 'FFDF89', 'Điều kiện đóng băng|đã có thể thay đổi, tạo thêm'], ['bc', 'word', 'FFDF89', '*một vành mới.'], ['bc', 'word', 'FFDF89', 'Viên đá thậm chí chưa|cần đi hết một chuyến lên'], ['bc', 'word', 'FFDF89', 'rồi xuống nào cả.']], 8: [['tc', 'word', 'FFDF89', 'Thế nên đếm vành|không ra được số chuyến bay,'], ['tc', 'word', 'FFDF89', 'cũng như nhìn lại chiếc|tủ đông không tính ra'], ['tc', 'word', 'FFDF89', 'được đường kính ban đầu.'], ['tc', 'word', 'FFDF89', 'Nhưng một bọt khí|nhỏ bị nhốt trong băng'], ['bc', 'word', 'FFDF89', 'lại giữ được chuyện xảy ra|*trên trời.'], ['bc', 'word', 'FFDF89', 'Ngay tại chỗ này,|nước đã kịp đóng băng trước'], ['bc', 'word', 'FFDF89', 'khi nó thoát ra.']]}
GIU_CUM = {1: ['mưa đá'], 2: [], 3: ['mưa đá'], 4: ['mặt cắt', 'có thể'], 5: [], 6: ['ánh sáng', 'bọt khí', 'có thể'], 7: ['độ cao', 'có thể'], 8: ['bọt khí', 'đường kính']}
CANH = [
    (1, 'Khối băng lồi trong tủ lạnh', khung1, 14.35, False, False),
    (2, 'Tên địa điểm và viên mưa đá', khung2, 23.866666666666667, 0.18, False),
    (3, 'Ba khối cỡ ban đầu khác nhau', khung3, 19.05, 0.18, False),
    (4, 'Lát cắt viên khác', khung4, 17.65, 0.18, False),
    (5, 'Giọt nước dưới không độ cạnh luồng lên', khung5, 18.6, 0.18, False),
    (6, 'Một bọt ở hai lát băng', khung6, 19.25, 0.18, False),
    (7, 'Hạt băng đi ngang dọc thước', khung7, 17.083333333333332, 0.18, False),
    (8, 'Thước đo và mẫu cắt cạnh nhau', khung8, 16.933333333333334, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 12.46, 'am': 'pop', 'muc': -35, 'ly_do': 'Công tắc'}, {'khung': 2, 't_hh': 7.72, 'am': 'ding', 'muc': -35, 'ly_do': 'Mốc thước'}, {'khung': 3, 't_hh': 6.44, 'am': 'bubble', 'muc': -35, 'ly_do': 'Tiếng giọt'}, {'khung': 5, 't_hh': 10.36, 'am': 'swish', 'muc': -35, 'ly_do': 'Chạm mặt'}, {'khung': 7, 't_hh': 3.64, 'am': 'swish', 'muc': -35, 'ly_do': 'Lướt qua vùng'}, {'khung': 8, 't_hh': 7.02, 'am': 'glass_ping', 'muc': -35, 'ly_do': 'Âm khoanh điểm'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 1.1333333333333333
KHUNG[1][2].hold_after = 1.2833333333333334
KHUNG[2][2].hold_after = 0.95
KHUNG[3][2].hold_after = 1.5
KHUNG[4][2].hold_after = 1.05
KHUNG[5][2].hold_after = 1.35
KHUNG[6][2].hold_after = 1.4333333333333333
KHUNG[7][2].hold_after = 1.2666666666666666
