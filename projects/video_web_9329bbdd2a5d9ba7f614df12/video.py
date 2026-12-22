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
TEN = 'Con sông hẹp thế này, một phút có đổ đầy ba bể bơi?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Bạn đang đứng trên một chiếc cầu nhỏ. Mình bảo, trong một phút tới, lượng nước chảy qua dưới chân bạn đủ để đổ đầy ba bể bơi ở trường, mà vẫn còn dư. Bạn nhìn xuống. Con sông này còn hẹp hơn cả chiều dài bể. Có mỗi một phút, làm sao kiểm tra được mình có nói quá không?', 0.0, 17.9)], 2: [('Chốt kích thước trước nhé. Bể của trường dài hai mươi lăm mét, rộng mười mét và sâu đều hai mét. Nó cần năm trăm mét khối nước. Con sông trong câu đố cũng rộng mười mét. Ngay sáng hôm qua, khúc dưới cầu còn sâu đều một mét. Nước tiến trung bình mỗi giây một mét.', 0.0, 17.0)], 3: [('Hãy tưởng tượng mình có hai cánh cửa vô hình cắt ngang sông, cách nhau đúng một mét. Đóng hai cửa cùng lúc. Kẹp ở giữa là một khối nước rộng mười mét, cao một mét, dài một mét. Mười mét khối. Đó là lượng nước chảy qua trong một giây hôm qua. Sau một phút, vừa đầy một bể và dư chút ít.', 0.0, 19.433333333333334)], 4: [('Sáng nay nước sâu gấp đôi. Nếu chỉ lấy kết quả hôm qua nhân đôi, vẫn chưa tới ba bể. Nhưng bạn nhìn chiếc lá cạnh trụ cầu kìa. Vừa đếm xong một giây, nó đã trôi được hai mét. Lấy tốc độ ấy nhân lên thì lại ra gần năm bể. Tại sao hai cách tính lệch nhau dữ vậy?', 0.0, 16.783333333333335)], 5: [('Chiếc lá ở giữa sông đâu biết chuyện xảy ra sát bờ. Ta chia dòng thành ba phần. Đo được dải giữa rộng sáu mét, sâu hai mét, tốc độ trung bình đúng là hai mét mỗi giây. Riêng phần ấy mỗi giây đã đưa qua hai mươi bốn mét khối. Hai dải bên bờ thì chậm hơn nhiều.', 0.0, 17.783333333333335)], 6: [('Gộp hai dải chậm lại, chúng rộng bốn mét, vẫn sâu hai mét, nhưng nước chỉ tiến trung bình bảy mươi lăm phân mỗi giây. Tức là cả hai bên chỉ góp thêm sáu mét khối. Cộng với phần giữa thành ba mươi. Bạn còn nhớ bể bơi đầu phim chứa được bao nhiêu không?', 0.0, 16.85)], 7: [('Năm trăm mét khối. Cho đồng hồ chạy hết một phút nhé. Một nghìn tám trăm mét khối đã đi qua, đầy ba bể và còn đủ đổ thêm ba phần năm bể nữa. Vậy là mình thắng cược. Nhưng ở một trạm đo sông thật, chẳng lẽ cứ vài phút lại phải đo khắp mặt sông một lượt?', 0.0, 16.55)], 8: [('Người ta đo nhiều lần lúc nước thấp, nước cao, ghép mỗi vạch nước với lưu lượng khi ấy. Nhờ thế về sau chỉ cần đọc mực nước là có thể ước tính lưu lượng, cho tới khi lòng sông thay đổi đáng kể. Đằng sau một vạch sơn đơn giản trên trụ cầu là rất nhiều lần đi ngang cả dòng sông.', 0.0, 18.5)]}
DAN_CHU = {1: [['tc', 'word', 'FFE477', 'Bạn đang đứng trên|một chiếc cầu nhỏ.'], ['tc', 'word', 'FFE477', 'Mình bảo, trong|*một phút'], ['tc', 'word', 'FFE477', 'tới, lượng nước chảy qua|dưới chân bạn đủ để đổ'], ['tc', 'word', 'FFE477', 'đầy ba bể bơi ở trường,|mà vẫn còn dư.'], ['bc', 'word', 'FFE477', 'Bạn nhìn xuống.'], ['bc', 'word', 'FFE477', 'Con sông này còn hẹp|hơn cả chiều dài bể.'], ['bc', 'word', 'FFE477', 'Có mỗi|*một phút,'], ['bc', 'word', 'FFE477', 'làm sao kiểm tra|được mình có nói quá không?']], 2: [['tc', 'word', 'FFE477', 'Chốt kích thước trước nhé.'], ['tc', 'word', 'FFE477', 'Bể của trường dài|hai mươi lăm mét,'], ['tc', 'word', 'FFE477', 'rộng mười mét và sâu đều|*hai mét.'], ['tc', 'word', 'FFE477', 'Nó cần năm|trăm mét khối nước.'], ['bc', 'word', 'FFE477', 'Con sông trong câu|đố cũng rộng mười mét.'], ['bc', 'word', 'FFE477', 'Ngay sáng hôm qua,|khúc dưới cầu còn'], ['bc', 'word', 'FFE477', 'sâu đều một mét.'], ['bc', 'word', 'FFE477', 'Nước tiến trung bình|mỗi giây một mét.']], 3: [['tc', 'word', 'FFE477', 'Hãy tưởng tượng mình|có hai cánh cửa'], ['tc', 'word', 'FFE477', 'vô hình cắt ngang sông,|cách nhau đúng một mét.'], ['tc', 'word', 'FFE477', 'Đóng hai cửa cùng lúc.'], ['tc', 'word', 'FFE477', 'Kẹp ở giữa là|một khối nước rộng mười mét,'], ['bc', 'word', 'FFE477', 'cao một mét, dài một mét.'], ['bc', 'word', 'FFE477', '*Mười mét khối.'], ['bc', 'word', 'FFE477', 'Đó là lượng nước chảy|qua trong một giây hôm qua.'], ['bc', 'word', 'FFE477', 'Sau một phút, vừa đầy|một bể và dư chút ít.']], 4: [['tc', 'word', 'FFE477', 'Sáng nay nước sâu gấp đôi.'], ['tc', 'word', 'FFE477', 'Nếu chỉ lấy kết|quả hôm qua nhân đôi,'], ['tc', 'word', 'FFE477', 'vẫn chưa tới ba bể.'], ['tc', 'word', 'FFE477', 'Nhưng bạn nhìn chiếc|lá cạnh trụ cầu kìa.'], ['tc', 'word', 'FFE477', 'Vừa đếm xong một giây,|nó đã trôi được'], ['bc', 'word', 'FFE477', '*hai mét.'], ['bc', 'word', 'FFE477', 'Lấy tốc độ ấy nhân lên|thì lại ra gần năm bể.'], ['bc', 'word', 'FFE477', 'Tại sao hai cách|tính lệch nhau dữ vậy?']], 5: [['tc', 'word', 'FFE477', 'Chiếc lá ở giữa sông đâu|biết chuyện xảy ra sát bờ.'], ['tc', 'word', 'FFE477', 'Ta chia dòng thành ba phần.'], ['tc', 'word', 'FFE477', 'Đo được dải giữa rộng|*sáu mét,'], ['tc', 'word', 'FFE477', 'sâu hai mét,|tốc độ trung bình đúng'], ['bc', 'word', 'FFE477', 'là hai mét mỗi giây.'], ['bc', 'word', 'FFE477', 'Riêng phần ấy mỗi giây đã đưa|qua hai mươi bốn mét khối.'], ['bc', 'word', 'FFE477', 'Hai dải bên bờ|thì chậm hơn nhiều.']], 6: [['tc', 'word', 'FFE477', 'Gộp hai dải chậm lại,|chúng rộng bốn mét,'], ['tc', 'word', 'FFE477', 'vẫn sâu hai mét,|nhưng nước chỉ tiến trung bình'], ['tc', 'word', 'FFE477', 'bảy mươi lăm phân mỗi giây.'], ['tc', 'word', 'FFE477', 'Tức là cả hai bên|chỉ góp thêm sáu mét khối.'], ['bc', 'word', 'FFE477', 'Cộng với phần giữa thành|*ba mươi.'], ['bc', 'word', 'FFE477', 'Bạn còn nhớ bể bơi đầu phim|chứa được bao nhiêu không?']], 7: [['tc', 'word', 'FFE477', 'Năm trăm mét khối.'], ['tc', 'word', 'FFE477', 'Cho đồng hồ chạy|hết một phút nhé.'], ['tc', 'word', 'FFE477', 'Một nghìn tám trăm mét khối|đã đi qua, đầy ba'], ['tc', 'word', 'FFE477', 'bể và còn đủ đổ thêm|*ba phần năm'], ['bc', 'word', 'FFE477', 'bể nữa.'], ['bc', 'word', 'FFE477', 'Vậy là mình thắng cược.'], ['bc', 'word', 'FFE477', 'Nhưng ở một trạm đo|sông thật, chẳng lẽ cứ'], ['bc', 'word', 'FFE477', 'vài phút lại phải đo|khắp mặt sông một lượt?']], 8: [['tc', 'word', 'FFE477', 'Người ta đo nhiều lần|lúc nước thấp, nước cao,'], ['tc', 'word', 'FFE477', 'ghép mỗi vạch nước với|*lưu lượng'], ['tc', 'word', 'FFE477', 'khi ấy.'], ['tc', 'word', 'FFE477', 'Nhờ thế về sau|chỉ cần đọc mực nước'], ['tc', 'word', 'FFE477', 'là có thể ước tính|*lưu lượng,'], ['bc', 'word', 'FFE477', 'cho tới khi lòng|sông thay đổi đáng kể.'], ['bc', 'word', 'FFE477', 'Đằng sau một vạch|sơn đơn giản trên trụ'], ['bc', 'word', 'FFE477', 'cầu là rất nhiều lần|đi ngang cả dòng sông.']]}
GIU_CUM = {1: ['bể bơi'], 2: ['khối nước', 'mét khối'], 3: ['khối nước', 'mét khối'], 4: ['tốc độ'], 5: ['mét khối', 'tốc độ'], 6: ['mét khối', 'bể bơi'], 7: ['mét khối', 'đồng hồ'], 8: ['lưu lượng', 'mực nước', 'có thể']}
CANH = [
    (1, 'Cầu cắt qua dòng nước', khung1, 17.9, False, False),
    (2, 'Bể bơi nhìn từ trên', khung2, 17.0, 0.18, False),
    (3, 'Hai vách chắn trên phần sông', khung3, 19.433333333333334, 0.18, False),
    (4, 'Vệt nước bên trụ cầu', khung4, 16.783333333333335, 0.18, False),
    (5, 'Dòng sông lấy lá làm mốc', khung5, 17.783333333333335, 0.18, False),
    (6, 'Hai dải chậm ở rìa', khung6, 16.85, 0.18, False),
    (7, 'Bốn bể rỗng cạnh mặt số', khung7, 16.55, 0.18, False),
    (8, 'Thước mực nước trên trụ', khung8, 18.5, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 7.2, 'am': 'monitor_beep', 'muc': -35, 'ly_do': 'Bấm giờ'}, {'khung': 4, 't_hh': 5.4, 'am': 'swish', 'muc': -35, 'ly_do': 'Lá lướt trên nước'}, {'khung': 5, 't_hh': 4.28, 'am': 'pop', 'muc': -35, 'ly_do': 'Âm thay đổi thước'}, {'khung': 6, 't_hh': 8.8, 'am': 'ding', 'muc': -35, 'ly_do': 'Chạm khi nhập khối'}, {'khung': 8, 't_hh': 2.98, 'am': 'pop', 'muc': -35, 'ly_do': 'Điểm số đo cuối'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 0.8833333333333333
KHUNG[1][2].hold_after = 1.0166666666666666
KHUNG[2][2].hold_after = 1.35
KHUNG[3][2].hold_after = 1.2333333333333334
KHUNG[4][2].hold_after = 1.3166666666666667
KHUNG[5][2].hold_after = 1.4
KHUNG[6][2].hold_after = 1.0833333333333333
KHUNG[7][2].hold_after = 0.8166666666666667
