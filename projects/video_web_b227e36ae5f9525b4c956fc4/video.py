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
TEN = 'Giọt nước vừa rơi xuống, những giọt bắn lên tách ra lúc nào?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Mình có một bức ảnh mà có lẽ bạn từng thấy trên lịch. Một giọt nước rơi xuống, từ mặt nước dựng lên cả chiếc vương miện, mỗi cái răng đội một viên tròn long lanh.', 0.0, 10.166666666666666)], 2: [('Bây giờ mình xóa mấy giọt nhỏ đang lơ lửng trên ảnh. Nhờ bạn đặt chúng trở lại đúng lúc. Chúng rời chiếc vương miện khi nó còn đang cao lên, hay khi nó đã bắt đầu đổ xuống?', 0.0, 11.35)], 3: [('Muốn biết ai thắng, mình cần một chiếc đồng hồ chạy rất nhanh. Trong một thí nghiệm, nhóm nghiên cứu đã quay tới mười hai nghìn năm trăm hình mỗi giây. Bạn thử chia đoạn một giây ấy ra thành từng bức, rồi mỗi lần chỉ cho mình lật sang đúng một bức. Hóa ra có cả một câu chuyện bên dưới mặt nước mà bức ảnh trên lịch đã cắt mất.', 0.0, 20.133333333333333)], 4: [('Mình kẻ một đường ngang ở chỗ mặt nước ban đầu. Ngay khi giọt chạm xuống, nó vẫn còn đà đi tiếp. Nước ở giữa bị ép xuống và tách ra xung quanh, để lại một cái hõm giống lòng bát. Cái bát ấy càng mở ra thì phần nước ở sát mép lại càng đáng xem. Chuyển mắt lên phía trên đường ngang ngay lúc này nhé.', 0.0, 19.283333333333335)], 5: [('Một màn nước rất mỏng đang dựng lên thành vòng bao lấy chỗ vừa bị khoét. Nhìn nghiêng bạn chỉ thấy hai bên thành. Nhìn từ trên xuống mới biết chúng là cùng một vòng. Nước chạy lên dọc theo màn mỏng, dồn vào cái vành ở mép trên. Vành ấy không còn đều tăm tắp nữa, nó phồng lên ở chỗ này, thắt lại ở chỗ kia.', 0.0, 19.65)], 6: [('Dừng ở chỗ thắt này đã. Một giọt tròn đang nằm trên đầu đoạn nước mảnh nối nó với vành. Đoạn nối cứ nhỏ lại rồi đứt. Giọt ấy đã bay riêng. Giờ mình kẻ thêm một vạch ngang đúng bằng độ cao của vành lúc đó. Bạn đừng dõi theo giọt vừa bay đi. Hãy nhìn xem chiếc vành có còn vượt được qua vạch mình vừa kẻ hay không.', 0.0, 19.933333333333334)], 7: [('Có đấy. Trong những lần thử của nhóm, các giọt con đã bắn ra trước khi chiếc vương miện đạt độ cao lớn nhất. Họ thay đổi cả cỡ giọt lẫn độ cao thả. Đường kính giọt trung bình khoảng năm milimét, bể đủ sâu để chuyển động dưới cái hõm còn cách xa đáy. Một lớp nước rất mỏng trên bàn có thể cho bạn một cảnh khác.', 0.0, 19.65)], 8: [('Mình đặt lại mấy viên tròn lên bức ảnh nhé. Nếu muốn chụp khoảnh khắc những giọt đầu tiên rời khỏi vành, chờ chiếc vương miện cao nhất mới bấm máy là đã muộn. Còn nếu muốn hiểu ai đã đưa chúng lên cao, bạn phải lùi thêm một đoạn nữa, tới đúng lúc giữa mặt nước vừa lõm xuống và hai thành của cái bát bắt đầu dựng lên.', 0.0, 19.566666666666666)]}
DAN_CHU = {1: [['tc', 'word', '97E8E4', 'Mình có một bức ảnh|mà có lẽ bạn'], ['tc', 'word', '97E8E4', 'từng thấy trên lịch.'], ['tc', 'word', '97E8E4', 'Một giọt nước rơi xuống,|từ mặt nước dựng'], ['tc', 'word', '97E8E4', 'lên cả chiếc vương miện,|mỗi cái răng đội một viên tròn'], ['tc', 'word', '97E8E4', '*long lanh.']], 2: [['bc', 'word', 'FFE5A0', 'Bây giờ mình xóa mấy giọt|nhỏ đang lơ lửng trên ảnh.'], ['bc', 'word', 'FFE5A0', 'Nhờ bạn đặt chúng|trở lại đúng lúc.'], ['bc', 'word', 'FFE5A0', 'Chúng rời chiếc vương miện|khi nó còn đang'], ['bc', 'word', 'FFE5A0', '*cao lên,|hay khi nó'], ['bc', 'word', 'FFE5A0', 'đã bắt đầu đổ xuống?']], 3: [['tc', 'word', '97E8E4', 'Muốn biết ai thắng,|mình cần một chiếc'], ['tc', 'word', '97E8E4', 'đồng hồ chạy rất nhanh.'], ['tc', 'word', '97E8E4', 'Trong một thí nghiệm,|nhóm nghiên cứu đã quay'], ['tc', 'word', '97E8E4', 'tới mười hai nghìn|năm trăm hình mỗi giây.'], ['tc', 'word', '97E8E4', 'Bạn thử chia đoạn|một giây ấy ra thành từng bức,'], ['tc', 'word', '97E8E4', 'rồi mỗi lần chỉ|cho mình lật sang đúng'], ['tc', 'word', '97E8E4', '*một bức.'], ['tc', 'word', '97E8E4', 'Hóa ra có cả một câu|chuyện bên dưới mặt nước'], ['tc', 'word', '97E8E4', 'mà bức ảnh trên|lịch đã cắt mất.']], 4: [['bc', 'word', 'FFE5A0', 'Mình kẻ một đường ngang|ở chỗ mặt nước ban đầu.'], ['bc', 'word', 'FFE5A0', 'Ngay khi giọt chạm xuống,|nó vẫn còn đà đi tiếp.'], ['bc', 'word', 'FFE5A0', 'Nước ở giữa bị ép|xuống và tách ra xung quanh,'], ['bc', 'word', 'FFE5A0', 'để lại một|*cái hõm'], ['bc', 'word', 'FFE5A0', 'giống lòng bát.'], ['bc', 'word', 'FFE5A0', 'Cái bát ấy càng mở ra|thì phần nước ở sát'], ['bc', 'word', 'FFE5A0', 'mép lại càng đáng xem.'], ['bc', 'word', 'FFE5A0', 'Chuyển mắt lên phía trên|đường ngang ngay lúc này nhé.']], 5: [['tc', 'word', '97E8E4', 'Một màn nước rất mỏng|đang dựng lên thành vòng'], ['tc', 'word', '97E8E4', 'bao lấy chỗ vừa bị khoét.'], ['tc', 'word', '97E8E4', 'Nhìn nghiêng bạn chỉ|thấy hai bên thành.'], ['tc', 'word', '97E8E4', 'Nhìn từ trên xuống|mới biết chúng là'], ['tc', 'word', '97E8E4', '*cùng một vòng.'], ['tc', 'word', '97E8E4', 'Nước chạy lên dọc|theo màn mỏng, dồn vào'], ['tc', 'word', '97E8E4', 'cái vành ở mép trên.'], ['tc', 'word', '97E8E4', 'Vành ấy không còn|đều tăm tắp nữa,'], ['tc', 'word', '97E8E4', 'nó phồng lên ở chỗ này,|thắt lại ở chỗ kia.']], 6: [['bc', 'word', 'FFE5A0', 'Dừng ở chỗ thắt này đã.'], ['bc', 'word', 'FFE5A0', 'Một giọt tròn đang nằm|trên đầu đoạn nước'], ['bc', 'word', 'FFE5A0', 'mảnh nối nó với vành.'], ['bc', 'word', 'FFE5A0', 'Đoạn nối cứ nhỏ lại rồi đứt.'], ['bc', 'word', 'FFE5A0', 'Giọt ấy đã|*bay riêng.'], ['bc', 'word', 'FFE5A0', 'Giờ mình kẻ thêm|một vạch ngang đúng bằng'], ['bc', 'word', 'FFE5A0', 'độ cao của vành lúc đó.'], ['bc', 'word', 'FFE5A0', 'Bạn đừng dõi theo|giọt vừa bay đi.'], ['bc', 'word', 'FFE5A0', 'Hãy nhìn xem chiếc vành|có còn vượt được qua'], ['bc', 'word', 'FFE5A0', 'vạch mình vừa kẻ hay không.']], 7: [['tc', 'word', '97E8E4', 'Có đấy.'], ['tc', 'word', '97E8E4', 'Trong những lần thử của nhóm,|các giọt con đã bắn ra'], ['tc', 'word', '97E8E4', '*trước khi|chiếc vương miện đạt'], ['tc', 'word', '97E8E4', 'độ cao lớn nhất.'], ['tc', 'word', '97E8E4', 'Họ thay đổi cả cỡ|giọt lẫn độ cao thả.'], ['tc', 'word', '97E8E4', 'Đường kính giọt trung bình|khoảng năm milimét, bể đủ sâu'], ['tc', 'word', '97E8E4', 'để chuyển động dưới cái|hõm còn cách xa đáy.'], ['tc', 'word', '97E8E4', 'Một lớp nước rất mỏng|trên bàn có thể'], ['tc', 'word', '97E8E4', 'cho bạn một cảnh khác.']], 8: [['bc', 'word', 'FFE5A0', 'Mình đặt lại mấy viên|tròn lên bức ảnh nhé.'], ['bc', 'word', 'FFE5A0', 'Nếu muốn chụp khoảnh|khắc những giọt đầu'], ['bc', 'word', 'FFE5A0', 'tiên rời khỏi vành,|chờ chiếc vương miện cao'], ['bc', 'word', 'FFE5A0', 'nhất mới bấm máy là|*đã muộn.'], ['bc', 'word', 'FFE5A0', 'Còn nếu muốn hiểu ai|đã đưa chúng lên cao,'], ['bc', 'word', 'FFE5A0', 'bạn phải lùi thêm một đoạn|nữa, tới đúng lúc giữa'], ['bc', 'word', 'FFE5A0', 'mặt nước vừa lõm xuống|và hai thành của cái'], ['bc', 'word', 'FFE5A0', 'bát bắt đầu dựng lên.']]}
GIU_CUM = {1: ['giọt nước', 'vương miện'], 2: ['vương miện'], 3: ['mỗi giây', 'đồng hồ'], 4: ['mặt nước', 'lòng bát'], 5: ['màn nước'], 6: ['giọt tròn', 'độ cao'], 7: ['độ cao', 'Đường kính', 'đường kính', 'có thể'], 8: ['vương miện']}
CANH = [
    (1, 'Giọt và vương miện', khung1, 10.166666666666666, False, False),
    (2, 'Viền nước', khung2, 11.35, 0.18, False),
    (3, 'Máy ghi nhanh', khung3, 20.133333333333333, 0.18, False),
    (4, 'Lòng bát', khung4, 19.283333333333335, 0.18, False),
    (5, 'Màng hình trụ', khung5, 19.65, 0.18, False),
    (6, 'Chỗ thắt', khung6, 19.933333333333334, 0.18, False),
    (7, 'Đỉnh vành', khung7, 19.65, 0.18, False),
    (8, 'Hai thời điểm', khung8, 19.566666666666666, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 4.63, 'am': 'bubble', 'muc': -35, 'ly_do': 'Điểm rơi của giọt vào nước.'}, {'khung': 3, 't_hh': 8.05, 'am': 'blip', 'muc': -36, 'ly_do': 'Khớp lúc dừng ở số khung trên giây.'}, {'khung': 4, 't_hh': 4.02, 'am': 'bubble', 'muc': -35, 'ly_do': 'Giọt chạm mặt chuẩn và mở hố.'}, {'khung': 6, 't_hh': 7.04, 'am': 'pop', 'muc': -36, 'ly_do': 'Cổ vừa thắt đứt, giọt con bay riêng.'}, {'khung': 8, 't_hh': 9.41, 'am': 'swish', 'muc': -35, 'ly_do': 'Lùi từ đỉnh vành về lúc tạo hốc.'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
