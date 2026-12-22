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
TEN = 'Đứng trên Mặt Trăng, máy định vị bắt được tín hiệu từ đâu?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Giả sử bạn vừa đặt chân xuống Mặt Trăng. Máy định vị hiện tọa độ. Trên đầu chẳng có chùm vệ tinh dẫn đường quen thuộc như ở nhà.', 0.0, 8.516666666666667)], 2: [('Còn những vệ tinh vốn giúp bạn tìm đường đi ăn sáng thì đang bận quay quanh một chấm tròn xanh ở tít đằng xa. Tín hiệu nào tới được đây?', 0.0, 9.05)], 3: [('Mình sẽ bắt đầu ở ngay quán ăn sáng. Khi bạn mở bản đồ, chiếc máy trong tay không cần gọi lên trời để hỏi xem mình đang đứng trước số nhà bao nhiêu. Các vệ tinh liên tục phát những bản tin giúp máy biết vị trí của chúng và thời điểm tín hiệu rời đi. Chiếc máy của bạn chỉ cần nghe, rồi tự làm phép tính.', 0.0, 19.15)], 4: [('Tưởng tượng một vệ tinh báo tín hiệu của nó đã đi được một quãng đường mà mình biết chính xác. Lấy vệ tinh làm tâm, vẽ một quả cầu với bán kính bằng quãng ấy. Bạn có thể đứng ở bất kỳ đâu trên mặt cầu. Có thêm khoảng cách từ vệ tinh khác, hai mặt cầu cắt nhau. Chỗ bạn có thể đứng đã thu hẹp lại thành một vòng tròn.', 0.0, 20.016666666666666)], 5: [('Còn một chuyện rắc rối. Muốn đổi thời gian tín hiệu bay thành quãng đường, đồng hồ của bạn phải khớp với đồng hồ dùng để phát tin. Một sai lệch tí xíu cũng đáng kể vì sóng đi nhanh như ánh sáng. Thông thường, có tín hiệu từ ít nhất bốn vệ tinh cho phép máy tính cả vị trí trong không gian lẫn độ lệch của chính đồng hồ nó mang theo.', 0.0, 20.983333333333334)], 6: [('Giờ lùi máy quay ra tận Mặt Trăng. Các vệ tinh phát sóng về phía Trái Đất, nhưng đâu phải mọi đường truyền đều đâm trúng quả địa cầu. Có phần tín hiệu đi sượt qua mép, tiếp tục ra xa. Đến nơi ta đang đứng, tín hiệu đã rất yếu. Thêm nữa, nhìn từ đây, cả đám vệ tinh đều tập trung trong một vùng trời khá hẹp.', 0.0, 19.416666666666668)], 7: [('Tháng ba năm hai nghìn không trăm hai mươi lăm, trên một tàu vừa hạ xuống Mặt Trăng, máy thu thử nghiệm của Mỹ và Ý đã làm được việc ấy. Nó bắt và theo dõi tín hiệu của hai hệ thống định vị quanh Trái Đất, tính được vị trí ở cách hành tinh chúng ta khoảng ba trăm sáu mươi hai nghìn kilômét. Đây là thiết bị chuyên dụng cho chuyến thử.', 0.0, 20.983333333333334)], 8: [('Cả đoàn cùng bật máy thu thì sao? Các vệ tinh gần Trái Đất vẫn cứ phát đúng những bản tin chúng đang phát cho người dưới kia. Chúng chẳng cần biết có thêm ai đứng nghe. Thứ đã đưa vị trí của bạn lên màn hình, từ quán ăn sáng ra tận Mặt Trăng, vẫn là giờ gửi của những bản tin ấy.', 0.0, 18.133333333333333)]}
DAN_CHU = {1: [['tc', 'word', '9CF5F0', 'Giả sử bạn vừa đặt|chân xuống Mặt Trăng.'], ['tc', 'word', '9CF5F0', 'Máy định vị hiện|*tọa độ.'], ['tc', 'word', '9CF5F0', 'Trên đầu chẳng có|chùm vệ tinh dẫn đường'], ['tc', 'word', '9CF5F0', 'quen thuộc như ở nhà.']], 2: [['tc', 'word', 'FFE295', 'Còn những vệ tinh vốn giúp|bạn tìm đường đi ăn sáng'], ['tc', 'word', 'FFE295', 'thì đang bận quay quanh|một chấm tròn xanh ở'], ['tc', 'word', 'FFE295', '*tít đằng xa.'], ['tc', 'word', 'FFE295', 'Tín hiệu nào tới được đây?']], 3: [['tc', 'word', '9CF5F0', 'Mình sẽ bắt đầu|ở ngay quán ăn sáng.'], ['tc', 'word', '9CF5F0', 'Khi bạn mở bản đồ,|chiếc máy trong tay'], ['tc', 'word', '9CF5F0', 'không cần gọi lên trời|để hỏi xem mình đang đứng'], ['tc', 'word', '9CF5F0', 'trước số nhà bao nhiêu.'], ['tc', 'word', '9CF5F0', 'Các vệ tinh liên tục phát|những bản tin giúp máy biết'], ['tc', 'word', '9CF5F0', 'vị trí của chúng và thời|điểm tín hiệu rời đi.'], ['tc', 'word', '9CF5F0', 'Chiếc máy của bạn|*chỉ cần nghe,'], ['tc', 'word', '9CF5F0', 'rồi tự làm phép tính.']], 4: [['bc', 'word', 'FFE295', 'Tưởng tượng một vệ tinh|báo tín hiệu của nó'], ['bc', 'word', 'FFE295', 'đã đi được một quãng đường|mà mình biết chính xác.'], ['bc', 'word', 'FFE295', 'Lấy vệ tinh làm tâm,|vẽ một quả cầu'], ['bc', 'word', 'FFE295', 'với bán kính bằng quãng ấy.'], ['bc', 'word', 'FFE295', 'Bạn có thể đứng ở bất|kỳ đâu trên mặt cầu.'], ['bc', 'word', 'FFE295', 'Có thêm khoảng cách|từ vệ tinh khác,'], ['bc', 'word', 'FFE295', 'hai mặt cầu cắt nhau.'], ['bc', 'word', 'FFE295', 'Chỗ bạn có thể đứng|đã thu hẹp lại thành một'], ['bc', 'word', 'FFE295', '*vòng tròn.']], 5: [['tc', 'word', '9CF5F0', 'Còn một chuyện rắc rối.'], ['tc', 'word', '9CF5F0', 'Muốn đổi thời gian tín hiệu|bay thành quãng đường,'], ['tc', 'word', '9CF5F0', 'đồng hồ của bạn phải|khớp với đồng hồ dùng'], ['tc', 'word', '9CF5F0', 'để phát tin.'], ['tc', 'word', '9CF5F0', 'Một sai lệch tí xíu|cũng đáng kể vì sóng'], ['tc', 'word', '9CF5F0', 'đi nhanh như ánh sáng.'], ['tc', 'word', '9CF5F0', 'Thông thường, có tín hiệu từ|*ít nhất bốn'], ['tc', 'word', '9CF5F0', 'vệ tinh cho phép máy tính|cả vị trí trong không gian'], ['tc', 'word', '9CF5F0', 'lẫn độ lệch của chính|đồng hồ nó mang theo.']], 6: [['bc', 'word', 'FFE295', 'Giờ lùi máy quay|ra tận Mặt Trăng.'], ['bc', 'word', 'FFE295', 'Các vệ tinh phát|sóng về phía Trái Đất,'], ['bc', 'word', 'FFE295', 'nhưng đâu phải mọi|đường truyền đều đâm'], ['bc', 'word', 'FFE295', 'trúng quả địa cầu.'], ['bc', 'word', 'FFE295', 'Có phần tín hiệu|đi sượt qua mép,'], ['bc', 'word', 'FFE295', 'tiếp tục ra xa.'], ['bc', 'word', 'FFE295', 'Đến nơi ta đang đứng,|tín hiệu đã'], ['bc', 'word', 'FFE295', '*rất yếu.'], ['bc', 'word', 'FFE295', 'Thêm nữa, nhìn từ đây,|cả đám vệ tinh đều tập trung'], ['bc', 'word', 'FFE295', 'trong một vùng trời khá hẹp.']], 7: [['tc', 'word', '9CF5F0', 'Tháng ba năm hai nghìn|không trăm|hai mươi lăm,'], ['tc', 'word', '9CF5F0', 'trên một tàu vừa hạ|xuống Mặt Trăng, máy thu'], ['tc', 'word', '9CF5F0', 'thử nghiệm của Mỹ và Ý|đã làm được việc ấy.'], ['tc', 'word', '9CF5F0', 'Nó bắt và theo dõi|tín hiệu của hai hệ thống'], ['tc', 'word', '9CF5F0', 'định vị quanh Trái Đất,|tính được vị trí'], ['tc', 'word', '9CF5F0', 'ở cách hành tinh'], ['tc', 'word', '9CF5F0', 'chúng ta khoảng ba trăm|sáu mươi hai nghìn|kilômét.'], ['tc', 'word', '9CF5F0', 'Đây là thiết bị|*chuyên dụng'], ['tc', 'word', '9CF5F0', 'cho chuyến thử.']], 8: [['bc', 'word', 'FFE295', 'Cả đoàn cùng bật|máy thu thì sao?'], ['bc', 'word', 'FFE295', 'Các vệ tinh gần|Trái Đất vẫn cứ phát'], ['bc', 'word', 'FFE295', 'đúng những bản tin chúng|đang phát cho người dưới kia.'], ['bc', 'word', 'FFE295', 'Chúng chẳng cần biết|có thêm ai đứng nghe.'], ['bc', 'word', 'FFE295', 'Thứ đã đưa vị trí|của bạn lên màn hình,'], ['bc', 'word', 'FFE295', 'từ quán ăn sáng ra|tận Mặt Trăng, vẫn là'], ['bc', 'word', 'FFE295', '*giờ gửi|của những bản tin ấy.']]}
GIU_CUM = {1: ['Mặt Trăng', 'định vị', 'vệ tinh'], 2: ['vệ tinh', 'tín hiệu'], 3: ['bản đồ', 'vệ tinh', 'tín hiệu'], 4: ['bán kính', 'mặt cầu', 'tín hiệu', 'vệ tinh', 'khoảng cách', 'có thể'], 5: ['đồng hồ', 'vệ tinh', 'tín hiệu', 'ánh sáng', 'ít nhất'], 6: ['Trái Đất', 'Mặt Trăng', 'tín hiệu', 'vệ tinh'], 7: ['Mặt Trăng', 'hệ thống', 'tín hiệu', 'hành tinh'], 8: ['Trái Đất', 'Mặt Trăng', 'vệ tinh']}
CANH = [
    (1, 'Hộp thu trên mặt đất xám', khung1, 8.516666666666667, False, False),
    (2, 'Vệ tinh gần Trái Đất', khung2, 9.05, 0.18, False),
    (3, 'Quán ăn và bản tin', khung3, 19.15, 0.18, False),
    (4, 'Hai mặt cầu', khung4, 20.016666666666666, 0.18, False),
    (5, 'Bốn nguồn và đồng hồ', khung5, 20.983333333333334, 0.18, False),
    (6, 'Tia sóng đi qua rìa', khung6, 19.416666666666668, 0.18, False),
    (7, 'Máy thử LuGRE', khung7, 20.983333333333334, 0.18, False),
    (8, 'Ba máy thu', khung8, 18.133333333333333, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'khong_gian', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 3.54, 'am': 'blip', 'muc': -35, 'ly_do': 'Chấm trên máy thu vừa sáng.'}, {'khung': 4, 't_hh': 15.76, 'am': 'shimmer', 'muc': -36, 'ly_do': 'Giao tuyến của hai mặt cầu hiện rõ.'}, {'khung': 6, 't_hh': 9.64, 'am': 'swish', 'muc': -36, 'ly_do': 'Tín hiệu lướt qua sát mép hành tinh rồi đến Mặt Trăng.'}, {'khung': 7, 't_hh': 10.57, 'am': 'blip', 'muc': -36, 'ly_do': 'Đèn bộ thu nhận hai nhóm tín hiệu.'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
