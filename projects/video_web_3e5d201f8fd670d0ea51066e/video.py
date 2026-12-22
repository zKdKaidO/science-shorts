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
TEN = 'Từ 10 vé thành 100 vé, cây bút nào đã thêm số 0?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Hội chợ ở trường sắp mở cửa. Cô giáo vừa đi lấy phần thưởng về thì phát hiện giải nhất trên tấm bảng đã tăng từ mười vé lên một trăm vé. Ai đó vẽ thêm một số không. Trên bàn còn hai cây bút đen. Bạn có thể tìm ra số không mới viết bằng cây nào không?', 0.0, 16.866666666666667)], 2: [('Cây của cô giáo có nắp xanh. Cây của lớp có nắp đỏ. Còn mực của cả hai đều đen. Nhìn dưới kính lúp, cả hai số không cũng đen như nhau. Nhưng trong ngăn bàn còn một xấp giấy lọc cà phê. Và đây là chỗ hai cây bút có thể để lộ bí mật.', 0.0, 15.233333333333333)], 3: [('Đây là câu đố dựng trên giấy mẫu nhé. Mình lấy một ít mực từ số không cuối cùng. Chấm nó ở giữa dải giấy lọc. Hai bên là mực mới lấy từ hai cây bút, thẳng hàng với nhau. Kẻ vạch xuất phát bằng bút chì. Nếu kẻ bằng một cây bút mực nữa, có khi lát sau mình phải điều tra luôn cả cái vạch.', 0.0, 18.7)], 4: [('Cho chân giấy chạm nước, để ba chấm nằm cao hơn mặt nước một chút. Nhìn kìa, nước tự len lên những khe rất nhỏ giữa các sợi giấy. Tới vạch xuất phát, nó kéo theo những chất màu tan được trong nước. Mình vừa nói những chất màu, vì để viết ra một nét đen, người ta có thể trộn nhiều màu khác nhau.', 0.0, 19.233333333333334)], 5: [('Hình dung cả nhóm cùng đi hội chợ. Có bạn cứ bám theo đoàn. Có bạn tới gian hàng nào cũng ghé lại một lúc. Mỗi chất màu cũng có lúc đi theo nước, có lúc bị giữ trên giấy. Chất nào nán lại lâu hơn sẽ đi được quãng ngắn hơn. Một chấm đen dần tách thành mấy vạch, cao thấp khác nhau.', 0.0, 18.633333333333333)], 6: [('Trong lượt thử này, bút nắp xanh cho một vạch vàng rất rõ. Nắp đỏ cho một vạch tím và một vạch xanh lam. Mẫu ở giữa cũng tím và xanh lam, lại đứng ngang hàng với bên nắp đỏ. Hình như có thể về báo cô rồi. Nhưng còn một chấm mực nữa đáng kiểm tra. Bạn biết chấm nào không?', 0.0, 18.433333333333334)], 7: [('Số không ban đầu, do chính cô giáo viết. Mình chạy lại trên cùng một tờ giấy mới, có cả hai bút làm mốc. Bất ngờ chưa? Nó cũng ra tím và xanh lam. Cô nhớ ra, lúc viết bảng cô đã mượn cây bút của lớp. Manh mối tưởng sắp chỉ được một người hóa ra chẳng loại được ai.', 0.0, 17.283333333333335)], 8: [('Phép thử vừa rồi gọi là sắc ký giấy. Kết quả khác nhau cho mình lý do gạt bớt một cây bút. Kết quả giống nhau chưa đủ để nhận đúng cây bút, càng chưa biết ai cầm nó. Riêng chuyện giải nhất, lần sau cô quyết định viết luôn bằng chữ. Mười vé.', 0.0, 16.533333333333335)]}
DAN_CHU = {1: [['tc', 'word', 'FFDE74', 'Hội chợ ở trường sắp mở cửa.'], ['tc', 'word', 'FFDE74', 'Cô giáo vừa đi|lấy phần thưởng về'], ['tc', 'word', 'FFDE74', 'thì phát hiện giải nhất|trên tấm bảng đã tăng từ'], ['tc', 'word', 'FFDE74', '*mười vé|lên một trăm vé.'], ['bc', 'word', 'FFDE74', 'Ai đó vẽ thêm một số không.'], ['bc', 'word', 'FFDE74', 'Trên bàn còn hai cây bút đen.'], ['bc', 'word', 'FFDE74', 'Bạn có thể tìm|ra số không mới'], ['bc', 'word', 'FFDE74', 'viết bằng cây nào không?']], 2: [['tc', 'word', 'FFDE74', 'Cây của cô giáo có nắp xanh.'], ['tc', 'word', 'FFDE74', 'Cây của lớp có nắp đỏ.'], ['tc', 'word', 'FFDE74', 'Còn mực của cả hai|*đều đen.'], ['tc', 'word', 'FFDE74', 'Nhìn dưới kính lúp, cả hai|số không cũng đen như nhau.'], ['bc', 'word', 'FFDE74', 'Nhưng trong ngăn bàn còn|một xấp giấy lọc cà phê.'], ['bc', 'word', 'FFDE74', 'Và đây là chỗ|hai cây bút có thể'], ['bc', 'word', 'FFDE74', 'để lộ bí mật.']], 3: [['tc', 'word', 'FFDE74', 'Đây là câu đố|dựng trên giấy mẫu nhé.'], ['tc', 'word', 'FFDE74', 'Mình lấy một ít mực|từ số không cuối cùng.'], ['tc', 'word', 'FFDE74', 'Chấm nó|*ở giữa'], ['tc', 'word', 'FFDE74', 'dải giấy lọc.'], ['tc', 'word', 'FFDE74', 'Hai bên là mực mới|lấy từ hai cây bút,'], ['bc', 'word', 'FFDE74', 'thẳng hàng với nhau.'], ['bc', 'word', 'FFDE74', 'Kẻ vạch xuất|phát bằng bút chì.'], ['bc', 'word', 'FFDE74', 'Nếu kẻ bằng một cây|bút mực nữa, có'], ['bc', 'word', 'FFDE74', 'khi lát sau mình phải|điều tra luôn cả cái vạch.']], 4: [['tc', 'word', 'FFDE74', 'Cho chân giấy chạm nước,|để ba chấm nằm cao'], ['tc', 'word', 'FFDE74', 'hơn mặt nước một chút.'], ['tc', 'word', 'FFDE74', 'Nhìn kìa, nước tự len|lên những khe rất nhỏ'], ['tc', 'word', 'FFDE74', 'giữa các sợi giấy.'], ['tc', 'word', 'FFDE74', 'Tới vạch xuất phát,|nó kéo theo những'], ['bc', 'word', 'FFDE74', '*chất màu|tan được trong nước.'], ['bc', 'word', 'FFDE74', 'Mình vừa nói những|*chất màu,'], ['bc', 'word', 'FFDE74', 'vì để viết ra một nét đen,|người ta có thể'], ['bc', 'word', 'FFDE74', 'trộn nhiều màu khác nhau.']], 5: [['tc', 'word', 'FFDE74', 'Hình dung cả nhóm|cùng đi hội chợ.'], ['tc', 'word', 'FFDE74', 'Có bạn cứ bám theo đoàn.'], ['tc', 'word', 'FFDE74', 'Có bạn tới gian hàng|nào cũng ghé lại một lúc.'], ['tc', 'word', 'FFDE74', 'Mỗi chất màu cũng có|lúc đi theo nước,'], ['bc', 'word', 'FFDE74', 'có lúc bị giữ trên giấy.'], ['bc', 'word', 'FFDE74', 'Chất nào nán lại lâu|hơn sẽ đi được'], ['bc', 'word', 'FFDE74', '*quãng ngắn hơn.'], ['bc', 'word', 'FFDE74', 'Một chấm đen dần|tách thành mấy vạch,'], ['bc', 'word', 'FFDE74', 'cao thấp khác nhau.']], 6: [['tc', 'word', 'FFDE74', 'Trong lượt thử này,|bút nắp xanh cho'], ['tc', 'word', 'FFDE74', 'một vạch vàng rất rõ.'], ['tc', 'word', 'FFDE74', 'Nắp đỏ cho một vạch|tím và một vạch xanh lam.'], ['tc', 'word', 'FFDE74', 'Mẫu ở giữa cũng|*tím và xanh lam,'], ['bc', 'word', 'FFDE74', 'lại đứng ngang hàng|với bên nắp đỏ.'], ['bc', 'word', 'FFDE74', 'Hình như có thể|về báo cô rồi.'], ['bc', 'word', 'FFDE74', 'Nhưng còn một chấm|mực nữa đáng kiểm tra.'], ['bc', 'word', 'FFDE74', 'Bạn biết chấm nào không?']], 7: [['tc', 'word', 'FFDE74', 'Số không ban đầu,|do chính cô giáo viết.'], ['tc', 'word', 'FFDE74', 'Mình chạy lại trên|cùng một tờ giấy mới,'], ['tc', 'word', 'FFDE74', 'có cả hai bút làm mốc.'], ['tc', 'word', 'FFDE74', 'Bất ngờ chưa?'], ['tc', 'word', 'FFDE74', 'Nó cũng ra tím và xanh lam.'], ['bc', 'word', 'FFDE74', 'Cô nhớ ra,|lúc viết bảng cô đã'], ['bc', 'word', 'FFDE74', '*mượn|cây bút của lớp.'], ['bc', 'word', 'FFDE74', 'Manh mối tưởng sắp|chỉ được một người hóa'], ['bc', 'word', 'FFDE74', 'ra chẳng loại được ai.']], 8: [['tc', 'word', 'FFDE74', 'Phép thử vừa rồi|gọi là sắc ký giấy.'], ['tc', 'word', 'FFDE74', 'Kết quả khác nhau cho mình|lý do gạt bớt một cây bút.'], ['tc', 'word', 'FFDE74', 'Kết quả giống nhau chưa đủ|để nhận đúng cây bút,'], ['bc', 'word', 'FFDE74', 'càng chưa biết ai cầm nó.'], ['bc', 'word', 'FFDE74', 'Riêng chuyện giải nhất,|lần sau cô quyết'], ['bc', 'word', 'FFDE74', 'định viết luôn bằng chữ.'], ['bc', 'word', 'FFDE74', '*Mười vé.']]}
GIU_CUM = {1: ['có thể'], 2: ['cà phê', 'có thể'], 3: [], 4: ['có thể'], 5: [], 6: ['có thể'], 7: [], 8: ['sắc ký', 'chưa đủ']}
CANH = [
    (1, 'Vé và bảng giải nhất mười vé', khung1, 16.866666666666667, False, False),
    (2, 'Hai bút có nắp khác màu', khung2, 15.233333333333333, 0.18, False),
    (3, 'Tờ giấy lọc có vạch chì', khung3, 18.7, 0.18, False),
    (4, 'Nước dưới chân ba chấm', khung4, 19.233333333333334, 0.18, False),
    (5, 'Hai chất màu cùng điểm xuất phát', khung5, 18.633333333333333, 0.18, False),
    (6, 'Vàng bên trái và hai màu bên phải', khung6, 18.433333333333334, 0.18, False),
    (7, 'Mẫu ban đầu thay vào giữa', khung7, 17.283333333333335, 0.18, False),
    (8, 'Tờ sắc ký ba cột', khung8, 16.533333333333335, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'bi_an', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 7.46, 'am': 'scribble', 'muc': -35, 'ly_do': 'Nét bút mới'}, {'khung': 2, 't_hh': 2.9, 'am': 'paper', 'muc': -35, 'ly_do': 'Lấy giấy'}, {'khung': 3, 't_hh': 4.6, 'am': 'pop', 'muc': -35, 'ly_do': 'Gõ bút'}, {'khung': 6, 't_hh': 6.6, 'am': 'ding', 'muc': -35, 'ly_do': 'Hai tiếng so khớp'}, {'khung': 7, 't_hh': 7.5, 'am': 'question', 'muc': -35, 'ly_do': 'Âm đảo ý'}, {'khung': 8, 't_hh': 3.16, 'am': 'scribble', 'muc': -35, 'ly_do': 'Tiếng viết kết'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 1.0166666666666666
KHUNG[1][2].hold_after = 0.8333333333333334
KHUNG[2][2].hold_after = 1.0
KHUNG[3][2].hold_after = 0.8166666666666667
KHUNG[4][2].hold_after = 0.8666666666666667
KHUNG[5][2].hold_after = 1.2333333333333334
KHUNG[6][2].hold_after = 1.0
KHUNG[7][2].hold_after = 1.2333333333333334
