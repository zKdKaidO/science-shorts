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
TEN = 'Thanh bên trong đã gãy, sao cả miếng nhựa vẫn kéo dài được?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Trong đoạn phim này có hai thời điểm mình muốn bạn bấm dừng. Lần thứ nhất, lúc bạn thấy một thanh nhựa gãy. Lần thứ hai, lúc miếng nhựa tách hẳn làm đôi.', 0.0, 10.15)], 2: [('Với một tấm nhựa cứng giòn, bạn có thể chẳng kịp bấm lần thứ hai. Còn với mẫu này, sau tiếng gãy mà mình tưởng tượng, hai đầu vẫn tiếp tục đi xa nhau.', 0.0, 9.416666666666666)], 3: [('Hãy lấy cùng một vật liệu làm ra hai món đồ nhỏ. Món đầu là một giàn những thanh thẳng bắt chéo nhau, trông như thành cầu bằng thép. Cầm kéo hai đầu, bạn thấy nó giữ hình rất giỏi. Nhưng khi một thanh bị gãy, phần việc nó đang gánh dồn sang những thanh bên cạnh, tạo cơ hội cho một đường nứt chạy tiếp qua cả giàn.', 0.0, 19.633333333333333)], 4: [('Món thứ hai vẫn làm từ đúng loại nhựa đó. Lần này mình cho những sợi mảnh cuộn lại như lò xo, luồn qua nhau thành một tấm lưới. Kéo nhẹ, các vòng có thể đổi hình và mở dài ra. Tấm lưới chịu đi theo tay mình một quãng xa, đổi lại nó quá mềm nếu công việc ban đầu là giữ cho hai đầu khỏi xê dịch.', 0.0, 18.4)], 5: [('Một nhóm ở Mỹ thử đặt hai món vào chung một chỗ. Họ dùng ánh sáng để in những cấu trúc rất nhỏ, cho các sợi cuộn uốn quanh từng thanh của bộ giàn cứng. Nhìn hai màu trên hình bạn dễ tưởng chỗ này là nhựa cứng, chỗ kia là cao su. Thực ra máy in cả hai mạng trong cùng một lượt bằng cùng một loại nhựa.', 0.0, 19.433333333333334)], 6: [('Giờ kéo lại, thật chậm. Khi còn nguyên, các thanh thẳng giúp mẫu chống lại lực kéo. Đến lúc một thanh gãy, chẳng có khoảng trống nào cho mảnh gãy tự do rơi đi. Xung quanh nó là cả đám sợi cuộn. Mảnh ấy bị kéo theo, vướng thêm vào những vòng nằm dọc đường. Bạn thử hình dung mình lôi một cái que gãy qua búi dây rối.', 0.0, 20.483333333333334)], 7: [('Càng vướng, các sợi càng phải trượt, cọ và kéo lẫn nhau. Muốn hai đầu mẫu rời thêm một đoạn, máy kéo phải tiếp tục làm việc. Năng lượng bị tiêu hao ở nhiều chỗ, còn đường nứt đầu tiên khó xé thẳng một mạch qua cả mẫu. Trong phép thử, có mẫu dài ra tới nhiều lần chiều dài ban đầu mà vẫn chưa đứt hẳn.', 0.0, 18.866666666666667)], 8: [('Nếu buông tay, đừng chờ mọi thanh nhựa đã gãy tự nối lại. Cái mình đang đo là phải tốn bao nhiêu công mới kéo rời được cả miếng. Trở về hai khung hình bạn đã đánh dấu, khoảng cách giữa lần gãy đầu và lần đứt cuối chính là phần thú vị. Có những mảnh đã gãy nhưng vẫn còn góp sức giữ hai nửa ở bên nhau.', 0.0, 19.533333333333335)]}
DAN_CHU = {1: [['tc', 'word', '97E8E4', 'Trong đoạn phim này|có hai thời điểm'], ['tc', 'word', '97E8E4', 'mình muốn bạn bấm dừng.'], ['tc', 'word', '97E8E4', 'Lần thứ nhất, lúc bạn|thấy một thanh nhựa gãy.'], ['tc', 'word', '97E8E4', 'Lần thứ hai,|lúc miếng nhựa tách hẳn'], ['tc', 'word', '97E8E4', '*làm đôi.']], 2: [['bc', 'word', 'FFE5A0', 'Với một tấm nhựa cứng giòn,|bạn có thể chẳng'], ['bc', 'word', 'FFE5A0', 'kịp bấm lần thứ hai.'], ['bc', 'word', 'FFE5A0', 'Còn với mẫu này,|sau tiếng gãy'], ['bc', 'word', 'FFE5A0', 'mà mình tưởng tượng,|hai đầu vẫn tiếp tục'], ['bc', 'word', 'FFE5A0', '*đi xa nhau.']], 3: [['tc', 'word', '97E8E4', 'Hãy lấy cùng một vật liệu|làm ra hai món đồ nhỏ.'], ['tc', 'word', '97E8E4', 'Món đầu là một giàn|những thanh thẳng bắt'], ['tc', 'word', '97E8E4', 'chéo nhau, trông như|thành cầu bằng thép.'], ['tc', 'word', '97E8E4', 'Cầm kéo hai đầu,|bạn thấy nó giữ hình rất giỏi.'], ['tc', 'word', '97E8E4', 'Nhưng khi một thanh bị gãy,|phần việc nó đang gánh dồn'], ['tc', 'word', '97E8E4', 'sang những thanh bên cạnh,|tạo cơ hội cho một'], ['tc', 'word', '97E8E4', '*đường nứt|chạy tiếp qua cả giàn.']], 4: [['bc', 'word', 'FFE5A0', 'Món thứ hai vẫn làm|từ đúng loại nhựa đó.'], ['bc', 'word', 'FFE5A0', 'Lần này mình cho những sợi|mảnh cuộn lại như lò xo,'], ['bc', 'word', 'FFE5A0', 'luồn qua nhau|thành một tấm lưới.'], ['bc', 'word', 'FFE5A0', 'Kéo nhẹ, các vòng có thể|đổi hình và mở dài ra.'], ['bc', 'word', 'FFE5A0', 'Tấm lưới chịu đi theo|tay mình một quãng xa,'], ['bc', 'word', 'FFE5A0', 'đổi lại nó|*quá mềm'], ['bc', 'word', 'FFE5A0', 'nếu công việc ban đầu là|giữ cho hai đầu khỏi xê dịch.']], 5: [['tc', 'word', '97E8E4', 'Một nhóm ở Mỹ thử đặt|hai món vào chung một chỗ.'], ['tc', 'word', '97E8E4', 'Họ dùng ánh sáng để in|những cấu trúc rất nhỏ,'], ['tc', 'word', '97E8E4', 'cho các sợi cuộn uốn quanh|từng thanh của bộ giàn cứng.'], ['tc', 'word', '97E8E4', 'Nhìn hai màu trên hình bạn|dễ tưởng chỗ này là nhựa cứng,'], ['tc', 'word', '97E8E4', 'chỗ kia là cao su.'], ['tc', 'word', '97E8E4', 'Thực ra máy in cả hai mạng|trong cùng một lượt bằng'], ['tc', 'word', '97E8E4', '*cùng một loại nhựa.']], 6: [['bc', 'word', 'FFE5A0', 'Giờ kéo lại, thật chậm.'], ['bc', 'word', 'FFE5A0', 'Khi còn nguyên,|các thanh thẳng giúp'], ['bc', 'word', 'FFE5A0', 'mẫu chống lại lực kéo.'], ['bc', 'word', 'FFE5A0', 'Đến lúc một thanh gãy,|chẳng có khoảng trống nào'], ['bc', 'word', 'FFE5A0', 'cho mảnh gãy tự do rơi đi.'], ['bc', 'word', 'FFE5A0', 'Xung quanh nó là|cả đám sợi cuộn.'], ['bc', 'word', 'FFE5A0', 'Mảnh ấy bị kéo theo,|*vướng thêm'], ['bc', 'word', 'FFE5A0', 'vào những vòng|nằm dọc đường.'], ['bc', 'word', 'FFE5A0', 'Bạn thử hình dung|mình lôi một cái que'], ['bc', 'word', 'FFE5A0', 'gãy qua búi dây rối.']], 7: [['tc', 'word', '97E8E4', 'Càng vướng,|các sợi càng phải trượt,'], ['tc', 'word', '97E8E4', 'cọ và kéo lẫn nhau.'], ['tc', 'word', '97E8E4', 'Muốn hai đầu mẫu|rời thêm một đoạn,'], ['tc', 'word', '97E8E4', 'máy kéo phải tiếp tục làm việc.'], ['tc', 'word', '97E8E4', 'Năng lượng bị tiêu|hao ở nhiều chỗ,'], ['tc', 'word', '97E8E4', 'còn đường nứt đầu tiên khó xé|thẳng một mạch qua cả mẫu.'], ['tc', 'word', '97E8E4', 'Trong phép thử,|có mẫu dài ra tới'], ['tc', 'word', '97E8E4', '*nhiều lần|chiều dài ban đầu'], ['tc', 'word', '97E8E4', 'mà vẫn chưa đứt hẳn.']], 8: [['bc', 'word', 'FFE5A0', 'Nếu buông tay,|đừng chờ mọi thanh nhựa'], ['bc', 'word', 'FFE5A0', 'đã gãy tự nối lại.'], ['bc', 'word', 'FFE5A0', 'Cái mình đang đo là|phải tốn bao nhiêu công'], ['bc', 'word', 'FFE5A0', 'mới kéo rời được cả miếng.'], ['bc', 'word', 'FFE5A0', 'Trở về hai khung|hình bạn đã đánh dấu,'], ['bc', 'word', 'FFE5A0', 'khoảng cách giữa lần|gãy đầu và lần'], ['bc', 'word', 'FFE5A0', '*đứt cuối|chính là phần thú vị.'], ['bc', 'word', 'FFE5A0', 'Có những mảnh đã gãy|nhưng vẫn còn góp sức'], ['bc', 'word', 'FFE5A0', 'giữ hai nửa ở bên nhau.']]}
GIU_CUM = {1: ['thanh nhựa'], 2: ['hai đầu', 'có thể'], 3: ['thanh thẳng'], 4: ['lò xo', 'loại nhựa', 'có thể'], 5: ['hai mạng', 'loại nhựa', 'ánh sáng'], 6: ['mảnh gãy'], 7: ['Năng lượng'], 8: ['gãy đầu', 'khoảng cách']}
CANH = [
    (1, 'Mẫu thử hai đầu kẹp', khung1, 10.15, False, False),
    (2, 'Nhựa giòn và mẫu kép', khung2, 9.416666666666666, 0.18, False),
    (3, 'Giàn dạng cầu', khung3, 19.633333333333333, 0.18, False),
    (4, 'Cuộn dẻo', khung4, 18.4, 0.18, False),
    (5, 'Vệt in hai mạng', khung5, 19.433333333333334, 0.18, False),
    (6, 'Mảnh mắc trong búi sợi', khung6, 20.483333333333334, 0.18, False),
    (7, 'Điểm cọ dọc mẫu', khung7, 18.866666666666667, 0.18, False),
    (8, 'So lại dấu trên hành trình', khung8, 19.533333333333335, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 2, 't_hh': 4.57, 'am': 'swish', 'muc': -35, 'ly_do': 'Chuyển từ mẫu giòn sang mạng kép, không gắn tiếng nứt.'}, {'khung': 5, 't_hh': 4.09, 'am': 'shimmer', 'muc': -36, 'ly_do': 'Ánh sáng vẽ đường in cùng hai cấu trúc.'}, {'khung': 8, 't_hh': 9.06, 'am': 'swish', 'muc': -35, 'ly_do': 'Lùi tới hai dấu mốc ban đầu.'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
