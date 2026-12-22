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
TEN = 'Cơn mưa nào cứ đến sáng lại tìm đường về nhà?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Bảy giờ tối, một đốm màu nở ra trên màn hình radar thời tiết ở Texas. Tín hiệu mạnh đến mức nếu chỉ nhìn bảng màu, bạn có thể đoán bên dưới đang có mưa rào. Sáng hôm sau, khoảng bảy giờ, thứ đã bay đi tối qua lại kéo về. Nó còn nhớ chính xác đường về nhà.', 0.0, 16.783333333333335)], 2: [('Đây là hai lượt quan sát được cơ quan khí tượng Mỹ giới thiệu, cách nhau một đêm tháng bảy năm hai nghìn không trăm hai mươi. Tạm thời mình giấu tên nơi này. Bạn thử làm người trực dự báo. Có hai cách tìm thủ phạm. Xem đốm ấy di chuyển thế nào, hoặc hỏi kỹ hơn chiếc máy vừa phát hiện ra nó.', 0.0, 18.966666666666665)], 3: [('Trước hết là chiếc máy. Radar phát ra một xung sóng vô tuyến. Gặp thứ gì trên đường, một phần năng lượng có thể tán trở lại phía máy thu. Máy biết tín hiệu trở về mạnh đến đâu. Nhưng trong gói tín hiệu ấy chẳng có dòng nào ghi sẵn rằng tôi vừa va phải một giọt mưa.', 0.0, 17.05)], 4: [('Hãy nghĩ đến tiếng vỗ tay phía sau một bức màn. Một người vỗ tay rất to và cả đám đông vỗ tay nhỏ có thể cho bạn cảm giác ồn như nhau. Ở đây cũng vậy. Rất nhiều vật thể nhỏ cùng hiện diện trong vùng radar đang nhìn tới có thể tạo ra một mảng màu đậm đến bất ngờ.', 0.0, 17.416666666666668)], 5: [('Có những radar còn gửi sóng với hai hướng dao động khác nhau rồi so tín hiệu trở về. Một vùng gồm nhiều giọt mưa khá giống nhau thường cho hai chuỗi tín hiệu biến đổi rất ăn khớp. Nếu thứ đang bay có đủ kiểu dáng, đổi tư thế liên tục, độ ăn khớp có thể giảm. Máy bắt đầu cho ta lý do nghi ngờ chữ mưa.', 0.0, 19.983333333333334)], 6: [('Nhưng muốn gọi đích danh thủ phạm, hãy xem lại bản đồ. Lúc đầu là một đốm nhỏ. Rồi nó nở thành vòng rộng dần, như có cả đám đông bay vòng quanh một điểm để lấy độ cao. Đặt vị trí tâm vòng lên bản đồ mặt đất. Bên dưới là cửa hang Bracken.', 0.0, 15.7)], 7: [('Đến chiều tối mùa hè, từ hang này, đàn dơi khổng lồ bay ra kiếm côn trùng. Chúng lượn vòng lấy độ cao rồi tỏa đi. Vì hang ở gần trạm radar và số dơi quá lớn, chính chuyến đi ăn tối ấy có thể tạo ra tín hiệu mạnh ngang một trận mưa rào. Đến gần sáng, chúng trở về hang.', 0.0, 17.483333333333334)], 8: [('Nếu chỉ đưa bạn một tấm ảnh, câu trả lời hợp lý là chưa biết. Nhưng ghép cả một đêm, thêm tấm bản đồ và giờ giấc sinh hoạt của đàn dơi, bạn đọc ra được hai chuyện trên cùng một chiếc máy. Lúc cả đàn đi ăn. Và lúc chúng về nhà đi ngủ.', 0.0, 15.466666666666667)]}
DAN_CHU = {1: [['tc', 'word', 'A2F5C8', 'Bảy giờ tối, một đốm|màu nở ra trên màn'], ['tc', 'word', 'A2F5C8', 'hình radar thời tiết ở Texas.'], ['tc', 'word', 'A2F5C8', 'Tín hiệu mạnh đến mức|nếu chỉ nhìn bảng màu,'], ['tc', 'word', 'A2F5C8', 'bạn có thể đoán bên|dưới đang có mưa rào.'], ['bc', 'word', 'A2F5C8', 'Sáng hôm sau, khoảng bảy giờ,|thứ đã bay đi'], ['bc', 'word', 'A2F5C8', 'tối qua lại kéo về.'], ['bc', 'word', 'A2F5C8', 'Nó còn nhớ chính xác đường|*về nhà.']], 2: [['tc', 'word', 'A2F5C8', 'Đây là hai lượt quan|sát được cơ quan khí'], ['tc', 'word', 'A2F5C8', 'tượng Mỹ giới thiệu, cách nhau|*một đêm'], ['tc', 'word', 'A2F5C8', 'tháng bảy năm hai|nghìn không trăm|hai mươi.'], ['bc', 'word', 'A2F5C8', 'Tạm thời mình giấu tên nơi này.'], ['bc', 'word', 'A2F5C8', 'Bạn thử làm người trực dự báo.'], ['bc', 'word', 'A2F5C8', 'Có hai cách tìm thủ phạm.'], ['bc', 'word', 'A2F5C8', 'Xem đốm ấy di chuyển thế nào,|hoặc hỏi kỹ hơn chiếc'], ['bc', 'word', 'A2F5C8', 'máy vừa phát hiện ra nó.']], 3: [['tc', 'word', 'A2F5C8', 'Trước hết là chiếc máy.'], ['tc', 'word', 'A2F5C8', 'Radar phát ra một xung|*sóng vô tuyến.'], ['tc', 'word', 'A2F5C8', 'Gặp thứ gì trên đường,|một phần năng lượng có thể'], ['tc', 'word', 'A2F5C8', 'tán trở lại phía máy thu.'], ['bc', 'word', 'A2F5C8', 'Máy biết tín hiệu|trở về mạnh đến đâu.'], ['bc', 'word', 'A2F5C8', 'Nhưng trong gói tín hiệu ấy|chẳng có dòng nào ghi'], ['bc', 'word', 'A2F5C8', 'sẵn rằng tôi vừa va|phải một giọt mưa.']], 4: [['tc', 'word', 'A2F5C8', 'Hãy nghĩ đến tiếng vỗ|tay phía sau một bức màn.'], ['tc', 'word', 'A2F5C8', 'Một người vỗ tay rất to|và cả đám đông vỗ'], ['tc', 'word', 'A2F5C8', 'tay nhỏ có thể cho|bạn cảm giác ồn như nhau.'], ['bc', 'word', 'A2F5C8', 'Ở đây cũng vậy.'], ['bc', 'word', 'A2F5C8', 'Rất nhiều vật thể nhỏ|cùng hiện diện trong'], ['bc', 'word', 'A2F5C8', 'vùng radar đang nhìn tới|có thể tạo ra một mảng'], ['bc', 'word', 'A2F5C8', 'màu đậm đến bất ngờ.']], 5: [['tc', 'word', 'A2F5C8', 'Có những radar còn|gửi sóng với hai'], ['tc', 'word', 'A2F5C8', 'hướng dao động khác nhau|rồi so tín hiệu trở về.'], ['tc', 'word', 'A2F5C8', 'Một vùng gồm nhiều giọt mưa|khá giống nhau thường cho hai'], ['tc', 'word', 'A2F5C8', 'chuỗi tín hiệu biến đổi rất|*ăn khớp.'], ['bc', 'word', 'A2F5C8', 'Nếu thứ đang bay|có đủ kiểu dáng,'], ['bc', 'word', 'A2F5C8', 'đổi tư thế liên tục, độ|*ăn khớp'], ['bc', 'word', 'A2F5C8', 'có thể giảm.'], ['bc', 'word', 'A2F5C8', 'Máy bắt đầu cho ta|lý do nghi ngờ chữ mưa.']], 6: [['tc', 'word', 'A2F5C8', 'Nhưng muốn gọi đích danh thủ|phạm, hãy xem lại bản đồ.'], ['tc', 'word', 'A2F5C8', 'Lúc đầu là một đốm nhỏ.'], ['tc', 'word', 'A2F5C8', 'Rồi nó nở thành vòng rộng dần,|như có cả đám đông'], ['tc', 'word', 'A2F5C8', 'bay vòng quanh một điểm|để lấy độ cao.'], ['bc', 'word', 'A2F5C8', 'Đặt vị trí tâm vòng|lên bản đồ mặt đất.'], ['bc', 'word', 'A2F5C8', 'Bên dưới là cửa|*hang Bracken.']], 7: [['tc', 'word', 'A2F5C8', 'Đến chiều tối mùa hè,|từ hang này,'], ['tc', 'word', 'A2F5C8', '*đàn dơi|khổng lồ bay'], ['tc', 'word', 'A2F5C8', 'ra kiếm côn trùng.'], ['tc', 'word', 'A2F5C8', 'Chúng lượn vòng lấy|độ cao rồi tỏa đi.'], ['bc', 'word', 'A2F5C8', 'Vì hang ở gần trạm|radar và số dơi quá lớn,'], ['bc', 'word', 'A2F5C8', 'chính chuyến đi ăn tối ấy|có thể tạo ra tín hiệu'], ['bc', 'word', 'A2F5C8', 'mạnh ngang một trận mưa rào.'], ['bc', 'word', 'A2F5C8', 'Đến gần sáng,|chúng trở về hang.']], 8: [['tc', 'word', 'A2F5C8', 'Nếu chỉ đưa bạn một tấm ảnh,|câu trả lời hợp'], ['tc', 'word', 'A2F5C8', 'lý là chưa biết.'], ['tc', 'word', 'A2F5C8', 'Nhưng ghép cả một đêm,|thêm tấm bản đồ và giờ'], ['tc', 'word', 'A2F5C8', 'giấc sinh hoạt của đàn dơi,|bạn đọc ra được hai chuyện'], ['bc', 'word', 'A2F5C8', 'trên cùng một chiếc máy.'], ['bc', 'word', 'A2F5C8', 'Lúc cả đàn đi ăn.'], ['bc', 'word', 'A2F5C8', 'Và lúc chúng|*về nhà'], ['bc', 'word', 'A2F5C8', 'đi ngủ.']]}
GIU_CUM = {1: ['tín hiệu', 'thời tiết', 'có thể'], 2: [], 3: ['tín hiệu', 'có thể'], 4: ['có thể'], 5: ['tín hiệu', 'dao động', 'có thể'], 6: ['độ cao'], 7: ['độ cao', 'tín hiệu', 'có thể'], 8: []}
CANH = [
    (1, 'Vòng lục lan trên nền radar tối', khung1, 16.783333333333335, False, False),
    (2, 'Hai mốc tối sáng tháng bảy', khung2, 18.966666666666665, 0.18, False),
    (3, 'Ăng ten gửi xung lên không', khung3, 17.05, 0.18, False),
    (4, 'Một vật phản hồi mạnh', khung4, 17.416666666666668, 0.18, False),
    (5, 'Hai đường biến đổi gần đồng dạng', khung5, 19.983333333333334, 0.18, False),
    (6, 'Đốm giữa nền bản đồ', khung6, 15.7, 0.18, False),
    (7, 'Cửa hang dưới trời chiều', khung7, 17.483333333333334, 0.18, False),
    (8, 'Vòng màu bao quanh tâm hang', khung8, 15.466666666666667, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'bi_an', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 9.2, 'am': 'sonar', 'muc': -35, 'ly_do': 'Tiếng quét dò'}, {'khung': 2, 't_hh': 3.26, 'am': 'pop', 'muc': -35, 'ly_do': 'Bấm mốc thời gian'}, {'khung': 3, 't_hh': 7.18, 'am': 'sonar', 'muc': -35, 'ly_do': 'Tiếng phản hồi'}, {'khung': 6, 't_hh': 5.64, 'am': 'reveal', 'muc': -35, 'ly_do': 'Âm lộ tâm vòng'}, {'khung': 7, 't_hh': 3.04, 'am': 'swish', 'muc': -35, 'ly_do': 'Vỗ cánh ngắn'}, {'khung': 8, 't_hh': 13.56, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Âm khép buổi sáng'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 1.1166666666666667
KHUNG[1][2].hold_after = 0.9166666666666666
KHUNG[2][2].hold_after = 0.8833333333333333
KHUNG[3][2].hold_after = 0.8166666666666667
KHUNG[4][2].hold_after = 1.0666666666666667
KHUNG[5][2].hold_after = 0.75
KHUNG[6][2].hold_after = 0.8833333333333333
KHUNG[7][2].hold_after = 1.25
