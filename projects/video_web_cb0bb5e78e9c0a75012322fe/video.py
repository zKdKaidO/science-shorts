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
TEN = 'Một giây có gì mà đồng hồ phải đếm đến 32.768?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Bảy giờ sáng, mình chỉnh hai chiếc đồng hồ trùng khít nhau. Một chiếc chuẩn. Chiếc kia có đúng một lỗi. Cứ mỗi giây, mảnh thạch anh bên trong rung thừa một nhịp. Bạn đoán bao lâu nữa thì hai chiếc đồng hồ lệch nhau trọn một giây? Một phút? Một giờ? Hay tới tận ngày mai?', 0.0, 18.1)], 2: [('Đếm thử nhé. Một giây trôi qua. Chiếc đồng hồ lỗi đã thừa một nhịp mà kim hai bên nhìn vẫn y như nhau. Vì tiếng tích ta nghe mỗi giây thực ra nằm ở tận cuối một dây chuyền đếm rất dài. Muốn biết một nhịp bị thừa đáng giá bao nhiêu, phải mở nắp đồng hồ đi ngược vào trong.', 0.0, 17.716666666666665)], 3: [('Bạn đã từng nghe một chiếc âm thoa rung sau khi được gõ chưa? Trong rất nhiều đồng hồ đeo tay cũng có một cái chạc bé xíu như vậy, làm bằng thạch anh. Có một điều tiện vô cùng. Dùng điện, ta làm nó biến dạng rất nhẹ. Và khi nó rung, ta lại lấy được tín hiệu điện. Nhờ thế mạch vừa giữ cho nó rung, vừa đếm được nhịp.', 0.0, 20.416666666666668)], 4: [('Người ta chọn một nhịp rung hết sức kỳ quặc. Ba mươi hai nghìn bảy trăm sáu mươi tám lần trong một giây. Nếu đang thiết kế đồng hồ, mình sẽ thích một con số tròn hơn, chẳng hạn ba mươi nghìn. Nhưng hãy thử ngồi vào chỗ của mạch đếm. Trước mắt nó chỉ có một công việc cực kỳ dễ.', 0.0, 18.416666666666668)], 5: [('Đây là tám nhịp. Cứ nhận đủ hai nhịp, bạn gõ xuống bàn một cái. Bạn gõ được bốn cái. Người ngồi cạnh cũng chơi đúng luật ấy, nghe hai cái mới gõ một cái. Người thứ ba chỉ còn phải gõ đúng một lần. Từ tám xuống một, chỉ cần ba người biết đếm đến hai.', 0.0, 16.8)], 6: [('Với ba mươi nghìn, cứ chia đôi mãi, một lúc bạn sẽ vướng số lẻ. Còn con số dài ngoằng lúc nãy, chia đôi đúng mười lăm lần thì vừa vặn còn một. Đến đây mạch mới báo cho bộ máy đẩy kim giây đi một nấc. Hóa ra con số khó đọc với mình lại quá tiện cho chiếc đồng hồ.', 0.0, 17.45)], 7: [('Quay lại chiếc đồng hồ lỗi. Mỗi giây thật, nó lãi đúng một nhịp. Muốn lãi nguyên một giây, nó phải gom đủ ba mươi hai nghìn bảy trăm sáu mươi tám nhịp thừa. Vậy ta cũng phải đợi đúng chừng ấy giây. Đổi ra là chín giờ, sáu phút, tám giây.', 0.0, 16.366666666666667)], 8: [('Thế là bốn giờ sáu phút tám giây chiều, chiếc chuẩn vừa chỉ sang giây thứ tám, chiếc kia đã tới giây thứ chín. Từ bữa sáng đến gần hết ngày làm việc, chiếc đồng hồ ấy sai liên tục, mỗi giây sai một lần. Đến tận lúc này, tất cả những lần sai mới gom đủ cho bạn nhìn thấy một nấc kim.', 0.0, 19.2)]}
DAN_CHU = {1: [['tc', 'word', 'FFD477', 'Bảy giờ sáng, mình chỉnh hai|chiếc đồng hồ trùng khít nhau.'], ['tc', 'word', 'FFD477', 'Một chiếc chuẩn.'], ['tc', 'word', 'FFD477', 'Chiếc kia có đúng một lỗi.'], ['tc', 'word', 'FFD477', 'Cứ mỗi giây, mảnh|thạch anh bên trong rung thừa'], ['tc', 'word', 'FFD477', '*một nhịp.'], ['bc', 'word', 'FFD477', 'Bạn đoán bao lâu nữa|thì hai chiếc đồng hồ'], ['bc', 'word', 'FFD477', 'lệch nhau trọn một giây?'], ['bc', 'word', 'FFD477', 'Một phút?'], ['bc', 'word', 'FFD477', 'Một giờ?'], ['bc', 'word', 'FFD477', 'Hay tới tận ngày mai?']], 2: [['tc', 'word', 'FFD477', 'Đếm thử nhé.'], ['tc', 'word', 'FFD477', 'Một giây trôi qua.'], ['tc', 'word', 'FFD477', 'Chiếc đồng hồ lỗi đã|*thừa một nhịp'], ['tc', 'word', 'FFD477', 'mà kim hai bên|nhìn vẫn y như nhau.'], ['tc', 'word', 'FFD477', 'Vì tiếng tích ta nghe|mỗi giây thực ra nằm'], ['bc', 'word', 'FFD477', 'ở tận cuối một dây|chuyền đếm rất dài.'], ['bc', 'word', 'FFD477', 'Muốn biết một nhịp bị|thừa đáng giá bao nhiêu,'], ['bc', 'word', 'FFD477', 'phải mở nắp đồng hồ|đi ngược vào trong.']], 3: [['tc', 'word', 'FFD477', 'Bạn đã từng nghe|một chiếc âm thoa rung sau'], ['tc', 'word', 'FFD477', 'khi được gõ chưa?'], ['tc', 'word', 'FFD477', 'Trong rất nhiều đồng hồ đeo|tay cũng có một cái chạc'], ['tc', 'word', 'FFD477', 'bé xíu như vậy, làm bằng|*thạch anh.'], ['bc', 'word', 'FFD477', 'Có một điều tiện vô cùng.'], ['bc', 'word', 'FFD477', 'Dùng điện, ta làm|nó biến dạng rất nhẹ.'], ['bc', 'word', 'FFD477', 'Và khi nó rung,|ta lại lấy được tín hiệu điện.'], ['bc', 'word', 'FFD477', 'Nhờ thế mạch vừa giữ cho|nó rung, vừa đếm được nhịp.']], 4: [['tc', 'word', 'FFD477', 'Người ta chọn một nhịp|rung hết sức kỳ quặc.|Ba mươi hai nghìn bảy'], ['tc', 'word', 'FFD477', 'trăm sáu mươi tám lần trong'], ['tc', 'word', 'FFD477', '*một giây.'], ['tc', 'word', 'FFD477', 'Nếu đang thiết kế đồng hồ,|mình sẽ thích'], ['bc', 'word', 'FFD477', 'một con số tròn hơn,|chẳng hạn ba mươi nghìn.'], ['bc', 'word', 'FFD477', 'Nhưng hãy thử ngồi|vào chỗ của mạch đếm.'], ['bc', 'word', 'FFD477', 'Trước mắt nó chỉ có|một công việc cực kỳ dễ.']], 5: [['tc', 'word', 'FFD477', 'Đây là|*tám nhịp.'], ['tc', 'word', 'FFD477', 'Cứ nhận đủ hai nhịp,|bạn gõ xuống bàn một cái.'], ['tc', 'word', 'FFD477', 'Bạn gõ được bốn cái.'], ['tc', 'word', 'FFD477', 'Người ngồi cạnh cũng chơi|đúng luật ấy, nghe hai'], ['bc', 'word', 'FFD477', 'cái mới gõ một cái.'], ['bc', 'word', 'FFD477', 'Người thứ ba chỉ còn|phải gõ đúng một lần.'], ['bc', 'word', 'FFD477', 'Từ tám xuống một,|chỉ cần ba người'], ['bc', 'word', 'FFD477', 'biết đếm đến hai.']], 6: [['tc', 'word', 'FFD477', 'Với ba mươi nghìn,|cứ chia đôi mãi,'], ['tc', 'word', 'FFD477', 'một lúc bạn sẽ vướng|*số lẻ.'], ['tc', 'word', 'FFD477', 'Còn con số dài ngoằng lúc nãy,|chia đôi đúng mười lăm lần'], ['tc', 'word', 'FFD477', 'thì vừa vặn còn một.'], ['bc', 'word', 'FFD477', 'Đến đây mạch mới|báo cho bộ máy đẩy'], ['bc', 'word', 'FFD477', 'kim giây đi một nấc.'], ['bc', 'word', 'FFD477', 'Hóa ra con số khó|đọc với mình lại quá'], ['bc', 'word', 'FFD477', 'tiện cho chiếc đồng hồ.']], 7: [['tc', 'word', 'FFD477', 'Quay lại chiếc đồng hồ lỗi.'], ['tc', 'word', 'FFD477', 'Mỗi giây thật,|nó lãi đúng một nhịp.'], ['tc', 'word', 'FFD477', 'Muốn lãi nguyên một giây,'], ['tc', 'word', 'FFD477', 'nó phải gom đủ ba mươi hai|nghìn bảy trăm sáu mươi tám|*nhịp thừa.'], ['bc', 'word', 'FFD477', 'Vậy ta cũng phải|đợi đúng chừng ấy giây.'], ['bc', 'word', 'FFD477', 'Đổi ra là chín giờ,|sáu phút, tám giây.']], 8: [['tc', 'word', 'FFD477', 'Thế là bốn giờ|sáu phút tám giây chiều,'], ['tc', 'word', 'FFD477', 'chiếc chuẩn vừa chỉ|sang giây thứ tám,'], ['tc', 'word', 'FFD477', 'chiếc kia đã tới giây thứ chín.'], ['tc', 'word', 'FFD477', 'Từ bữa sáng đến gần|hết ngày làm việc,'], ['bc', 'word', 'FFD477', 'chiếc đồng hồ ấy sai liên tục,|mỗi giây sai một lần.'], ['bc', 'word', 'FFD477', 'Đến tận lúc này,|tất cả những lần sai mới'], ['bc', 'word', 'FFD477', 'gom đủ cho bạn nhìn thấy|*một nấc kim.']]}
GIU_CUM = {1: ['đồng hồ', 'thạch anh'], 2: ['đồng hồ'], 3: ['tín hiệu', 'đồng hồ', 'thạch anh'], 4: ['đồng hồ'], 5: [], 6: ['đồng hồ'], 7: ['đồng hồ'], 8: ['đồng hồ']}
CANH = [
    (1, 'Hai đồng hồ cùng chỉ bảy giờ', khung1, 18.1, False, False),
    (2, 'Hai mặt số cùng một giây', khung2, 17.716666666666665, 0.18, False),
    (3, 'Âm thoa lớn cạnh chạc nhỏ', khung3, 20.416666666666668, 0.18, False),
    (4, 'Chạc thạch anh phát nhịp', khung4, 18.416666666666668, 0.18, False),
    (5, 'Tám bóng đèn sáng', khung5, 16.8, 0.18, False),
    (6, 'Hai nhánh từ 30000 và 32768', khung6, 17.45, 0.18, False),
    (7, 'Khay tích nhịp dư', khung7, 16.366666666666667, 0.18, False),
    (8, 'Hai kim cùng hướng ở đầu cảnh', khung8, 19.2, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'bi_an', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 8.46, 'am': 'pop', 'muc': -35, 'ly_do': 'Nhịp đầu'}, {'khung': 2, 't_hh': 14.9, 'am': 'card_flip', 'muc': -35, 'ly_do': 'Tiếng mở nắp'}, {'khung': 3, 't_hh': 11.88, 'am': 'glass_ping', 'muc': -35, 'ly_do': 'Âm rung ngắn'}, {'khung': 5, 't_hh': 4.94, 'am': 'pop', 'muc': -35, 'ly_do': 'Nhịp gõ'}, {'khung': 6, 't_hh': 6.44, 'am': 'ding', 'muc': -35, 'ly_do': 'Báo điểm cuối'}, {'khung': 8, 't_hh': 6.24, 'am': 'pop', 'muc': -35, 'ly_do': 'Nhấn nấc cuối'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 1.3
KHUNG[1][2].hold_after = 0.7833333333333333
KHUNG[2][2].hold_after = 0.8833333333333333
KHUNG[3][2].hold_after = 1.1666666666666667
KHUNG[4][2].hold_after = 1.0666666666666667
KHUNG[5][2].hold_after = 1.55
KHUNG[6][2].hold_after = 1.2666666666666666
KHUNG[7][2].hold_after = 1.2333333333333334
