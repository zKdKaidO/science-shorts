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
TEN = 'Có một màu đã có người nhìn thấy, sao mình không chiếu cho bạn xem được?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Màn hình điện thoại của bạn đẹp đến mấy, hôm nay mình cũng chịu. Mình không thể tô vào ô vuông này đúng cái màu mà năm người trong một thí nghiệm đã nhìn thấy.', 0.0, 10.316666666666666)], 2: [('Có người tả nó xanh như lông công, nhưng đậm đến mức màu xanh rực nhất đem ra so cũng có vẻ nhợt đi. Mình sẽ để trống ô này.', 0.0, 7.366666666666666)], 3: [('Bạn có thể bảo mình tăng độ rực lên hết cỡ. Mình thử kéo thanh chỉnh màu tới tận cùng rồi. Vấn đề lại nằm ở đoạn đường rất ngắn từ màn hình đến đáy mắt bạn. Thu nhỏ mình xuống thật bé, mình sẽ chỉ cho bạn ba nhóm tế bào hình nón đang đón ánh sáng tại đây. Mỗi nhóm nhạy nhất với một vùng bước sóng khác nhau.', 0.0, 19.983333333333334)], 4: [('Mình bật một nguồn sáng xanh lục. Nhóm nhạy với vùng giữa phản ứng mạnh. Nhưng bạn nhìn sang nhóm bên cạnh xem. Nó cũng phản ứng theo. Nếu vẽ độ nhạy của hai nhóm thành hai quả đồi, bạn sẽ thấy chúng chồng lên nhau cả một vùng rộng. Đổi sắc ánh sáng để chiều lòng nhóm này thường lại làm thay đổi tín hiệu ở nhóm kia.', 0.0, 20.316666666666666)], 5: [('Thông thường mắt mình chuyển tổ hợp những tín hiệu ấy lên não. Thế nếu có cách chỉ gọi riêng nhóm giữa, bỏ qua những tế bào thuộc nhóm khác đang chen ngay sát bên, ta sẽ thấy màu gì? Nhóm ở Berkeley đã chọn cách đi vòng qua hai quả đồi. Họ giữ màu của nguồn sáng và thay đổi chính xác nơi từng chấm sáng đáp xuống.', 0.0, 19.983333333333334)], 6: [('Đầu tiên phải lập bản đồ để biết từng tế bào nằm ở đâu và thuộc loại nào. Kể cả lúc bạn cố nhìn yên một chỗ, mắt vẫn có những cử động rất nhỏ. Hệ thống trong phòng nghiên cứu phải bám theo những cử động ấy, để các xung sáng cực nhỏ tới đúng những tế bào đã chọn. Năm người được thử đã nhìn thấy màu họ gọi là olo.', 0.0, 20.25)], 7: [('Đây là phép thử mình thích nhất. Vẫn nguồn sáng ấy, nhóm nghiên cứu cố ý làm điểm chiếu xê dịch một chút, cho nó rơi vào các tế bào ngẫu nhiên. Ngay lập tức màu đặc biệt biến mất. Điều những người tham gia nhìn thấy lúc này lại là màu xanh lục bình thường của nguồn sáng. Mình chẳng phải thay bóng đèn nào để đổi cả trải nghiệm màu.', 0.0, 21.183333333333334)], 8: [('Trở lại ô vuông đầu phim. Mỗi điểm ảnh của màn hình có thể đổi lượng ánh sáng đỏ, lục và lam nó phát ra. Nhưng nó đâu biết tế bào nào ở đáy mắt bạn đang thuộc nhóm giữa, càng không thể gửi đúng một chấm riêng cho từng tế bào ấy. Bạn vừa thấy cách tạo ra một màu mà chính màn hình này chịu thua.', 0.0, 18.283333333333335)]}
DAN_CHU = {1: [['tc', 'word', '97E8E4', 'Màn hình điện thoại|của bạn đẹp đến mấy,'], ['tc', 'word', '97E8E4', 'hôm nay mình cũng chịu.'], ['tc', 'word', '97E8E4', 'Mình không thể tô vào|ô vuông này đúng cái màu mà'], ['tc', 'word', '97E8E4', '*năm người|trong một thí'], ['tc', 'word', '97E8E4', 'nghiệm đã nhìn thấy.']], 2: [['bc', 'word', 'FFE5A0', 'Có người tả nó|xanh như lông công,'], ['bc', 'word', 'FFE5A0', 'nhưng đậm đến mức màu|xanh rực nhất đem ra'], ['bc', 'word', 'FFE5A0', 'so cũng có vẻ nhợt đi.'], ['bc', 'word', 'FFE5A0', 'Mình sẽ|*để trống'], ['bc', 'word', 'FFE5A0', 'ô này.']], 3: [['tc', 'word', '97E8E4', 'Bạn có thể bảo mình|tăng độ rực lên hết cỡ.'], ['tc', 'word', '97E8E4', 'Mình thử kéo thanh chỉnh|màu tới tận cùng rồi.'], ['tc', 'word', '97E8E4', 'Vấn đề lại nằm ở đoạn|đường rất ngắn từ màn'], ['tc', 'word', '97E8E4', 'hình đến đáy mắt bạn.'], ['tc', 'word', '97E8E4', 'Thu nhỏ mình xuống thật bé,|mình sẽ chỉ cho bạn'], ['tc', 'word', '97E8E4', '*ba nhóm|tế bào hình nón'], ['tc', 'word', '97E8E4', 'đang đón ánh sáng tại đây.'], ['tc', 'word', '97E8E4', 'Mỗi nhóm nhạy|nhất với một vùng'], ['tc', 'word', '97E8E4', 'bước sóng khác nhau.']], 4: [['bc', 'word', 'FFE5A0', 'Mình bật một nguồn|sáng xanh lục.'], ['bc', 'word', 'FFE5A0', 'Nhóm nhạy với vùng|giữa phản ứng mạnh.'], ['bc', 'word', 'FFE5A0', 'Nhưng bạn nhìn sang|nhóm bên cạnh xem.'], ['bc', 'word', 'FFE5A0', 'Nó cũng phản ứng theo.'], ['bc', 'word', 'FFE5A0', 'Nếu vẽ độ nhạy của hai|nhóm thành hai quả đồi,'], ['bc', 'word', 'FFE5A0', 'bạn sẽ thấy chúng|*chồng lên'], ['bc', 'word', 'FFE5A0', 'nhau cả một vùng rộng.'], ['bc', 'word', 'FFE5A0', 'Đổi sắc ánh sáng|để chiều lòng nhóm này'], ['bc', 'word', 'FFE5A0', 'thường lại làm thay đổi|tín hiệu ở nhóm kia.']], 5: [['tc', 'word', '97E8E4', 'Thông thường mắt|mình chuyển tổ hợp'], ['tc', 'word', '97E8E4', 'những tín hiệu ấy lên não.'], ['tc', 'word', '97E8E4', 'Thế nếu có cách chỉ gọi riêng|*nhóm giữa,'], ['tc', 'word', '97E8E4', 'bỏ qua những tế bào|thuộc nhóm khác'], ['tc', 'word', '97E8E4', 'đang chen ngay sát bên,|ta sẽ thấy màu gì?'], ['tc', 'word', '97E8E4', 'Nhóm ở Berkeley đã chọn cách|đi vòng qua hai quả đồi.'], ['tc', 'word', '97E8E4', 'Họ giữ màu của nguồn|sáng và thay đổi chính xác'], ['tc', 'word', '97E8E4', 'nơi từng chấm sáng đáp xuống.']], 6: [['bc', 'word', 'FFE5A0', 'Đầu tiên phải lập bản đồ|để biết từng tế bào nằm'], ['bc', 'word', 'FFE5A0', 'ở đâu và thuộc loại nào.'], ['bc', 'word', 'FFE5A0', 'Kể cả lúc bạn cố|nhìn yên một chỗ, mắt vẫn'], ['bc', 'word', 'FFE5A0', 'có những cử động rất nhỏ.'], ['bc', 'word', 'FFE5A0', 'Hệ thống trong phòng|nghiên cứu phải bám'], ['bc', 'word', 'FFE5A0', 'theo những cử động ấy,|để các xung sáng cực nhỏ'], ['bc', 'word', 'FFE5A0', 'tới đúng những tế bào đã chọn.'], ['bc', 'word', 'FFE5A0', 'Năm người được thử đã nhìn|thấy màu họ gọi là'], ['bc', 'word', 'FFE5A0', '*olo.']], 7: [['tc', 'word', '97E8E4', 'Đây là phép|thử mình thích nhất.'], ['tc', 'word', '97E8E4', 'Vẫn nguồn sáng ấy,|nhóm nghiên cứu cố ý làm'], ['tc', 'word', '97E8E4', 'điểm chiếu xê dịch một chút,|cho nó rơi vào các tế bào'], ['tc', 'word', '97E8E4', '*ngẫu nhiên.'], ['tc', 'word', '97E8E4', 'Ngay lập tức màu|đặc biệt biến mất.'], ['tc', 'word', '97E8E4', 'Điều những người tham|gia nhìn thấy lúc này'], ['tc', 'word', '97E8E4', 'lại là màu xanh lục|bình thường của nguồn sáng.'], ['tc', 'word', '97E8E4', 'Mình chẳng phải thay bóng đèn|nào để đổi cả trải nghiệm màu.']], 8: [['bc', 'word', 'FFE5A0', 'Trở lại ô vuông đầu phim.'], ['bc', 'word', 'FFE5A0', 'Mỗi điểm ảnh của màn hình|có thể đổi lượng ánh sáng đỏ,'], ['bc', 'word', 'FFE5A0', 'lục và lam nó phát ra.'], ['bc', 'word', 'FFE5A0', 'Nhưng nó đâu biết|tế bào nào ở đáy mắt'], ['bc', 'word', 'FFE5A0', 'bạn đang thuộc nhóm giữa,|càng không thể gửi'], ['bc', 'word', 'FFE5A0', 'đúng một chấm riêng|cho từng tế bào ấy.'], ['bc', 'word', 'FFE5A0', 'Bạn vừa thấy cách|tạo ra một màu'], ['bc', 'word', 'FFE5A0', 'mà chính màn hình này|*chịu thua.']]}
GIU_CUM = {1: ['ô vuông', 'không thể'], 2: ['lông công'], 3: ['hình nón', 'bước sóng', 'tế bào', 'ánh sáng', 'có thể'], 4: ['xanh lục', 'tín hiệu', 'ánh sáng'], 5: ['chấm sáng', 'tín hiệu', 'tế bào'], 6: ['cử động', 'tế bào'], 7: ['xanh lục', 'tế bào'], 8: ['điểm ảnh', 'tế bào', 'ánh sáng', 'không thể', 'có thể']}
CANH = [
    (1, 'Điện thoại viền bạc', khung1, 10.316666666666666, False, False),
    (2, 'Lông công xanh óng', khung2, 7.366666666666666, 0.18, False),
    (3, 'Thanh chỉnh màu', khung3, 19.983333333333334, 0.18, False),
    (4, 'Hai nón M và L', khung4, 20.316666666666666, 0.18, False),
    (5, 'Khảm nón', khung5, 19.983333333333334, 0.18, False),
    (6, 'Tấm bản đồ võng mạc', khung6, 20.25, 0.18, False),
    (7, 'Vị trí chiếu', khung7, 21.183333333333334, 0.18, False),
    (8, 'Ba vạch điểm ảnh', khung8, 18.283333333333335, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'bi_an', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 3, 't_hh': 4.78, 'am': 'swish', 'muc': -35, 'ly_do': 'Thanh trượt tới cuối dải màu.'}, {'khung': 4, 't_hh': 11.68, 'am': 'shimmer', 'muc': -36, 'ly_do': 'Hai đường nhạy chồng lên nhau.'}, {'khung': 6, 't_hh': 12.91, 'am': 'blip', 'muc': -35, 'ly_do': 'Định vị các điểm chiếu trên khảm nón.'}, {'khung': 8, 't_hh': 14.05, 'am': 'swish', 'muc': -35, 'ly_do': 'Lùi ra màn hình với ô vuông chưa tô.'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
