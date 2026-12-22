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
TEN = 'Giữa giọt cà phê dày nhất, sao cặn lại dồn ra mép?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Trước khi mình kể chuyện, bạn thử đoán xem giọt cà phê này khô xong sẽ để lại vết gì. Đây là chỗ dày nhất, ngay giữa giọt. Còn sát mép, mỏng đến mức gần như nhìn xuyên qua. Nếu có một cuộc thi nhặt cặn sau khi nước bay hết, bạn sẽ đặt cái thìa ở đâu?', 0.0, 15.716666666666667)], 2: [('Đây là kết quả. Một cái vòng. Phần mỏng nhất lại giữ nhiều cặn nhất. Để bắt quả tang ai đã chuyển cà phê từ giữa ra ngoài, ta cần theo dõi hai thứ rất nhỏ. Một hạt nâu đang lơ lửng trong nước, và một vết xước trên bàn, ngay dưới chân giọt.', 0.0, 15.15)], 3: [('Bạn thấy đỉnh giọt cứ thấp dần xuống chứ? Còn mép giọt, lạ thật, vẫn nằm đúng ở vết xước. Những chỗ gồ ghề nhỏ trên mặt bàn có thể giữ rìa giọt tại chỗ khá lâu. Cùng lúc, ở giọt nước bẹt như thế này, nước lại thường bay hơi mạnh nhất ở sát rìa.', 0.0, 15.483333333333333)], 4: [('Bây giờ mình che phần giữa đi. Chỉ còn một vành nước mỏng, vừa ít nước vừa mất nước nhanh. Sao nó còn ướt được lâu thế? Mở phần giữa ra, bạn sẽ thấy câu trả lời. Có một dòng nước chảy ra bù liên tục. Hạt nâu mình đánh dấu lúc nãy đang đi nhờ dòng ấy.', 0.0, 15.75)], 5: [('Nước tới mép, bay lên thành hơi. Hạt nâu tới mép, nằm lại. Cứ thế, cả một đoàn hạt nối đuôi nhau ra ngoài. Trên bàn cà phê, cái vòng này chỉ làm bạn tốn thêm một lần lau. Nhưng nếu bạn đang cố in một chấm mực thật đều, phần giữa nhạt thế này lại là chuyện đáng tiền.', 0.0, 17.0)], 6: [('Ở Đại học Pennsylvania, một nhóm nhà vật lý thử thay đúng một thứ rất lạ. Họ dùng những hạt nhỏ làm mẫu, ban đầu tròn như quả bóng. Rồi họ kéo một số hạt cho dài ra, giống quả bóng bầu dục. Cùng một loại vật liệu. Vậy mà giọt chứa hạt dài khô đi lại cho một vết đều hơn hẳn. Đổi hình dáng một hạt bé xíu, làm sao nó giữ được cả đám ở lại giữa dòng nước?', 0.0, 22.383333333333333)], 7: [('Các hạt dài làm mặt nước xung quanh gợn lên. Những biến dạng nhỏ ấy khiến chúng hút nhau, kết lại thành từng đám trên mặt giọt. Nước bên dưới vẫn có thể ra rìa, nhưng cả đám hạt bây giờ giống như những chiếc bè mắc vào nhau. Chúng chặn đường nhau trước khi kịp ra đến nơi.', 0.0, 17.116666666666667)], 8: [('Để kiểm tra, nhóm nghiên cứu thêm chất làm giảm sức căng bề mặt. Các hạt dài lại đi ra mép dễ dàng. Vậy là nếu lúc đầu bạn chọn đặt thìa ở giữa, bạn có lý do để đòi chơi lại. Lần này mình chỉ được cho bạn biết một thứ. Bạn muốn xem hình giọt nước, hay hình của hạt đang trôi trong giọt?', 0.0, 18.383333333333333)]}
DAN_CHU = {1: [['tc', 'word', 'FDD391', 'Trước khi mình kể chuyện,|bạn thử đoán xem giọt'], ['tc', 'word', 'FDD391', 'cà phê này khô xong|sẽ để lại vết gì.'], ['tc', 'word', 'FDD391', 'Đây là chỗ dày nhất,|*ngay giữa'], ['bc', 'word', 'FDD391', 'giọt.'], ['bc', 'word', 'FDD391', 'Còn sát mép, mỏng đến mức|gần như nhìn xuyên qua.'], ['bc', 'word', 'FDD391', 'Nếu có một cuộc thi nhặt|cặn sau khi nước bay hết,'], ['bc', 'word', 'FDD391', 'bạn sẽ đặt cái thìa ở đâu?']], 2: [['tc', 'word', 'FDD391', 'Đây là kết quả.'], ['tc', 'word', 'FDD391', 'Một cái vòng.'], ['tc', 'word', 'FDD391', 'Phần mỏng nhất lại giữ|*nhiều cặn'], ['tc', 'word', 'FDD391', 'nhất.'], ['tc', 'word', 'FDD391', 'Để bắt quả tang ai|đã chuyển cà phê từ giữa'], ['bc', 'word', 'FDD391', 'ra ngoài, ta cần theo|dõi hai thứ rất nhỏ.'], ['bc', 'word', 'FDD391', 'Một hạt nâu|đang lơ lửng trong nước,'], ['bc', 'word', 'FDD391', 'và một vết xước trên bàn,|ngay dưới chân giọt.']], 3: [['tc', 'word', 'FDD391', 'Bạn thấy đỉnh giọt|cứ thấp dần xuống chứ?'], ['tc', 'word', 'FDD391', 'Còn mép giọt, lạ thật,|vẫn nằm đúng ở vết xước.'], ['tc', 'word', 'FDD391', 'Những chỗ gồ ghề nhỏ|trên mặt bàn có thể giữ'], ['bc', 'word', 'FDD391', 'rìa giọt tại chỗ khá lâu.'], ['bc', 'word', 'FDD391', 'Cùng lúc, ở giọt|nước bẹt như thế này,'], ['bc', 'word', 'FDD391', 'nước lại thường bay|hơi mạnh nhất ở'], ['bc', 'word', 'FDD391', '*sát rìa.']], 4: [['tc', 'word', 'FDD391', 'Bây giờ mình che phần giữa đi.'], ['tc', 'word', 'FDD391', 'Chỉ còn một vành nước mỏng,|vừa ít nước'], ['tc', 'word', 'FDD391', 'vừa mất nước nhanh.'], ['tc', 'word', 'FDD391', 'Sao nó còn ướt được lâu thế?'], ['tc', 'word', 'FDD391', 'Mở phần giữa ra,|bạn sẽ thấy câu trả lời.'], ['bc', 'word', 'FDD391', 'Có một dòng nước|*chảy ra bù'], ['bc', 'word', 'FDD391', 'liên tục.'], ['bc', 'word', 'FDD391', 'Hạt nâu mình đánh dấu lúc|nãy đang đi nhờ dòng ấy.']], 5: [['tc', 'word', 'FDD391', 'Nước tới mép,|bay lên thành hơi.'], ['tc', 'word', 'FDD391', 'Hạt nâu tới mép, nằm lại.'], ['tc', 'word', 'FDD391', 'Cứ thế, cả một đoàn|hạt nối đuôi nhau ra ngoài.'], ['tc', 'word', 'FDD391', 'Trên bàn cà phê,|cái vòng này chỉ làm'], ['bc', 'word', 'FDD391', 'bạn tốn thêm một lần lau.'], ['bc', 'word', 'FDD391', 'Nhưng nếu bạn đang cố|in một chấm mực thật đều,'], ['bc', 'word', 'FDD391', 'phần giữa nhạt thế này|lại là chuyện đáng tiền.']], 6: [['tc', 'word', 'FDD391', 'Ở Đại học Pennsylvania,|một nhóm nhà vật lý thử'], ['tc', 'word', 'FDD391', 'thay đúng một thứ rất lạ.'], ['tc', 'word', 'FDD391', 'Họ dùng những hạt|nhỏ làm mẫu,'], ['tc', 'word', 'FDD391', 'ban đầu tròn như quả bóng.'], ['tc', 'word', 'FDD391', 'Rồi họ kéo một số hạt cho|*dài ra,'], ['bc', 'word', 'FDD391', 'giống quả bóng bầu dục.'], ['bc', 'word', 'FDD391', 'Cùng một loại vật liệu.'], ['bc', 'word', 'FDD391', 'Vậy mà giọt chứa hạt|dài khô đi lại cho'], ['bc', 'word', 'FDD391', 'một vết đều hơn hẳn.'], ['bc', 'word', 'FDD391', 'Đổi hình dáng một hạt bé xíu,|làm sao nó giữ được cả'], ['bc', 'word', 'FDD391', 'đám ở lại giữa dòng nước?']], 7: [['tc', 'word', 'FDD391', 'Các hạt dài làm mặt|nước xung quanh gợn lên.'], ['tc', 'word', 'FDD391', 'Những biến dạng nhỏ ấy|khiến chúng hút nhau,'], ['tc', 'word', 'FDD391', 'kết lại thành từng|đám trên mặt giọt.'], ['tc', 'word', 'FDD391', 'Nước bên dưới vẫn|có thể ra rìa,'], ['bc', 'word', 'FDD391', 'nhưng cả đám hạt|bây giờ giống như những'], ['bc', 'word', 'FDD391', '*chiếc bè|mắc vào nhau.'], ['bc', 'word', 'FDD391', 'Chúng chặn đường nhau trước|khi kịp ra đến nơi.']], 8: [['tc', 'word', 'FDD391', 'Để kiểm tra,|nhóm nghiên cứu thêm chất'], ['tc', 'word', 'FDD391', 'làm giảm sức căng bề mặt.'], ['tc', 'word', 'FDD391', 'Các hạt dài lại đi|ra mép dễ dàng.'], ['tc', 'word', 'FDD391', 'Vậy là nếu lúc đầu|bạn chọn đặt thìa ở giữa,'], ['tc', 'word', 'FDD391', 'bạn có lý do|để đòi chơi lại.'], ['bc', 'word', 'FDD391', 'Lần này mình chỉ|được cho bạn biết một thứ.'], ['bc', 'word', 'FDD391', 'Bạn muốn xem|hình giọt nước, hay'], ['bc', 'word', 'FDD391', '*hình của hạt|đang trôi trong giọt?']]}
GIU_CUM = {1: ['cà phê'], 2: ['cà phê'], 3: ['có thể'], 4: [], 5: ['cà phê'], 6: [], 7: ['có thể'], 8: ['bề mặt']}
CANH = [
    (1, 'Giọt cà phê cong nằm trên bàn', khung1, 15.716666666666667, False, False),
    (2, 'Nhìn thẳng mặt giọt', khung2, 15.15, 0.18, False),
    (3, 'Giọt có chân cố định trên vết xước', khung3, 15.483333333333333, 0.18, False),
    (4, 'Một rìa hẹp cạnh màn che', khung4, 15.75, 0.18, False),
    (5, 'Một hạt nâu gần đường bao', khung5, 17.0, 0.18, False),
    (6, 'Hai nhóm hạt tròn cùng màu', khung6, 22.383333333333333, 0.18, False),
    (7, 'Các hạt bầu dục trên mặt thoáng gợn', khung7, 17.116666666666667, 0.18, False),
    (8, 'Cụm hạt dài giữa vết tròn', khung8, 18.383333333333333, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'nhe_nhang', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 5.78, 'am': 'bubble', 'muc': -35, 'ly_do': 'Giọt nước đặt xuống'}, {'khung': 2, 't_hh': 1.1, 'am': 'ding', 'muc': -35, 'ly_do': 'Âm sáng khoanh vòng'}, {'khung': 4, 't_hh': 7.6, 'am': 'swish', 'muc': -35, 'ly_do': 'Tiếng mở'}, {'khung': 5, 't_hh': 3.54, 'am': 'pop', 'muc': -35, 'ly_do': 'Chạm nhẹ mép'}, {'khung': 7, 't_hh': 5.04, 'am': 'bubble', 'muc': -35, 'ly_do': 'Âm ghép nhẹ'}, {'khung': 8, 't_hh': 5.44, 'am': 'question', 'muc': -35, 'ly_do': 'Âm mở câu hỏi'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
