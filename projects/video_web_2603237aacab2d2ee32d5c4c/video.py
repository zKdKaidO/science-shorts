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
TEN = 'Tàu vừa rời bến đã gặp một bãi đá trôi từ đâu tới?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Bạn cột thuyền ở đây, sáng hôm sau ra bến định đi tiếp thì trước mặt đã kín đá. Điều lạ là hôm qua chỗ này vẫn toàn nước sâu.', 0.0, 8.2)], 2: [('Mình lấy một viên ở ngay giữa bãi, nhấc lên rồi buông tay. Viên đá nảy nhẹ, lắc lư theo sóng và trôi ra phía ngoài. Hóa ra cả bãi đá có thể rời bến trước cả chiếc thuyền.', 0.0, 11.133333333333333)], 3: [('Đầu tháng sáu năm hai nghìn không trăm hai mươi sáu, những dải đá nổi đã dạt tới nhiều đảo của Papua New Guinea. Từ trên vệ tinh nhìn xuống, có chỗ chúng tụ lại thành từng vệt kéo dài trên biển. Muốn tìm nơi xuất phát của số đá ấy, mình phải lùi về mấy tuần trước và đi ngược ra ngoài khơi.', 0.0, 18.05)], 4: [('Ở vùng biển ấy, vệ tinh đã phát hiện dấu hiệu của một đợt phun trào núi lửa dưới nước. Bạn có thể thấy vệt nước đổi màu và cột hơi bốc lên. Giờ thử hình dung trong phần đá nóng chảy đang dâng có khí hòa tan. Khi áp suất xung quanh giảm đi, khí có thể tách ra thành vô số bọt nhỏ, làm khối vật chất ấy phồng lên.', 0.0, 19.483333333333334)], 5: [('Nếu phần đá quanh các bọt ấy kịp đông cứng trước khi khí thoát hết, bạn sẽ có một thứ rất giống ruột bánh mì, chỉ khác là các vách ngăn bây giờ bằng đá. Nhìn cận cảnh một viên đá bọt, mấy cái lỗ bạn thấy ở mặt ngoài chỉ là một phần. Cả bên trong nó cũng chi chít những khoảng trống như thế.', 0.0, 18.383333333333333)], 6: [('Mình chọn thêm một viên đá đặc có cùng kích thước bên ngoài, đặt hai viên lên cân. Chúng chiếm gần bằng nhau chỗ trên bàn, nhưng viên có vô số lỗ chứa khí nhẹ hơn hẳn. Nếu tính cả phần khí mà viên đá giữ được, một số viên nhẹ hơn lượng nước có cùng thể tích. Đó là lúc bạn có thể thấy đá nổi trên mặt nước.', 0.0, 19.8)], 7: [('Mỗi viên như vậy đi theo sóng, gió và dòng chảy. Khi gặp nhau, rất nhiều viên có thể dồn thành bè. Có nơi quanh đảo Manus, cách vùng núi lửa khoảng một trăm hai mươi lăm cây số, đá còn làm nghẽn đường thủy. Có những bè ở các đợt phun khác từng trôi nhiều tháng trước khi chìm dần hoặc tan khỏi tầm nhìn vệ tinh.', 0.0, 19.866666666666667)], 8: [('Giờ để ý viên đá mình vừa thả lúc đầu. Nước có thể len vào một số lỗ và thay chỗ khí. Khi phần khí giữ lại ít dần, viên đá có thể nặng đến mức chìm xuống. Bạn vừa theo một mẩu đá từ dưới mặt biển đi lên, ghé vào bến thuyền, rồi có thể lại về đáy ở một nơi rất xa ngọn núi đã sinh ra nó.', 0.0, 18.15)]}
DAN_CHU = {1: [['tc', 'word', 'FFE4A2', 'Bạn cột thuyền ở đây,|sáng hôm sau ra bến định'], ['tc', 'word', 'FFE4A2', 'đi tiếp thì trước mặt đã|*kín đá.'], ['tc', 'word', 'FFE4A2', 'Điều lạ là hôm qua|chỗ này vẫn toàn nước sâu.']], 2: [['bc', 'word', '96F3EC', 'Mình lấy một viên|ở ngay giữa bãi,'], ['bc', 'word', '96F3EC', 'nhấc lên rồi buông tay.'], ['bc', 'word', '96F3EC', 'Viên đá nảy nhẹ,|lắc lư theo sóng và'], ['bc', 'word', '96F3EC', '*trôi ra|phía ngoài.'], ['bc', 'word', '96F3EC', 'Hóa ra cả bãi đá có thể|rời bến trước cả chiếc thuyền.']], 3: [['tc', 'word', 'FFE4A2', 'Đầu tháng sáu năm hai|nghìn không trăm|hai mươi sáu,'], ['tc', 'word', 'FFE4A2', 'những dải đá nổi|đã dạt tới nhiều'], ['tc', 'word', 'FFE4A2', 'đảo của Papua New Guinea.'], ['tc', 'word', 'FFE4A2', 'Từ trên vệ tinh nhìn xuống,|có chỗ chúng tụ lại thành từng'], ['tc', 'word', 'FFE4A2', '*vệt kéo dài|trên biển.'], ['tc', 'word', 'FFE4A2', 'Muốn tìm nơi xuất|phát của số đá ấy,'], ['tc', 'word', 'FFE4A2', 'mình phải lùi về mấy tuần trước|và đi ngược ra ngoài khơi.']], 4: [['bc', 'word', 'FFD491', 'Ở vùng biển ấy,|vệ tinh đã phát hiện'], ['bc', 'word', 'FFD491', 'dấu hiệu của một đợt|phun trào núi lửa dưới nước.'], ['bc', 'word', 'FFD491', 'Bạn có thể thấy vệt nước|đổi màu và cột hơi bốc lên.'], ['bc', 'word', 'FFD491', 'Giờ thử hình dung|trong phần đá nóng chảy'], ['bc', 'word', 'FFD491', 'đang dâng có khí hòa tan.'], ['bc', 'word', 'FFD491', 'Khi áp suất xung quanh|giảm đi, khí có thể'], ['bc', 'word', 'FFD491', 'tách ra thành vô số|*bọt nhỏ,'], ['bc', 'word', 'FFD491', 'làm khối vật chất ấy phồng lên.']], 5: [['tc', 'word', 'FFDE9F', 'Nếu phần đá quanh|các bọt ấy kịp đông'], ['tc', 'word', 'FFDE9F', 'cứng trước khi khí thoát hết,|bạn sẽ có một thứ'], ['tc', 'word', 'FFDE9F', 'rất giống ruột bánh mì,|chỉ khác là các vách'], ['tc', 'word', 'FFDE9F', 'ngăn bây giờ bằng đá.'], ['tc', 'word', 'FFDE9F', 'Nhìn cận cảnh một viên đá bọt,|mấy cái lỗ bạn thấy'], ['tc', 'word', 'FFDE9F', 'ở mặt ngoài chỉ là một phần.'], ['tc', 'word', 'FFDE9F', 'Cả bên trong nó|cũng chi chít những'], ['tc', 'word', 'FFDE9F', '*khoảng trống|như thế.']], 6: [['bc', 'word', '9EF6F1', 'Mình chọn thêm một viên|đá đặc có cùng'], ['bc', 'word', '9EF6F1', 'kích thước bên ngoài,|đặt hai viên lên cân.'], ['bc', 'word', '9EF6F1', 'Chúng chiếm gần bằng|nhau chỗ trên bàn,'], ['bc', 'word', '9EF6F1', 'nhưng viên có vô số|lỗ chứa khí nhẹ hơn hẳn.'], ['bc', 'word', '9EF6F1', 'Nếu tính cả phần khí|mà viên đá giữ được,'], ['bc', 'word', '9EF6F1', 'một số viên|*nhẹ hơn'], ['bc', 'word', '9EF6F1', 'lượng nước có cùng thể tích.'], ['bc', 'word', '9EF6F1', 'Đó là lúc bạn có thể|thấy đá nổi trên mặt nước.']], 7: [['tc', 'word', 'FFEBB0', 'Mỗi viên như vậy đi theo sóng,|gió và dòng chảy.'], ['tc', 'word', 'FFEBB0', 'Khi gặp nhau, rất nhiều|viên có thể dồn thành bè.'], ['tc', 'word', 'FFEBB0', 'Có nơi quanh đảo Manus,|cách vùng núi lửa khoảng'], ['tc', 'word', 'FFEBB0', 'một trăm hai mươi lăm cây số,|đá còn làm nghẽn đường thủy.'], ['tc', 'word', 'FFEBB0', 'Có những bè ở các đợt|phun khác từng trôi'], ['tc', 'word', 'FFEBB0', '*nhiều tháng|trước khi chìm dần hoặc'], ['tc', 'word', 'FFEBB0', 'tan khỏi tầm nhìn vệ tinh.']], 8: [['bc', 'word', 'A0ECEF', 'Giờ để ý viên đá|mình vừa thả lúc đầu.'], ['bc', 'word', 'A0ECEF', 'Nước có thể len vào|một số lỗ và thay chỗ khí.'], ['bc', 'word', 'A0ECEF', 'Khi phần khí giữ lại ít dần,|viên đá có thể nặng đến mức'], ['bc', 'word', 'A0ECEF', '*chìm xuống.'], ['bc', 'word', 'A0ECEF', 'Bạn vừa theo một mẩu đá|từ dưới mặt biển đi lên,'], ['bc', 'word', 'A0ECEF', 'ghé vào bến thuyền,|rồi có thể lại về'], ['bc', 'word', 'A0ECEF', 'đáy ở một nơi rất xa|ngọn núi đã sinh ra nó.']]}
GIU_CUM = {1: ['nước sâu'], 2: ['Viên đá', 'có thể'], 3: ['Papua New Guinea', 'vệ tinh'], 4: ['núi lửa', 'áp suất', 'vệ tinh', 'có thể'], 5: ['bánh mì', 'đá bọt'], 6: ['chứa khí', 'thể tích', 'có thể'], 7: ['dòng chảy', 'đảo Manus', 'vệ tinh', 'có thể'], 8: ['chỗ khí', 'mặt biển', 'có thể']}
CANH = [
    (1, 'Thuyền bên cầu tàu', khung1, 8.2, False, False),
    (2, 'Viên đá trên sóng', khung2, 11.133333333333333, 0.18, False),
    (3, 'Bè đá giữa các đảo', khung3, 18.05, 0.18, False),
    (4, 'Miệng núi lửa chìm', khung4, 19.483333333333334, 0.18, False),
    (5, 'Viên đá bọt cắt ngang', khung5, 18.383333333333333, 0.18, False),
    (6, 'Hai đĩa cân', khung6, 19.8, 0.18, False),
    (7, 'Bè trôi về bờ', khung7, 19.866666666666667, 0.18, False),
    (8, 'Cùng viên đá rỗ', khung8, 18.15, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 2, 't_hh': 3.76, 'am': 'bubble', 'muc': -35, 'ly_do': 'Viên rơi tạo bọt cạnh mặt nước.'}, {'khung': 4, 't_hh': 15.01, 'am': 'bubble', 'muc': -35, 'ly_do': 'Khí trong đá nóng phồng thành các túi bọt.'}, {'khung': 6, 't_hh': 5.97, 'am': 'thud', 'muc': -36, 'ly_do': 'Đĩa cân bên viên đặc xuống thấp chạm cữ.'}, {'khung': 8, 't_hh': 6.2, 'am': 'bubble', 'muc': -35, 'ly_do': 'Bọt khí cuối rò khỏi viên đá khi nước thấm.'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
