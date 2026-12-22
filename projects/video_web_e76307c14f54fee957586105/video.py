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
TEN = 'Hai tàu cách nhau một trăm năm mươi mét giữ một cái bóng nhỏ thế nào?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Mình đặt một đồng xu trước đèn bàn, phía sau có một tờ giấy trắng. Bạn nhìn vào giữa cái bóng. Giờ mình kéo tờ giấy ra xa, đồng xu vẫn đứng yên.', 0.0, 9.616666666666667)], 2: [('Viền mờ cứ rộng dần, còn phần tối nhất ở giữa lại nhỏ đi. Nếu cứ kéo tiếp, có lúc đồng xu vẫn chắn đèn mà trên giấy chẳng còn chỗ nào tối hẳn.', 0.0, 10.133333333333333)], 3: [('Đem trò này lên quỹ đạo, thay chiếc đèn bằng Mặt Trời, đồng xu bằng một cái đĩa rộng một mét tư. Tờ giấy lúc này là một chiếc kính quan sát bay cách cái đĩa khoảng một trăm năm mươi mét. Bạn thử đoán vùng tối hoàn toàn còn rộng bao nhiêu khi tới kính. Đủ che cả một chiếc bàn, hay vừa miệng một cái cốc?', 0.0, 19.733333333333334)], 4: [('Muốn tìm vùng tối ấy, bạn thử tưởng tượng mình là một chấm nhỏ trên tờ giấy, nhìn ngược về phía đèn. Đứng chính giữa, đồng xu che được cả mặt đèn. Dịch một chút sang bên phải, bạn bắt đầu thấy một lát sáng ló ra. Chỉ một lát thôi là chỗ bạn đứng đã ra khỏi vùng tối hoàn toàn, dù phần lớn chiếc đèn vẫn đang bị che.', 0.0, 21.25)], 5: [('Vẽ hai đường từ hai mép nguồn sáng lướt sát hai mép đĩa chắn. Khoảng tối giữa hai đường hẹp dần về phía sau. Với cặp tàu của Cơ quan Vũ trụ châu Âu, ở vị trí đặt kính, vùng tối ấy chỉ rộng khoảng tám xentimét. Bạn chọn cái cốc là gần đúng rồi đấy. Việc tiếp theo là giữ cho cái bóng đừng trượt khỏi kính.', 0.0, 20.85)], 6: [('Trên bàn, mình lấy băng dính cố định đèn và đồng xu là xong. Còn trên kia là hai con tàu bay riêng, chẳng có thanh nào dài một trăm năm mươi mét nối chúng lại. Chúng phải liên tục biết mình đang ở đâu so với nhau. Trong lúc bay đúng đội hình, cặp tàu đã giữ được vị trí tương đối chính xác tới cỡ một milimét.', 0.0, 20.15)], 7: [('Có đáng làm ngần ấy việc chỉ để lấy một cái bóng không? Mình cho bạn xem hình chiếc kính thu về. Phần đĩa sáng chói ở giữa đã bị chặn, còn quanh mép hiện ra những dải vật chất mảnh đang vươn ra xa. Đó là khí quyển ngoài của Mặt Trời. Bình thường ánh sáng từ phần giữa lấn át nó, giống như đèn pha rọi thẳng vào mắt mình.', 0.0, 21.216666666666665)], 8: [('Khi đứng trên mặt đất, muốn Mặt Trăng che vừa khít Mặt Trời cho mình xem cảnh ấy, ta phải đến đúng chỗ vào đúng ngày. Hai chiếc tàu kia đã mang theo vật che của riêng chúng. Và nếu bạn tò mò nhật thực mà chúng tạo ra có quét ngang thành phố nào dưới này không, hãy nhớ tới cái cốc. Toàn bộ chỗ ngồi đẹp nhất nằm ngay trước mặt kính.', 0.0, 20.966666666666665)]}
DAN_CHU = {1: [['tc', 'word', 'FFE3A4', 'Mình đặt một đồng xu|trước đèn bàn, phía sau'], ['tc', 'word', 'FFE3A4', 'có một tờ giấy trắng.'], ['tc', 'word', 'FFE3A4', 'Bạn nhìn vào giữa cái bóng.'], ['tc', 'word', 'FFE3A4', 'Giờ mình kéo|*tờ giấy'], ['tc', 'word', 'FFE3A4', 'ra xa, đồng xu vẫn đứng yên.']], 2: [['bc', 'word', 'FFE3A4', 'Viền mờ cứ rộng dần,|còn phần tối nhất ở giữa lại'], ['bc', 'word', 'FFE3A4', '*nhỏ đi.'], ['bc', 'word', 'FFE3A4', 'Nếu cứ kéo tiếp,|có lúc đồng xu vẫn'], ['bc', 'word', 'FFE3A4', 'chắn đèn mà trên giấy|chẳng còn chỗ nào tối hẳn.']], 3: [['tc', 'word', 'FFE3A4', 'Đem trò này lên quỹ đạo,|thay chiếc đèn bằng Mặt Trời,'], ['tc', 'word', 'FFE3A4', 'đồng xu bằng một cái|đĩa rộng một mét tư.'], ['tc', 'word', 'FFE3A4', 'Tờ giấy lúc này là|một chiếc kính quan sát'], ['tc', 'word', 'FFE3A4', 'bay cách cái đĩa khoảng|một trăm năm mươi mét.'], ['bc', 'word', 'FFE3A4', 'Bạn thử đoán vùng|tối hoàn toàn còn rộng'], ['bc', 'word', 'FFE3A4', 'bao nhiêu khi tới kính.'], ['bc', 'word', 'FFE3A4', 'Đủ che cả|một chiếc bàn, hay vừa'], ['bc', 'word', 'FFE3A4', '*miệng|một cái cốc?']], 4: [['bc', 'word', 'FFE3A4', 'Muốn tìm vùng tối ấy,|bạn thử tưởng tượng mình là'], ['bc', 'word', 'FFE3A4', 'một chấm nhỏ trên tờ giấy,|nhìn ngược về phía đèn.'], ['bc', 'word', 'FFE3A4', 'Đứng chính giữa, đồng xu|che được cả mặt đèn.'], ['bc', 'word', 'FFE3A4', 'Dịch một chút sang bên phải,|bạn bắt đầu thấy một'], ['bc', 'word', 'FFE3A4', '*lát sáng|ló ra.'], ['bc', 'word', 'FFE3A4', 'Chỉ một lát thôi là|chỗ bạn đứng đã ra'], ['bc', 'word', 'FFE3A4', 'khỏi vùng tối hoàn toàn,|dù phần lớn chiếc'], ['bc', 'word', 'FFE3A4', 'đèn vẫn đang bị che.']], 5: [['tc', 'word', 'FFE3A4', 'Vẽ hai đường từ hai|mép nguồn sáng lướt'], ['tc', 'word', 'FFE3A4', 'sát hai mép đĩa chắn.'], ['tc', 'word', 'FFE3A4', 'Khoảng tối giữa hai đường|hẹp dần về phía sau.'], ['tc', 'word', 'FFE3A4', 'Với cặp tàu của Cơ|quan Vũ trụ châu Âu,'], ['tc', 'word', 'FFE3A4', 'ở vị trí đặt kính,|vùng tối ấy chỉ'], ['bc', 'word', 'FFE3A4', 'rộng khoảng tám xentimét.'], ['bc', 'word', 'FFE3A4', 'Bạn chọn|*cái cốc'], ['bc', 'word', 'FFE3A4', 'là gần đúng rồi đấy.'], ['bc', 'word', 'FFE3A4', 'Việc tiếp theo là giữ cho|cái bóng đừng trượt khỏi kính.']], 6: [['bc', 'word', 'FFE3A4', 'Trên bàn, mình lấy|băng dính cố định đèn'], ['bc', 'word', 'FFE3A4', 'và đồng xu là xong.'], ['bc', 'word', 'FFE3A4', 'Còn trên kia là|hai con tàu bay riêng,'], ['bc', 'word', 'FFE3A4', 'chẳng có thanh nào|dài một trăm năm|mươi mét nối chúng lại.'], ['tc', 'word', 'FFE3A4', 'Chúng phải liên tục biết mình|đang ở đâu so với nhau.'], ['tc', 'word', 'FFE3A4', 'Trong lúc bay đúng đội hình,|cặp tàu đã giữ được vị'], ['tc', 'word', 'FFE3A4', 'trí tương đối chính xác tới cỡ|*một milimét.']], 7: [['tc', 'word', 'FFE3A4', 'Có đáng làm ngần ấy việc chỉ|để lấy một cái bóng không?'], ['tc', 'word', 'FFE3A4', 'Mình cho bạn xem|hình chiếc kính thu về.'], ['tc', 'word', 'FFE3A4', 'Phần đĩa sáng chói|ở giữa đã bị chặn,'], ['tc', 'word', 'FFE3A4', 'còn quanh mép hiện ra những|*dải vật chất'], ['tc', 'word', 'FFE3A4', 'mảnh đang vươn ra xa.'], ['tc', 'word', 'FFE3A4', 'Đó là khí quyển|ngoài của Mặt Trời.'], ['tc', 'word', 'FFE3A4', 'Bình thường ánh sáng|từ phần giữa lấn át nó,'], ['tc', 'word', 'FFE3A4', 'giống như đèn pha|rọi thẳng vào mắt mình.']], 8: [['tc', 'word', 'FFE3A4', 'Khi đứng trên mặt đất,|muốn Mặt Trăng che'], ['tc', 'word', 'FFE3A4', 'vừa khít Mặt Trời|cho mình xem cảnh ấy,'], ['tc', 'word', 'FFE3A4', 'ta phải đến đúng|chỗ vào đúng ngày.'], ['tc', 'word', 'FFE3A4', 'Hai chiếc tàu kia đã mang|theo vật che của riêng chúng.'], ['bc', 'word', 'FFE3A4', 'Và nếu bạn tò mò|nhật thực mà chúng tạo'], ['bc', 'word', 'FFE3A4', 'ra có quét ngang thành|phố nào dưới này không,'], ['bc', 'word', 'FFE3A4', 'hãy nhớ tới|*cái cốc.'], ['bc', 'word', 'FFE3A4', 'Toàn bộ chỗ ngồi đẹp|nhất nằm ngay trước mặt kính.']]}
GIU_CUM = {1: ['đồng xu', 'đèn bàn'], 2: ['Viền mờ'], 3: ['Mặt Trời', 'trăm năm mươi', 'quỹ đạo'], 4: ['đồng xu', 'vùng tối'], 5: ['mép đĩa', 'tám xentimét'], 6: ['băng dính', 'đội hình'], 7: ['khí quyển', 'Mặt Trời', 'ánh sáng'], 8: ['Mặt Trăng', 'nhật thực']}
CANH = [
    (1, 'Đèn bàn, đồng xu khía viền và giấy trắng.', khung1, 9.616666666666667, False, False),
    (2, 'Hai biên của bóng tròn trên giấy sợi.', khung2, 10.133333333333333, 0.18, False),
    (3, 'Hai vệ tinh bạc với cánh pin và vòng chắn.', khung3, 19.733333333333334, 0.18, False),
    (4, 'Đĩa xu tối ở tiền cảnh và đèn tròn phía sau.', khung4, 21.25, 0.18, False),
    (5, 'Cặp tia tiếp xúc đĩa tròn và miệng cốc.', khung5, 20.85, 0.18, False),
    (6, 'Chân đèn dán băng, rồi hai tàu bay tự do.', khung6, 20.15, 0.18, False),
    (7, 'Các sợi vành nhật hoa trên nền tối.', khung7, 21.216666666666665, 0.18, False),
    (8, 'Ảnh vành nhật hoa từ mặt đất, hai tàu và Trái Đất.', khung8, 20.966666666666665, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 1.71, 'am': 'tick', 'muc': -35, 'ly_do': 'Đặt đồng xu'}, {'khung': 1, 't_hh': 6.06, 'am': 'paper', 'muc': -35, 'ly_do': 'Kéo tờ giấy'}, {'khung': 2, 't_hh': 4.87, 'am': 'swish', 'muc': -35, 'ly_do': 'Lõi bóng co dần'}, {'khung': 3, 't_hh': 3.09, 'am': 'blip', 'muc': -35, 'ly_do': 'Đĩa xuất hiện'}, {'khung': 3, 't_hh': 9.56, 'am': 'tick', 'muc': -35, 'ly_do': 'Chốt khoảng cách'}, {'khung': 3, 't_hh': 17.92, 'am': 'glass_ping', 'muc': -35, 'ly_do': 'Miệng cốc trên bàn'}, {'khung': 4, 't_hh': 5.78, 'am': 'swish', 'muc': -35, 'ly_do': 'Về phía nguồn'}, {'khung': 4, 't_hh': 12.75, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Lộ mép đèn'}, {'khung': 5, 't_hh': 3.09, 'am': 'tick', 'muc': -35, 'ly_do': 'Mở tia thứ hai'}, {'khung': 5, 't_hh': 13.27, 'am': 'click', 'muc': -35, 'ly_do': 'Đọc đường kính'}, {'khung': 6, 't_hh': 1.94, 'am': 'paper', 'muc': -35, 'ly_do': 'Dán chân đèn'}, {'khung': 6, 't_hh': 10.01, 'am': 'blip', 'muc': -35, 'ly_do': 'Đo tương đối'}, {'khung': 6, 't_hh': 16.13, 'am': 'tick', 'muc': -35, 'ly_do': 'Chốt vị trí'}, {'khung': 7, 't_hh': 4.47, 'am': 'swish', 'muc': -35, 'ly_do': 'Ảnh vành nhật hoa'}, {'khung': 7, 't_hh': 15.26, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Sáng tràn ra'}, {'khung': 8, 't_hh': 6.07, 'am': 'swish', 'muc': -35, 'ly_do': 'Về cặp tàu'}, {'khung': 8, 't_hh': 17.55, 'am': 'tick', 'muc': -35, 'ly_do': 'Thước trước kính'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 0.85
KHUNG[1][2].hold_after = 1.1833333333333333
KHUNG[2][2].hold_after = 1.2333333333333334
KHUNG[3][2].hold_after = 1.1833333333333333
KHUNG[4][2].hold_after = 1.4166666666666667
KHUNG[5][2].hold_after = 1.1833333333333333
KHUNG[6][2].hold_after = 1.3166666666666667
KHUNG[7][2].hold_after = 1.2333333333333334
