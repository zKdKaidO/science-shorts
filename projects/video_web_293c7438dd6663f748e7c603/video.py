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
TEN = 'Hai ngôi sao không còn che nhau. Thứ gì vừa làm cả hệ tối đi?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Thử đọc lại dữ liệu của một đêm quan sát nhé. Trên màn hình có hai ngôi sao đang quay quanh nhau. Khi ngôi sao này đi ngang che ngôi sao kia, tổng ánh sáng giảm xuống. Chuyện bình thường. Bây giờ nhìn kỹ nhé. Hai ngôi sao đã tách hẳn ra, giữa chúng có cả một khoảng trống. Tại sao đèn báo độ sáng lại tụt thêm lần nữa?', 0.0, 20.983333333333334)], 2: [('Thật ra mình vừa cho bạn một lợi thế mà kính thiên văn Kepler không có. Mình đã vẽ riêng hai ngôi sao trên màn hình. Với hệ sao mang tên Kepler mười sáu, thứ các nhà thiên văn phải đọc là ánh sáng gộp lại. May thay, mỗi lần che nhau, hai ngôi sao để lại một dấu khác nhau.', 0.0, 17.766666666666666)], 3: [('Hãy lấy một bóng đèn lớn rất sáng và một bóng nhỏ mờ hơn. Bóng nhỏ đi ra trước, bạn mất một phần ánh sáng của bóng lớn. Nửa sau của câu chuyện, bóng nhỏ đi khuất ra sau, lần này bạn mất ánh sáng của chính bóng nhỏ. Cứ thế, các vết lõm sâu rồi nông lặp lại trên đồ thị.', 0.0, 17.983333333333334)], 4: [('Khi đã thuộc lịch của cặp sao, ta biết lúc nào nên đợi trời tối bớt. Những lần giảm sáng thừa ra mới đáng chú ý. Có vẻ một vật thứ ba đang lướt ngang. Nếu thế, cứ đợi xem bao lâu nó quay lại một lần, có phải sẽ tính được một năm của nó dài bao nhiêu không?', 0.0, 17.45)], 5: [('Rắc rối là những vết lõm thừa đó lại đến không đều. Hình dung bạn chạy đều quanh sân vận động. Vòng nào bạn cũng đến khán đài đúng giờ. Nhưng người bạn muốn chạy ngang qua để vẫy tay lại đang đi đi lại lại trên khán đài. Có vòng gặp nhau sớm, có vòng phải chạy thêm một đoạn.', 0.0, 17.866666666666667)], 6: [('Ở đây cả hai ngọn đèn đều di chuyển. Khi ghép thời điểm các lần giảm sáng với vị trí từng ngôi sao, nhóm nghiên cứu tìm ra một quỹ đạo rộng bao lấy cả hai. Vật tối có lúc đi qua trước ngôi sao lớn, có lúc lại đi qua trước ngôi sao nhỏ.', 0.0, 15.666666666666666)], 7: [('Còn một cách để kiểm tra xem vật ấy có đủ nặng để tự làm một ngôi sao nữa hay không. Nó cũng hút hai ngôi sao, làm thời điểm chúng che nhau xê dịch đôi chút. Độ xê dịch giúp ước tính khối lượng. Cùng các phép đo khác, kết quả chỉ về một hành tinh cỡ Sao Thổ.', 0.0, 17.5)], 8: [('Một năm ở đó dài khoảng hai trăm hai mươi chín ngày Trái Đất. Và nếu được ngắm đường chân trời từ một điểm nhìn thích hợp, bạn có thể thấy hai mặt trời lặn. Dấu vết đầu tiên của cảnh hoàng hôn đó trên màn hình chúng ta lại là mấy lần ánh sáng tắt bớt sai hẹn.', 0.0, 17.05)]}
DAN_CHU = {1: [['tc', 'word', 'FFC682', 'Thử đọc lại dữ liệu|của một đêm quan sát nhé.'], ['tc', 'word', 'FFC682', 'Trên màn hình có hai ngôi sao|đang quay quanh nhau.'], ['tc', 'word', 'FFC682', 'Khi ngôi sao này đi|ngang che ngôi sao kia,'], ['tc', 'word', 'FFC682', 'tổng ánh sáng giảm xuống.'], ['bc', 'word', 'FFC682', 'Chuyện bình thường.'], ['bc', 'word', 'FFC682', 'Bây giờ nhìn kỹ nhé.'], ['bc', 'word', 'FFC682', 'Hai ngôi sao đã tách|hẳn ra, giữa chúng'], ['bc', 'word', 'FFC682', 'có cả một khoảng trống.'], ['bc', 'word', 'FFC682', 'Tại sao đèn báo độ|sáng lại tụt thêm lần nữa?']], 2: [['tc', 'word', 'FFC682', 'Thật ra mình vừa cho|bạn một lợi thế'], ['tc', 'word', 'FFC682', 'mà kính thiên văn|*Kepler'], ['tc', 'word', 'FFC682', 'không có.'], ['tc', 'word', 'FFC682', 'Mình đã vẽ riêng hai|ngôi sao trên màn hình.'], ['tc', 'word', 'FFC682', 'Với hệ sao mang tên|*Kepler'], ['bc', 'word', 'FFC682', 'mười sáu, thứ các nhà|thiên văn phải đọc'], ['bc', 'word', 'FFC682', 'là ánh sáng gộp lại.'], ['bc', 'word', 'FFC682', 'May thay, mỗi lần che nhau,|hai ngôi sao'], ['bc', 'word', 'FFC682', 'để lại một dấu khác nhau.']], 3: [['tc', 'word', 'FFC682', 'Hãy lấy một bóng|đèn lớn rất sáng'], ['tc', 'word', 'FFC682', 'và một bóng nhỏ mờ hơn.'], ['tc', 'word', 'FFC682', 'Bóng nhỏ đi ra trước,|bạn mất một phần'], ['tc', 'word', 'FFC682', 'ánh sáng của bóng lớn.'], ['tc', 'word', 'FFC682', 'Nửa sau của câu chuyện,|bóng nhỏ đi'], ['bc', 'word', 'FFC682', '*khuất ra sau,|lần này bạn mất'], ['bc', 'word', 'FFC682', 'ánh sáng của chính bóng nhỏ.'], ['bc', 'word', 'FFC682', 'Cứ thế, các vết lõm sâu|rồi nông lặp lại trên đồ thị.']], 4: [['tc', 'word', 'FFC682', 'Khi đã thuộc lịch của cặp sao,|ta biết lúc nào'], ['tc', 'word', 'FFC682', 'nên đợi trời tối bớt.'], ['tc', 'word', 'FFC682', 'Những lần giảm sáng thừa|ra mới đáng chú ý.'], ['tc', 'word', 'FFC682', 'Có vẻ một|*vật thứ ba'], ['bc', 'word', 'FFC682', 'đang lướt ngang.'], ['bc', 'word', 'FFC682', 'Nếu thế, cứ đợi xem bao|lâu nó quay lại một lần,'], ['bc', 'word', 'FFC682', 'có phải sẽ tính được một năm|của nó dài bao nhiêu không?']], 5: [['tc', 'word', 'FFC682', 'Rắc rối là những vết|lõm thừa đó lại đến'], ['tc', 'word', 'FFC682', '*không đều.'], ['tc', 'word', 'FFC682', 'Hình dung bạn chạy|đều quanh sân vận động.'], ['tc', 'word', 'FFC682', 'Vòng nào bạn|cũng đến khán đài đúng giờ.'], ['bc', 'word', 'FFC682', 'Nhưng người bạn muốn|chạy ngang qua để vẫy'], ['bc', 'word', 'FFC682', 'tay lại đang đi đi|lại lại trên khán đài.'], ['bc', 'word', 'FFC682', 'Có vòng gặp nhau sớm,|có vòng phải'], ['bc', 'word', 'FFC682', 'chạy thêm một đoạn.']], 6: [['tc', 'word', 'FFC682', 'Ở đây|*cả hai'], ['tc', 'word', 'FFC682', 'ngọn đèn đều di chuyển.'], ['tc', 'word', 'FFC682', 'Khi ghép thời điểm|các lần giảm sáng'], ['tc', 'word', 'FFC682', 'với vị trí từng ngôi sao,|nhóm nghiên cứu tìm ra'], ['bc', 'word', 'FFC682', 'một quỹ đạo rộng bao lấy|*cả hai.'], ['bc', 'word', 'FFC682', 'Vật tối có lúc đi|qua trước ngôi sao lớn,'], ['bc', 'word', 'FFC682', 'có lúc lại đi|qua trước ngôi sao nhỏ.']], 7: [['tc', 'word', 'FFC682', 'Còn một cách để kiểm|tra xem vật ấy có'], ['tc', 'word', 'FFC682', 'đủ nặng để tự làm|một ngôi sao nữa hay không.'], ['tc', 'word', 'FFC682', 'Nó cũng hút hai ngôi sao,|làm thời điểm chúng che'], ['tc', 'word', 'FFC682', 'nhau xê dịch đôi chút.'], ['bc', 'word', 'FFC682', 'Độ xê dịch giúp|ước tính khối lượng.'], ['bc', 'word', 'FFC682', 'Cùng các phép đo khác,|kết quả chỉ về'], ['bc', 'word', 'FFC682', 'một hành tinh cỡ|*Sao Thổ.']], 8: [['tc', 'word', 'FFC682', 'Một năm ở đó dài|khoảng hai trăm hai mươi chín|*ngày Trái Đất.'], ['tc', 'word', 'FFC682', 'Và nếu được ngắm đường|chân trời từ một điểm'], ['tc', 'word', 'FFC682', 'nhìn thích hợp, bạn có thể|thấy hai mặt trời lặn.'], ['bc', 'word', 'FFC682', 'Dấu vết đầu tiên của cảnh|hoàng hôn đó trên màn hình'], ['bc', 'word', 'FFC682', 'chúng ta lại là mấy lần|ánh sáng tắt bớt sai hẹn.']]}
GIU_CUM = {1: ['ánh sáng', 'ngôi sao'], 2: ['ánh sáng', 'ngôi sao'], 3: ['ánh sáng'], 4: [], 5: [], 6: ['ngôi sao', 'quỹ đạo'], 7: ['khối lượng', 'hành tinh', 'ngôi sao'], 8: ['ánh sáng', 'có thể']}
CANH = [
    (1, 'Hai đĩa sáng chuẩn bị che nhau', khung1, 20.983333333333334, False, False),
    (2, 'Cặp sao còn tách được', khung2, 17.766666666666666, 0.18, False),
    (3, 'Sao nhỏ đỏ gần đĩa lớn', khung3, 17.983333333333334, 0.18, False),
    (4, 'Các cửa thời gian dự kiến trên đường sáng', khung4, 17.45, 0.18, False),
    (5, 'Người chạy trên mặt sân', khung5, 17.866666666666667, 0.18, False),
    (6, 'Hai đĩa sáng đổi chỗ', khung6, 15.666666666666666, 0.18, False),
    (7, 'Đồng hồ trên hai dấu thời gian', khung7, 17.5, 0.18, False),
    (8, 'Quỹ đạo hành tinh quanh cặp sao', khung8, 17.05, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'khong_gian', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 13.86, 'am': 'pop', 'muc': -35, 'ly_do': 'Hai nhịp sáng'}, {'khung': 3, 't_hh': 4.48, 'am': 'glass_ping', 'muc': -35, 'ly_do': 'Âm thấp và cao'}, {'khung': 4, 't_hh': 5.58, 'am': 'question', 'muc': -35, 'ly_do': 'Âm báo lạ'}, {'khung': 6, 't_hh': 7.66, 'am': 'swish', 'muc': -35, 'ly_do': 'Lướt qua đĩa'}, {'khung': 7, 't_hh': 8.94, 'am': 'monitor_beep', 'muc': -35, 'ly_do': 'Nhịp đồng hồ'}, {'khung': 8, 't_hh': 8.2, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Dư âm hoàng hôn'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 1.1833333333333333
KHUNG[1][2].hold_after = 0.85
KHUNG[2][2].hold_after = 1.0833333333333333
KHUNG[3][2].hold_after = 1.2666666666666666
KHUNG[4][2].hold_after = 0.8833333333333333
KHUNG[5][2].hold_after = 1.0833333333333333
KHUNG[6][2].hold_after = 1.1333333333333333
KHUNG[7][2].hold_after = 1.2166666666666666
