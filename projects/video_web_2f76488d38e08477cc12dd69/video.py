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
TEN = 'Băng trôi giữa biển, sao nước tan lại đọng thành hồ trên lưng nó?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Có một cái hồ nằm giữa biển. Mình còn có thể chỉ cho bạn thấy đường bờ màu trắng chạy quanh hồ. Nếu bạn đoán đây là một hòn đảo có hồ nước ngọt ở giữa, có một chi tiết hơi khó giải thích.', 0.0, 12.166666666666666)], 2: [('Tìm đúng tọa độ ấy trên một bức ảnh chụp cách đó khá lâu, có khi bạn chỉ thấy mặt biển. Cả cái hồ đã đi đâu?', 0.0, 7.083333333333333)], 3: [('Mình lùi máy ra xa. Đường bờ màu trắng hóa ra là mép của một tảng băng khổng lồ tách ra từ Nam Cực. Nó trôi đi, mang theo cả mặt trên rộng tới mức có thể chứa nhiều hồ nước cùng lúc. Cuối tháng mười hai năm hai nghìn không trăm hai mươi lăm, vệ tinh đã chụp được cảnh một phần mặt băng phủ đầy những vệt nước xanh.', 0.0, 19.1)], 4: [('Băng gặp ấm thì tan, chuyện ấy chẳng khó hiểu. Nhưng mặt biển ở ngay bên cạnh, lại nằm thấp hơn. Vì sao nước không chảy hết xuống đó? Mình đặt một cái khay phẳng lên bàn, rót vào giữa một ít nước. Chỉ cần mép khay hơi vểnh lên thôi là đã có thể giữ lại một lớp nước. Bạn tìm giúp mình cái mép vểnh ấy trên tảng băng nhé.', 0.0, 20.033333333333335)], 5: [('Trong bức ảnh một phi hành gia chụp hôm sau, dọc theo rìa có một đường trắng mảnh viền quanh vùng xanh. Người nghiên cứu băng đã gặp kiểu địa hình này. Khi mép tảng băng tan ở ngang đường nước biển, phần rìa của cả tấm băng có thể uốn lên. Vùng thấp nằm ngay phía trong lúc ấy giống như một cái hào chạy men theo bờ.', 0.0, 19.733333333333334)], 6: [('Bây giờ để ý những sọc dài xanh trắng gần như song song. Chúng có thể là dấu tích từ lúc khối băng còn thuộc một dòng sông băng, trượt qua nền đá ở Nam Cực. Những gờ và rãnh rất nhẹ còn lưu lại trên mặt đã chia đường cho nước tan. Chỗ thấp đọng nhiều nước hiện màu xanh, những dải cao bên cạnh còn trắng.', 0.0, 19.85)], 7: [('Vậy cái hồ này có thể ở mãi trên lưng tảng băng không? Nước nặng. Nếu chảy vào một vết nứt, cả cột nước ép vào hai thành, có thể làm khe mở thêm. Và nếu có một lối thông ra tận mép, nước đang nằm cao hơn mặt biển sẽ có đường đổ xuống. Một bức ảnh riêng lẻ chưa cho biết chính xác lúc nào việc ấy xảy ra.', 0.0, 19.483333333333334)], 8: [('Mình trả lại bức ảnh chụp sát mặt hồ. Giờ chỉ cần nhìn viền trắng mảnh chạy quanh, bạn đã hình dung được một cái khay lớn đến mức phải bay lên tận quỹ đạo mới nhìn rõ. Còn chuyện tại sao cái hồ không nằm yên trên bản đồ, hóa ra lâu nay ta vẫn quen nghĩ nước trôi qua bờ. Ở đây chính cái bờ cũng đang trôi.', 0.0, 19.083333333333332)]}
DAN_CHU = {1: [['tc', 'word', '9CF5F0', 'Có một cái hồ nằm giữa biển.'], ['tc', 'word', '9CF5F0', 'Mình còn có thể chỉ|cho bạn thấy đường bờ'], ['tc', 'word', '9CF5F0', '*màu trắng|chạy quanh hồ.'], ['tc', 'word', '9CF5F0', 'Nếu bạn đoán đây|là một hòn đảo có'], ['tc', 'word', '9CF5F0', 'hồ nước ngọt ở giữa,|có một chi tiết'], ['tc', 'word', '9CF5F0', 'hơi khó giải thích.']], 2: [['bc', 'word', 'FFE295', 'Tìm đúng tọa độ ấy|trên một bức ảnh chụp'], ['bc', 'word', 'FFE295', 'cách đó khá lâu, có|khi bạn chỉ thấy mặt biển.'], ['bc', 'word', 'FFE295', 'Cả cái hồ đã|*đi đâu?']], 3: [['tc', 'word', '9CF5F0', 'Mình lùi máy ra xa.'], ['tc', 'word', '9CF5F0', 'Đường bờ màu trắng hóa|ra là mép của một'], ['tc', 'word', '9CF5F0', '*tảng băng|khổng lồ tách ra từ Nam Cực.'], ['tc', 'word', '9CF5F0', 'Nó trôi đi,|mang theo cả mặt trên'], ['tc', 'word', '9CF5F0', 'rộng tới mức có thể|chứa nhiều hồ nước cùng lúc.'], ['tc', 'word', '9CF5F0', 'Cuối tháng mười hai năm hai|nghìn không trăm|hai mươi lăm,'], ['tc', 'word', '9CF5F0', 'vệ tinh đã chụp được cảnh|một phần mặt băng phủ'], ['tc', 'word', '9CF5F0', 'đầy những vệt nước xanh.']], 4: [['bc', 'word', 'FFE295', 'Băng gặp ấm thì tan,|chuyện ấy chẳng khó hiểu.'], ['bc', 'word', 'FFE295', 'Nhưng mặt biển ở ngay|bên cạnh, lại nằm thấp hơn.'], ['bc', 'word', 'FFE295', 'Vì sao nước|không chảy hết xuống đó?'], ['bc', 'word', 'FFE295', 'Mình đặt một cái|khay phẳng lên bàn,'], ['bc', 'word', 'FFE295', 'rót vào giữa một ít nước.'], ['bc', 'word', 'FFE295', 'Chỉ cần mép khay hơi|*vểnh lên'], ['bc', 'word', 'FFE295', 'thôi là đã có thể|giữ lại một lớp nước.'], ['bc', 'word', 'FFE295', 'Bạn tìm giúp mình cái mép|vểnh ấy trên tảng băng nhé.']], 5: [['tc', 'word', '9CF5F0', 'Trong bức ảnh một phi|hành gia chụp hôm sau,'], ['tc', 'word', '9CF5F0', 'dọc theo rìa có|một đường trắng mảnh'], ['tc', 'word', '9CF5F0', 'viền quanh vùng xanh.'], ['tc', 'word', '9CF5F0', 'Người nghiên cứu băng|đã gặp kiểu địa hình này.'], ['tc', 'word', '9CF5F0', 'Khi mép tảng băng tan|ở ngang đường nước biển,'], ['tc', 'word', '9CF5F0', 'phần rìa của cả|tấm băng có thể'], ['tc', 'word', '9CF5F0', '*uốn lên.'], ['tc', 'word', '9CF5F0', 'Vùng thấp nằm ngay phía|trong lúc ấy giống như'], ['tc', 'word', '9CF5F0', 'một cái hào chạy men theo bờ.']], 6: [['bc', 'word', 'FFE295', 'Bây giờ để ý những sọc|dài xanh trắng gần như'], ['bc', 'word', 'FFE295', '*song song.'], ['bc', 'word', 'FFE295', 'Chúng có thể là dấu|tích từ lúc khối băng còn'], ['bc', 'word', 'FFE295', 'thuộc một dòng sông băng,|trượt qua nền đá ở Nam Cực.'], ['bc', 'word', 'FFE295', 'Những gờ và rãnh rất nhẹ|còn lưu lại trên mặt'], ['bc', 'word', 'FFE295', 'đã chia đường cho nước tan.'], ['bc', 'word', 'FFE295', 'Chỗ thấp đọng nhiều nước|hiện màu xanh, những dải'], ['bc', 'word', 'FFE295', 'cao bên cạnh còn trắng.']], 7: [['tc', 'word', '9CF5F0', 'Vậy cái hồ này|có thể ở mãi'], ['tc', 'word', '9CF5F0', 'trên lưng tảng băng không?'], ['tc', 'word', '9CF5F0', 'Nước nặng.'], ['tc', 'word', '9CF5F0', 'Nếu chảy vào một vết nứt,|cả cột nước ép vào hai thành,'], ['tc', 'word', '9CF5F0', 'có thể làm khe mở thêm.'], ['tc', 'word', '9CF5F0', 'Và|*nếu có'], ['tc', 'word', '9CF5F0', 'một lối thông ra tận mép,|nước đang nằm'], ['tc', 'word', '9CF5F0', 'cao hơn mặt biển|sẽ có đường đổ xuống.'], ['tc', 'word', '9CF5F0', 'Một bức ảnh riêng lẻ|chưa cho biết chính xác'], ['tc', 'word', '9CF5F0', 'lúc nào việc ấy xảy ra.']], 8: [['tc', 'word', 'FFE295', 'Mình trả lại bức|ảnh chụp sát mặt hồ.'], ['tc', 'word', 'FFE295', 'Giờ chỉ cần nhìn|viền trắng mảnh chạy quanh,'], ['tc', 'word', 'FFE295', 'bạn đã hình dung|được một cái khay lớn'], ['tc', 'word', 'FFE295', 'đến mức phải bay lên|tận quỹ đạo mới nhìn rõ.'], ['tc', 'word', 'FFE295', 'Còn chuyện tại sao cái hồ|không nằm yên trên bản đồ,'], ['tc', 'word', 'FFE295', 'hóa ra lâu nay ta vẫn|quen nghĩ nước trôi qua bờ.'], ['tc', 'word', 'FFE295', 'Ở đây chính cái bờ cũng|*đang trôi.']]}
GIU_CUM = {1: ['đường bờ', 'hòn đảo', 'có thể'], 2: ['tọa độ'], 3: ['Nam Cực', 'vệ tinh', 'có thể'], 4: ['mặt biển', 'mép khay', 'có thể'], 5: ['đường trắng', 'đường nước', 'có thể'], 6: ['sông băng', 'đọng nhiều', 'có thể'], 7: ['vết nứt', 'mặt biển', 'có thể'], 8: ['bản đồ', 'viền trắng', 'quỹ đạo']}
CANH = [
    (1, 'Hồ xanh viền trắng', khung1, 12.166666666666666, False, False),
    (2, 'Mốc tọa độ', khung2, 7.083333333333333, 0.18, False),
    (3, 'Khối băng bàn', khung3, 19.1, 0.18, False),
    (4, 'Khay có viền', khung4, 20.033333333333335, 0.18, False),
    (5, 'Vành băng nâng', khung5, 19.733333333333334, 0.18, False),
    (6, 'Rãnh băng', khung6, 19.85, 0.18, False),
    (7, 'Cột nước trong khe', khung7, 19.483333333333334, 0.18, False),
    (8, 'Viền trắng trôi', khung8, 19.083333333333332, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 2, 't_hh': 2.14, 'am': 'swish', 'muc': -35, 'ly_do': 'Băng trượt khỏi dấu tọa độ.'}, {'khung': 4, 't_hh': 10.81, 'am': 'bubble', 'muc': -35, 'ly_do': 'Nước vừa rơi xuống mặt khay.'}, {'khung': 7, 't_hh': 12.49, 'am': 'bubble', 'muc': -36, 'ly_do': 'Dòng nước thoát ra mép khối băng.'}, {'khung': 8, 't_hh': 6, 'am': 'swish', 'muc': -36, 'ly_do': 'Lùi ra khỏi mép hồ.'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
