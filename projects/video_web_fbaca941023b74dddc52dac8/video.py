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
TEN = 'Chạm hai lần bẫy vẫn mở, sao chạm một lần bẫy lại sập?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {}
DAN_CHU = {1: [['tc', 'word', 'FFD27A', 'Trên cây bắt ruồi bên trái,|một chiếc lông bị chạm hai lần.'], ['tc', 'word', 'FFD27A', 'Cái bẫy vẫn mở.'], ['tc', 'word', 'FFD27A', 'Bên phải, chiếc lông chỉ|bị bẻ cong một lần.'], ['tc', 'word', 'FFD27A', '*Bẫy sập.'], ['tc', 'word', 'FFD27A', 'Nếu bạn từng nghe|cây bắt ruồi phải đếm'], ['bc', 'word', 'FFD27A', 'đến hai mới chịu khép lá,|ít nhất một trong hai đoạn'], ['bc', 'word', 'FFD27A', 'phim này nghe có vẻ sai.'], ['bc', 'word', 'FFD27A', 'Thực ra cả hai chuyện|đều có thể xảy ra.']], 2: [['tl', 'word', 'CDEBA0', 'Hãy đứng về phía|cái cây một chút.'], ['tl', 'word', 'CDEBA0', 'Một mẩu lá khô rơi xuống,|chạm vào bẫy rồi nằm im.'], ['tl', 'word', 'CDEBA0', 'Một con kiến đặt|chân xuống cũng có thể'], ['mr', 'word', 'CDEBA0', 'làm chiếc lông ấy rung|y hệt.Mỗi lần sập hụt'], ['mr', 'word', 'CDEBA0', 'lại mất công mở ra.'], ['mr', 'word', 'CDEBA0', 'Có cách nào để phân biệt|*hai vị khách?']], 3: [['tl', 'word', 'FFE186', 'Một cách khá hay|là đợi xem có chuyện'], ['tl', 'word', 'FFE186', 'gì xảy ra tiếp theo.'], ['tl', 'word', 'FFE186', 'Khi một sợi lông cảm giác|bị uốn đủ mức,'], ['tl', 'word', 'FFE186', 'các tế bào ở chân lông|phát ra một tín hiệu điện'], ['ml', 'word', 'FFE186', 'chạy qua lá.'], ['ml', 'word', 'FFE186', 'Thêm một tín hiệu nữa trong|*khoảng nửa phút,'], ['ml', 'word', 'FFE186', 'bẫy thường khép lại.'], ['ml', 'word', 'FFE186', 'Đợi lâu quá,|hai lần chạm có thể'], ['ml', 'word', 'FFE186', 'thành hai lần chờ vô ích.']], 4: [['tr', 'word', '9CF5B0', 'Nhưng cái cây cất|dấu vết của lần đầu'], ['tr', 'word', '9CF5B0', 'ở đâu trong lúc chờ?'], ['tr', 'word', '9CF5B0', 'Một nhóm nghiên cứu đã làm|cho sự thay đổi lượng'], ['tr', 'word', '9CF5B0', 'ion canxi tự do bên|trong tế bào hiện lên'], ['bl', 'word', '9CF5B0', 'bằng tín hiệu phát sáng.'], ['bl', 'word', '9CF5B0', 'Lần đầu chạm vào lông,|tín hiệu tăng lên.'], ['bl', 'word', '9CF5B0', 'Rồi ngay cả khi chiếc|lông đã đứng yên,'], ['bl', 'word', '9CF5B0', 'dấu vết ấy vẫn|*chưa biến mất hẳn.']], 5: [['tc', 'word', 'FFB46B', 'Nếu chạm thêm|khi mức canxi còn cao,'], ['tc', 'word', 'FFB46B', 'lần tăng sau có thể|đưa nó vượt qua một ngưỡng'], ['tc', 'word', 'FFB46B', 'gắn với việc khép lá.'], ['tc', 'word', 'FFB46B', 'Nếu đợi cho mức ấy|hạ xuống, lần sau gần'], ['br', 'word', 'FFB46B', 'như phải bắt đầu lại.'], ['br', 'word', 'FFB46B', 'Vậy là ta giải|được đoạn phim bên trái.'], ['br', 'word', 'FFB46B', 'Hai lần chạm,|*cách nhau quá lâu.']], 6: [['tl', 'word', 'BFD8FF', 'Còn đoạn phim bên phải|mới là chỗ bất ngờ.'], ['tl', 'word', 'BFD8FF', 'Tại Thụy Sĩ, các nhà nghiên|cứu dùng một cánh tay robot'], ['tl', 'word', 'BFD8FF', '*cực nhỏ.'], ['tl', 'word', 'BFD8FF', 'Nó có thể uốn|đúng một chiếc lông,'], ['br', 'word', 'BFD8FF', 'đúng góc họ muốn,|với tốc độ họ chọn.'], ['br', 'word', 'BFD8FF', 'Nhờ vậy, họ thử|được một kiểu chạm rất khó'], ['br', 'word', 'BFD8FF', 'lặp lại cho thật đều bằng tay.']], 7: [['mr', 'word', 'FFE186', 'Ở một khoảng|tốc độ thích hợp,'], ['mr', 'word', 'FFE186', 'đầu dò từ từ đẩy chiếc|lông trong một lần duy nhất.'], ['mr', 'word', 'FFE186', 'Trên đường ghi điện|xuất hiện một đỉnh.'], ['mr', 'word', 'FFE186', 'Rồi|*thêm một đỉnh nữa.'], ['mr', 'word', 'FFE186', 'Trong lúc ta còn|đang nhìn theo một động tác,'], ['mr', 'word', 'FFE186', 'bên trong lá đã có|đủ hai tín hiệu.'], ['mr', 'word', 'FFE186', 'Và hai nửa chiếc bẫy khép lại.']], 8: [['tc', 'word', 'FFD27A', 'Xem lại từ đầu nhé.'], ['tc', 'word', 'FFD27A', 'Bên trái, hai đỉnh|nằm cách nhau quá xa.'], ['tc', 'word', 'FFD27A', 'Bên phải, hai đỉnh chen|nhau trong một lần uốn.'], ['tc', 'word', 'FFD27A', 'Cả hai lần, cái bẫy|đều làm đúng việc của nó.'], ['bc', 'word', 'FFD27A', 'Chính người ngồi xem đã|*đếm nhầm.'], ['bc', 'word', 'FFD27A', 'Mắt mình đếm xem|có mấy lần chạm.'], ['bc', 'word', 'FFD27A', 'Chiếc lá nhận được|*mấy tín hiệu,'], ['bc', 'word', 'FFD27A', 'lại là chuyện khác.']]}
GIU_CUM = {1: ['cây bắt ruồi', 'chiếc lông', 'có thể', 'ít nhất'], 2: ['mẩu lá khô', 'con kiến', 'có thể'], 3: ['lông cảm giác', 'tín hiệu điện', 'tín hiệu', 'tế bào', 'có thể'], 4: ['ion canxi tự do', 'tín hiệu phát sáng', 'tín hiệu', 'tế bào'], 5: ['mức canxi', 'đoạn phim bên trái', 'có thể'], 6: ['cánh tay robot', 'Thụy Sĩ', 'tốc độ', 'có thể'], 7: ['đầu dò', 'đường ghi điện', 'tín hiệu', 'tốc độ'], 8: ['hai đỉnh', 'một lần uốn', 'tín hiệu']}
CANH = [
    (1, 'Hai bẫy Dionaea mở cạnh nhau trong khung chia dọc, mỗi bên một lông cả', khung1, 18.55, False, False),
    (2, 'Một mẩu lá khô nâu giòn ở mép trái và một con kiến ở mép phải cùng tiế', khung2, 14.4, 0.18, False),
    (3, 'Mặt cắt lá với chân lông cảm giác phát xung, kèm một đường ghi điện và', khung3, 17.65, 0.18, False),
    (4, 'Mô lá dưới kính hiển vi huỳnh quang với vùng tế bào sáng lục tại chân ', khung4, 18.85, 0.18, False),
    (5, 'Hai đồ thị canxi chồng dọc cùng tỉ lệ, một có hai đỉnh sát nhau chạm v', khung5, 15.666666666666666, 0.18, False),
    (6, 'Đầu dò kim loại mảnh gắn trên cánh tay robot nhỏ, đỉnh đầu dò áp sát m', khung6, 16.433333333333334, 0.18, False),
    (7, 'Đầu dò đẩy chậm một lông ở trên, đường ghi điện vàng ở dưới xuất hiện ', khung7, 16.816666666666666, 0.18, False),
    (8, 'Hai bẫy từ cảnh mở chiếu lại cạnh nhau, mỗi bẫy có đường ghi điện và t', khung8, 17.783333333333335, 0.18, False),
]
GOC = Path(__file__).parent
CUM = phu_de_theo_khung(GOC, CANH, CHIA_CUM)
if DAN_CHU:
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'bi_an', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 7.93, 'am': 'swish', 'muc': -31, 'ly_do': 'Hai nửa lá bên phải sập vào nhau'}, {'khung': 2, 't_hh': 3.62, 'am': 'paper', 'muc': -33, 'ly_do': 'Mẩu lá khô trượt xuống lòng bẫy'}, {'khung': 3, 't_hh': 7.17, 'am': 'blip', 'muc': -33, 'ly_do': 'Đỉnh điện thứ nhất'}, {'khung': 4, 't_hh': 11.8, 'am': 'shimmer', 'muc': -33, 'ly_do': 'Vùng canxi phát sáng'}, {'khung': 6, 't_hh': 5.8, 'am': 'electric_hum', 'muc': -36, 'ly_do': 'Động cơ đầu dò tiến đến lông cảm giác'}, {'khung': 7, 't_hh': 7.05, 'am': 'blip', 'muc': -33, 'ly_do': 'Đỉnh điện một'}, {'khung': 7, 't_hh': 8.96, 'am': 'blip', 'muc': -33, 'ly_do': 'Đỉnh điện hai'}, {'khung': 7, 't_hh': 15.29, 'am': 'swish', 'muc': -31, 'ly_do': 'Lá khép cuối lần uốn'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
