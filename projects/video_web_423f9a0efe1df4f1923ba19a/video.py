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
TEN = 'Ngày xưa đi thuyền mất cả giờ, sao bây giờ chỉ mất ba phút?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Có hai bến đò gần đến mức từ bến này người ta có thể vẫy tay chào người đứng bến kia. Vậy mà chiếc thuyền máy phải chạy đúng một giờ mới tới. Nhiều năm sau, vẫn hai cái bến ấy, một chiếc thuyền đi cùng tốc độ chỉ cần ba phút. Chẳng ai đào kênh. Ai đã rút ngắn đường?', 0.0, 17.183333333333334)], 2: [('Cho bạn xem tấm bản đồ cũ của câu đố này. Hai bến chỉ cách nhau ba trăm mét, nhưng chắn giữa chúng có một doi đất. Muốn đi đường thủy, chiếc thuyền phải ôm trọn một khúc sông hình móng ngựa dài tới sáu cây số. Mỗi giờ đi được sáu cây số so với bờ, nó mất đúng một giờ.', 0.0, 18.433333333333334)], 3: [('Bây giờ mình cất tấm bản đồ vẽ tay đi. Đây là một nơi có thật, sông Ucayali ở Peru. Từ năm một nghìn chín trăm tám mươi lăm đến năm hai nghìn không trăm hai mươi ba, vệ tinh Landsat đã nhiều lần nhìn xuống dòng sông này. Tua nhanh gần bốn thập kỷ, bạn sẽ thấy những khúc cua cứ như đang bò. Để kiểm tra có phải cả bức ảnh đang trượt hay không, thử ghim một điểm trên đất ở xa bờ. Cái ghim đứng yên, còn lòng sông cứ đổi chỗ.', 0.0, 28.4)], 4: [('Điều đáng xem nhất trong chuỗi ảnh ấy là đường ranh giữa nước với đất. Ở phía ngoài một vòng cua, dòng nước thường khoét dần vào bờ. Nếu năm nay bạn buộc thuyền vào một gốc cây ở đó, vài năm sau, chỗ bạn từng đứng có thể nằm hẳn giữa dòng.', 0.0, 16.1)], 5: [('Cùng lúc, phía trong vòng cua, cát dễ lắng xuống thành bãi. Một bên mất đất, một bên được bồi thêm. Khúc sông có thể vươn xa dần, kéo thành một cái vòng lớn. Hãy đo lại hai khoảng cách đầu phim. Đường đi thuyền quanh vòng có thể dài thêm, trong khi quãng đi bộ cắt ngang cái cổ vòng lại ngắn dần.', 0.0, 19.05)], 6: [('Đến một đợt nước lớn, dòng chảy có thể khoét thông dải đất cuối cùng. Trở lại hai bến đò. Giờ ta đã có đường nước dài ba trăm mét. Với chiếc thuyền mỗi phút đi được một trăm mét như trước, vừa đủ ba phút là cập bến. Nhưng còn sáu cây số sông cũ thì sao?', 0.0, 16.8)], 7: [('Khi phần lớn nước chuyển qua lối tắt, dòng đi vòng có thể yếu hẳn. Bùn cát lắng dần ở những chỗ nối với dòng chính. Rồi có ngày, chiếc thuyền nằm trong vòng cũ muốn trở ra sông phải được kéo qua một bãi đất. Khúc sông đã thành hồ.', 0.0, 15.0)], 8: [('Lần tới, trên bản đồ mà thấy một cái hồ cong nằm bên dòng sông, thử lấy ngón tay nối hai đầu hồ vào bờ gần nhất. Có thể bạn vừa vẽ lại một con đường mà ngày nay chẳng thuyền nào còn đi được nữa.', 0.0, 13.266666666666667)]}
DAN_CHU = {1: [['tc', 'word', 'FFDD8A', 'Có hai bến đò gần|đến mức từ bến này'], ['tc', 'word', 'FFDD8A', 'người ta có thể vẫy|tay chào người đứng bến kia.'], ['tc', 'word', 'FFDD8A', 'Vậy mà chiếc thuyền máy phải|chạy đúng một giờ mới tới.'], ['tc', 'word', 'FFDD8A', 'Nhiều năm sau,|vẫn hai cái bến ấy,'], ['bc', 'word', 'FFDD8A', 'một chiếc thuyền đi|cùng tốc độ chỉ cần'], ['bc', 'word', 'FFDD8A', '*ba phút.'], ['bc', 'word', 'FFDD8A', 'Chẳng ai đào kênh.'], ['bc', 'word', 'FFDD8A', 'Ai đã rút ngắn đường?']], 2: [['tc', 'word', 'FFDD8A', 'Cho bạn xem tấm bản|đồ cũ của câu đố này.'], ['tc', 'word', 'FFDD8A', 'Hai bến chỉ cách|nhau ba trăm mét,'], ['tc', 'word', 'FFDD8A', 'nhưng chắn giữa chúng|có một doi đất.'], ['tc', 'word', 'FFDD8A', 'Muốn đi đường thủy,|chiếc thuyền phải ôm'], ['bc', 'word', 'FFDD8A', 'trọn một khúc sông|hình móng ngựa dài tới'], ['bc', 'word', 'FFDD8A', '*sáu cây số.'], ['bc', 'word', 'FFDD8A', 'Mỗi giờ đi được|*sáu cây số|so với bờ,'], ['bc', 'word', 'FFDD8A', 'nó mất đúng một giờ.']], 3: [['tc', 'word', 'FFDD8A', 'Bây giờ mình cất tấm|bản đồ vẽ tay đi.'], ['tc', 'word', 'FFDD8A', 'Đây là một nơi có thật,|sông Ucayali ở Peru.'], ['tc', 'word', 'FFDD8A', 'Từ năm một nghìn chín|trăm tám mươi lăm đến năm'], ['tc', 'word', 'FFDD8A', 'hai nghìn không trăm|hai mươi ba, vệ tinh'], ['tc', 'word', 'FFDD8A', '*Landsat|đã nhiều lần nhìn'], ['bc', 'word', 'FFDD8A', 'xuống dòng sông này.'], ['bc', 'word', 'FFDD8A', 'Tua nhanh gần bốn thập kỷ,|bạn sẽ thấy những khúc'], ['bc', 'word', 'FFDD8A', 'cua cứ như đang bò.'], ['bc', 'word', 'FFDD8A', 'Để kiểm tra có phải cả|bức ảnh đang trượt hay không,'], ['bc', 'word', 'FFDD8A', 'thử ghim một điểm|trên đất ở xa bờ.'], ['bc', 'word', 'FFDD8A', 'Cái ghim đứng yên,|còn lòng sông cứ đổi chỗ.']], 4: [['tc', 'word', 'FFDD8A', 'Điều đáng xem nhất trong|chuỗi ảnh ấy là đường'], ['tc', 'word', 'FFDD8A', 'ranh giữa nước với đất.'], ['tc', 'word', 'FFDD8A', 'Ở phía ngoài một vòng cua,|dòng nước thường khoét dần'], ['tc', 'word', 'FFDD8A', '*vào bờ.'], ['bc', 'word', 'FFDD8A', 'Nếu năm nay bạn buộc|thuyền vào một gốc cây'], ['bc', 'word', 'FFDD8A', 'ở đó, vài năm sau,|chỗ bạn từng đứng'], ['bc', 'word', 'FFDD8A', 'có thể nằm hẳn giữa dòng.']], 5: [['tc', 'word', 'FFDD8A', 'Cùng lúc, phía trong vòng cua,|cát dễ lắng xuống thành bãi.'], ['tc', 'word', 'FFDD8A', 'Một bên mất đất,|một bên được bồi thêm.'], ['tc', 'word', 'FFDD8A', 'Khúc sông có thể vươn xa dần,|kéo thành một cái vòng lớn.'], ['tc', 'word', 'FFDD8A', 'Hãy đo lại hai|khoảng cách đầu phim.'], ['bc', 'word', 'FFDD8A', 'Đường đi thuyền quanh|vòng có thể dài thêm,'], ['bc', 'word', 'FFDD8A', 'trong khi quãng đi bộ|cắt ngang cái cổ vòng lại'], ['bc', 'word', 'FFDD8A', '*ngắn dần.']], 6: [['tc', 'word', 'FFDD8A', 'Đến một đợt nước lớn,|dòng chảy có thể khoét'], ['tc', 'word', 'FFDD8A', 'thông dải đất cuối cùng.'], ['tc', 'word', 'FFDD8A', 'Trở lại hai bến đò.'], ['tc', 'word', 'FFDD8A', 'Giờ ta đã có đường nước dài|*ba trăm mét.'], ['bc', 'word', 'FFDD8A', 'Với chiếc thuyền mỗi phút đi|được một trăm mét như trước,'], ['bc', 'word', 'FFDD8A', 'vừa đủ ba phút là cập bến.'], ['bc', 'word', 'FFDD8A', 'Nhưng còn sáu cây|số sông cũ thì sao?']], 7: [['tc', 'word', 'FFDD8A', 'Khi phần lớn nước|chuyển qua lối tắt,'], ['tc', 'word', 'FFDD8A', 'dòng đi vòng có thể yếu hẳn.'], ['tc', 'word', 'FFDD8A', 'Bùn cát lắng dần ở những chỗ|nối với dòng chính.'], ['tc', 'word', 'FFDD8A', 'Rồi có ngày,|chiếc thuyền nằm trong vòng'], ['bc', 'word', 'FFDD8A', 'cũ muốn trở ra sông phải|được kéo qua một bãi đất.'], ['bc', 'word', 'FFDD8A', 'Khúc sông đã|*thành hồ.']], 8: [['tc', 'word', 'FFDD8A', 'Lần tới, trên bản đồ|mà thấy một cái'], ['tc', 'word', 'FFDD8A', '*hồ cong|nằm bên dòng sông,'], ['tc', 'word', 'FFDD8A', 'thử lấy ngón tay nối hai|đầu hồ vào bờ gần nhất.'], ['bc', 'word', 'FFDD8A', 'Có thể bạn vừa vẽ|lại một con đường'], ['bc', 'word', 'FFDD8A', 'mà ngày nay chẳng thuyền|nào còn đi được nữa.']]}
GIU_CUM = {1: ['tốc độ', 'có thể'], 2: [], 3: ['vệ tinh'], 4: ['có thể'], 5: ['khoảng cách', 'có thể'], 6: ['có thể'], 7: ['có thể'], 8: ['có thể']}
CANH = [
    (1, 'Hai bến gần nhau', khung1, 17.183333333333334, False, False),
    (2, 'Bản đồ sông uốn hình móng ngựa', khung2, 18.433333333333334, 0.18, False),
    (3, 'Lòng sông Ucayali theo mốc ảnh vệ tinh', khung3, 28.4, 0.18, False),
    (4, 'Gốc cây ở rìa ngoài khúc uốn', khung4, 16.1, 0.18, False),
    (5, 'Bờ lồi mới có một vệt cát', khung5, 19.05, 0.18, False),
    (6, 'Dải đất mỏng còn giữa hai bến', khung6, 16.8, 0.18, False),
    (7, 'Hai cửa cũ còn nối với dòng mới', khung7, 15.0, 0.18, False),
    (8, 'Hồ và sông không còn ghim', khung8, 13.266666666666667, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'nhe_nhang', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 2, 't_hh': 6.44, 'am': 'ding', 'muc': -35, 'ly_do': 'Tách hai số đo'}, {'khung': 3, 't_hh': 13.46, 'am': 'swish', 'muc': -35, 'ly_do': 'Lướt năm'}, {'khung': 6, 't_hh': 2.22, 'am': 'bubble', 'muc': -35, 'ly_do': 'Nước tràn'}, {'khung': 8, 't_hh': 5.4, 'am': 'scribble', 'muc': -35, 'ly_do': 'Nét bút trên bản đồ'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 1.0166666666666666
KHUNG[1][2].hold_after = 1.4166666666666667
KHUNG[2][2].hold_after = 1.3666666666666667
KHUNG[3][2].hold_after = 0.8333333333333334
KHUNG[4][2].hold_after = 1.1166666666666667
KHUNG[5][2].hold_after = 1.0166666666666666
KHUNG[6][2].hold_after = 0.85
KHUNG[7][2].hold_after = 1.0166666666666666
