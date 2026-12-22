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
TEN = 'Cú vồ hụt chuột nhưng trúng mẩu giấy: thí nghiệm cho thấy cú lợn săn bằng âm thanh'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {}
DAN_CHU = {1: [['tl', 'word', 'FFD9A0', 'Đêm nay, bạn làm trọng tài|cho một con cú đi săn.'], ['tl', 'word', 'FFD9A0', 'Dưới sàn, một con chuột|chạy ngang qua.'], ['tl', 'word', 'FFD9A0', 'Kéo lê phía sau đuôi|nó là một mẩu giấy nhàu.'], ['bl', 'word', 'FFD9A0', '*Đèn tắt hẳn.'], ['bl', 'word', 'FFD9A0', 'Con cú lao xuống.'], ['bl', 'word', 'FFD9A0', 'Nếu nó chộp trúng mẩu giấy|mà để tuột con chuột,'], ['bl', 'word', 'FFD9A0', 'bạn chấm cú|vồ ấy bao nhiêu điểm?']], 2: [['tr', 'word', 'FFB27A', 'Trước khi chấm, hãy xem|vì sao các nhà'], ['tr', 'word', 'FFB27A', 'nghiên cứu lại mất|công buộc thêm mẩu giấy.'], ['tr', 'word', 'FFB27A', 'Từ lâu người ta|đã thấy cú lợn có thể'], ['tr', 'word', 'FFB27A', 'bắt chuột trong bóng tối.'], ['bc', 'word', 'FFB27A', 'Nhưng cứ mỗi lần|nó tìm đúng con chuột'], ['bc', 'word', 'FFB27A', 'thì cuộc tranh luận|lại trở về chỗ cũ.'], ['bc', 'word', 'FFB27A', 'Chuột vừa có mùi,|*vừa tỏa nhiệt,'], ['bc', 'word', 'FFB27A', 'vừa gây ra tiếng động.']], 3: [['tc', 'word', 'FFC870', 'Muốn biết con|cú theo dấu nào,'], ['tc', 'word', 'FFC870', 'phải làm cho những dấu ấy|đi về những chỗ khác nhau.'], ['tc', 'word', 'FFC870', 'Trong|một thí nghiệm kinh điển,'], ['tc', 'word', 'FFC870', 'người ta cho chuột đi|trên lớp cao su xốp.'], ['br', 'word', 'FFC870', 'Bàn chân chuột gần như|*im bặt.'], ['br', 'word', 'FFC870', 'Tiếng sột soạt rõ nhất bây|giờ nằm cách nó một quãng,'], ['br', 'word', 'FFC870', 'ở mẩu giấy kéo phía sau.']], 4: [['ml', 'word', 'FFE186', 'Và con cú nhắm vào giấy.'], ['ml', 'word', 'FFE186', 'Chấm theo vị trí con chuột,|nó đã'], ['ml', 'word', 'FFE186', '*vồ hụt.'], ['ml', 'word', 'FFE186', 'Chấm theo vị trí tiếng động, nó|*nhắm rất trúng.'], ['ml', 'word', 'FFE186', 'Đến đây lại có|một câu khó hơn.'], ['mr', 'word', 'FFE186', 'Tiếng giấy sột soạt|ở dưới sàn với tiếng'], ['mr', 'word', 'FFE186', 'giấy sột soạt ngay phía trên,|trên một cành cây,'], ['mr', 'word', 'FFE186', 'khác nhau ở chỗ nào?']], 5: [['bc', 'word', '9FE3FF', 'Đầu tiên hãy thử|dịch mẩu giấy sang trái.'], ['bc', 'word', '9FE3FF', 'Âm thanh phải đi|thêm một quãng nhỏ mới'], ['bc', 'word', '9FE3FF', 'vòng sang được tai phải.'], ['bc', 'word', '9FE3FF', 'Con cú có thể nhận|ra độ trễ cực ngắn ấy.'], ['tr', 'word', '9FE3FF', 'Cứ như nó có|hai người bấm giờ'], ['tr', 'word', '9FE3FF', 'ngồi hai bên đầu.'], ['tr', 'word', '9FE3FF', 'Bên nào báo trước,|nó có một manh mối'], ['tr', 'word', '9FE3FF', 'để xoay mặt về phía đó.']], 6: [['tl', 'word', 'C8F0FF', 'Bây giờ đưa mẩu giấy|ra chính giữa trước mặt.'], ['tl', 'word', 'C8F0FF', 'Nâng nó lên cao|rồi hạ xuống sát sàn.'], ['tl', 'word', 'C8F0FF', 'Ở cả hai chỗ,|âm có thể đến hai'], ['mr', 'word', 'C8F0FF', 'tai gần như cùng lúc.'], ['mr', 'word', 'C8F0FF', 'Hai người bấm giờ đều|*giơ bảng hòa.'], ['mr', 'word', 'C8F0FF', 'Vậy mà cái đầu|hình trái tim kia vẫn còn'], ['mr', 'word', 'C8F0FF', 'một cách để phân thắng bại.']], 7: [['bl', 'word', 'F2E6CF', 'Dưới vành lông giúp gom âm,|hai cửa tai của cú lợn'], ['bl', 'word', 'F2E6CF', '*nằm lệch nhau.'], ['bl', 'word', 'F2E6CF', 'Với những âm thích hợp,|chuyển nguồn từ cao xuống'], ['bl', 'word', 'F2E6CF', 'thấp làm thay đổi bên|tai nào nghe rõ hơn.'], ['tc', 'word', 'F2E6CF', 'Trong não cú,|có những tế bào đặc biệt'], ['tc', 'word', 'F2E6CF', 'nhạy với từng tổ hợp riêng|của độ trễ và độ mạnh'], ['tc', 'word', 'F2E6CF', 'giữa hai tai.']], 8: [['tr', 'word', 'FFF1D0', 'Ghép hai manh mối ấy,|con cú có cả hướng'], ['tr', 'word', 'FFF1D0', 'để quay đầu lẫn góc|để chúi xuống.'], ['tr', 'word', 'FFF1D0', 'Giờ bật đèn lên.'], ['tr', 'word', 'FFF1D0', 'Bạn thấy một con chuột|*chạy thoát'], ['bc', 'word', 'FFF1D0', 'và một mẩu giấy|*bị nhắm trúng.'], ['bc', 'word', 'FFF1D0', 'Hiếm có cú săn hụt|nào lại cho người ta'], ['bc', 'word', 'FFF1D0', 'biết chính xác đến thế|con cú đã săn bằng gì.']]}
GIU_CUM = {1: ['mẩu giấy nhàu', 'con chuột'], 2: ['cú lợn', 'bóng tối', 'có thể'], 3: ['cao su xốp', 'thí nghiệm kinh điển'], 4: ['vị trí tiếng động', 'vị trí con chuột'], 5: ['độ trễ cực ngắn', 'hai người bấm giờ', 'âm thanh', 'có thể'], 6: ['Hai người bấm giờ', 'hình trái tim', 'có thể'], 7: ['vành lông', 'cú lợn', 'độ trễ và độ mạnh', 'tế bào'], 8: ['mẩu giấy', 'con chuột']}
CANH = [
    (1, 'Nhìn từ trên xuống sàn tối, một con chuột xám chạy ngang, đuôi kéo một', khung1, 15.8, False, False),
    (2, 'Lượt đối chứng không có mẩu giấy, một con chuột duy nhất ở giữa sàn tố', khung2, 17.75, 0.18, False),
    (3, 'Mặt cắt nghiêng sàn cao su xốp có lỗ khí nhìn rõ, bàn chân chuột lún n', khung3, 17.45, 0.18, False),
    (4, 'Móng cú hình chiếu từ trên cắm đúng mẩu giấy, chuột đỏ ở ngoài vòng, s', khung4, 16.633333333333333, 0.18, False),
    (5, 'Đầu cú lợn nhìn từ trên xuống với đĩa mặt hình trái tim, hai đồng hồ b', khung5, 16.7, 0.18, False),
    (6, 'Đầu cú nhìn chính diện với mẩu giấy trên trục giữa, nâng lên trên trán', khung6, 15.633333333333333, 0.18, False),
    (7, 'Đĩa mặt cú lợn có lớp lông được bóc ra để thấy hai cửa tai, một cao mộ', khung7, 15.95, 0.18, False),
    (8, 'Quay về đấu trường nhìn từ trên với chuột đỏ đã chạy ra mép khung và m', khung8, 15.116666666666667, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 7.0, 'am': 'paper', 'muc': -33, 'ly_do': 'mẩu giấy nhàu kéo sau đuôi chuột hiện rõ; giữ yên quanh mốc đèn tắt để khoảng lặng diễn tả bóng tối'}, {'khung': 1, 't_hh': 9.8, 'am': 'swoop', 'muc': -31, 'ly_do': "bóng cú lao chéo xuống ở câu 'Con cú lao xuống'"}, {'khung': 2, 't_hh': 14.7, 'am': 'bubble', 'muc': -34, 'ly_do': "vòng mùi nở ra ở 'Chuột vừa có mùi'"}, {'khung': 2, 't_hh': 15.8, 'am': 'blip', 'muc': -32, 'ly_do': "quầng nhiệt nở ra ở 'vừa tỏa nhiệt', âm thứ hai cao hơn"}, {'khung': 2, 't_hh': 16.7, 'am': 'glass_ping', 'muc': -30, 'ly_do': "vòng sóng âm nở ra ở 'vừa gây ra tiếng động', âm thứ ba cao nhất"}, {'khung': 3, 't_hh': 12.0, 'am': 'paper', 'muc': -31, 'ly_do': "tâm sóng âm trượt về mẩu giấy ở 'Tiếng sột soạt rõ'; trước đó để yên cho bàn chân im bặt"}, {'khung': 4, 't_hh': 1.1, 'am': 'thud', 'muc': -28, 'ly_do': "móng cú chạm mẩu giấy và hình đóng băng ở 'nhắm vào giấy'"}, {'khung': 4, 't_hh': 12.4, 'am': 'whoosh', 'muc': -33, 'ly_do': 'máy xoay 90 độ sang mặt cắt đứng có hai nguồn âm'}, {'khung': 5, 't_hh': 1.4, 'am': 'swish', 'muc': -33, 'ly_do': "mẩu giấy trượt sang trái ở 'dịch mẩu giấy sang'"}, {'khung': 5, 't_hh': 13.3, 'am': 'clock_tick', 'muc': -32, 'ly_do': 'minh họa đồng hồ tai trái sáng trước, không dùng để báo đổi chữ'}, {'khung': 5, 't_hh': 13.55, 'am': 'clock_tick', 'muc': -32, 'ly_do': 'minh họa đồng hồ tai phải sáng sau một nhịp'}, {'khung': 6, 't_hh': 10.7, 'am': 'clock_tick', 'muc': -31, 'ly_do': "hai đồng hồ sáng cùng lúc ở 'giơ bảng hòa'"}, {'khung': 6, 't_hh': 12.6, 'am': 'shimmer', 'muc': -32, 'ly_do': 'viền đĩa mặt hình trái tim sáng lên'}, {'khung': 7, 't_hh': 5.7, 'am': 'downlifter', 'muc': -32, 'ly_do': "nguồn âm đi từ cao xuống thấp ở 'chuyển nguồn từ cao xuống thấp'"}, {'khung': 7, 't_hh': 11.1, 'am': 'blip', 'muc': -34, 'ly_do': 'một ô trong lưới tế bào sáng ở tổ hợp đúng'}, {'khung': 8, 't_hh': 5.4, 'am': 'reveal', 'muc': -29, 'ly_do': "đèn bật lại ở 'bật đèn lên', đối xứng với cảnh tắt đèn ở khung 1"}, {'khung': 8, 't_hh': 9.1, 'am': 'paper', 'muc': -32, 'ly_do': 'tiếng giấy cuối ở mẩu giấy bị móng cú ghim, sau đó để nhạc ngân hết'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
