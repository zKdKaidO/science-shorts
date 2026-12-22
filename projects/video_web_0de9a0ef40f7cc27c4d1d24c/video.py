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
TEN = 'Vì sao làm lệch tâm lưới lại giúp ngón tay máy nhận ra chỗ chạm?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Có hai tấm lưới được in ra, một tấm ngay ngắn như trang vở ô vuông, tấm kia thì xiêu vẹo, cái tâm còn bị kéo hẳn lên trên.', 0.0, 7.633333333333334)], 2: [('Bây giờ mình bịt mắt bạn, đặt mấy ngón tay bạn ở mép lưới rồi bí mật ấn vào một chỗ bên trong. Muốn đoán đúng mình vừa ấn vào đâu, bạn xin giữ lại tấm nào?', 0.0, 10.15)], 3: [('Mình sẽ thử trước với tấm lưới rất đều. Ấn ở đây, mấy sợi gần ngón tay võng xuống, kéo theo các sợi bên cạnh. Nếu đặt đầu đo ở rìa, ta có thể nhận ra cả một nhóm tín hiệu thay đổi cùng lúc. Thế là dù chẳng có đầu đo ngay dưới ngón tay, ở tận mép người ta vẫn biết vừa có chuyện xảy ra.', 0.0, 17.6)], 4: [('Biết có người chạm và biết người ta chạm ở đâu là hai câu hỏi khác nhau. Giờ mình dời ngón tay sang một ô có hàng xóm giống hệt ô cũ. Khi nhiều đường truyền trong lưới na ná nhau, một số chỗ chạm có thể để lại những dấu vết khá giống nhau trên các đầu đo. Để phân biệt, mình muốn mỗi vùng có một nét riêng.', 0.0, 19.866666666666667)], 5: [('Bạn nhìn một mạng nhện ngoài vườn mà xem. Tưởng là những vòng tròn đều tăm tắp, nhưng đếm từ tâm lên trên rồi từ tâm xuống dưới, số ô và độ dài đường đi có thể khác nhau khá xa. Đặt một điểm chạm ở gần tâm lệch ấy, rồi thử phía bên kia. Lần này ngay cả những đường nối ngón tay tới khung cũng khác nhau rõ rệt.', 0.0, 20.083333333333332)], 6: [('Một nhóm nghiên cứu đã in cảm biến mềm bằng vật liệu dẫn điện, thử bốn kiểu hình. Một lưới ô vuông, một kiểu có các vòng đều quanh tâm, hai kiểu còn lại lấy cảm hứng từ mạng nhện thật. Họ ấn vào nhiều chỗ rồi cho máy học cách ghép những tín hiệu nó nhận được với vùng vừa bị ấn. Đến lượt kiểm tra, máy phải tự gọi tên vùng ấy.', 0.0, 21.116666666666667)], 7: [('Hai kiểu lấy cảm hứng từ mạng nhện đoán đúng vùng chạm trong hơn chín mươi hai phần trăm số lần thử, tốt hơn cả hai kiểu đều đặn. Mô hình còn cho thấy đặt tâm lệch giúp tạo những mẫu tín hiệu dễ phân biệt. Khi nhóm nghiên cứu cắt đi một số đường nối, lợi thế của các tấm lưới phỏng theo mạng nhện vẫn còn.', 0.0, 19.533333333333335)], 8: [('Giờ mình quấn thử một tấm cảm biến như vậy quanh đầu ngón tay máy. Lúc nhặt một quả nhỏ, nó cần biết quả đang tì vào giữa ngón hay sắp tuột qua mép. Lần tới nhìn một mạng nhện có cái tâm hơi lệch, chắc mình sẽ ngần ngại trước khi kéo nó về giữa. Kéo cho ngay ngắn có khi lại xóa đi dấu riêng của từng chỗ chạm.', 0.0, 19.433333333333334)]}
DAN_CHU = {1: [['tc', 'word', 'AEEBFF', 'Có hai tấm lưới được in ra,|một tấm ngay ngắn'], ['tc', 'word', 'AEEBFF', 'như trang vở ô vuông,|tấm kia thì xiêu vẹo,'], ['tc', 'word', 'AEEBFF', 'cái tâm còn bị|kéo hẳn lên trên.']], 2: [['bc', 'word', 'FFDC97', 'Bây giờ mình bịt mắt bạn,|đặt mấy ngón tay bạn'], ['bc', 'word', 'FFDC97', 'ở mép lưới rồi bí mật|ấn vào một chỗ bên trong.'], ['bc', 'word', 'FFDC97', 'Muốn đoán đúng mình|vừa ấn vào đâu,'], ['bc', 'word', 'FFDC97', 'bạn xin giữ lại|*tấm nào?']], 3: [['tc', 'word', 'AAEAFE', 'Mình sẽ thử trước|với tấm lưới rất đều.'], ['tc', 'word', 'AAEAFE', 'Ấn ở đây, mấy sợi|gần ngón tay võng xuống,'], ['tc', 'word', 'AAEAFE', 'kéo theo các sợi bên cạnh.'], ['tc', 'word', 'AAEAFE', 'Nếu đặt đầu đo ở rìa,|ta có thể nhận ra'], ['tc', 'word', 'AAEAFE', 'cả một nhóm tín hiệu|thay đổi cùng lúc.'], ['tc', 'word', 'AAEAFE', 'Thế là dù chẳng có|đầu đo ngay dưới ngón tay,'], ['tc', 'word', 'AAEAFE', 'ở tận mép người ta vẫn|biết vừa có chuyện xảy ra.']], 4: [['bc', 'word', 'FFCD8A', 'Biết có người chạm và biết|người ta chạm ở đâu'], ['bc', 'word', 'FFCD8A', 'là hai câu hỏi khác nhau.'], ['bc', 'word', 'FFCD8A', 'Giờ mình dời ngón tay|sang một ô có hàng'], ['bc', 'word', 'FFCD8A', 'xóm giống hệt ô cũ.'], ['bc', 'word', 'FFCD8A', 'Khi nhiều đường truyền|trong lưới na ná nhau,'], ['bc', 'word', 'FFCD8A', 'một số chỗ chạm có thể|để lại những dấu vết khá'], ['bc', 'word', 'FFCD8A', 'giống nhau trên các đầu đo.'], ['bc', 'word', 'FFCD8A', 'Để phân biệt,|mình muốn mỗi vùng có một'], ['bc', 'word', 'FFCD8A', '*nét riêng.']], 5: [['tc', 'word', 'FFDF89', 'Bạn nhìn một mạng|nhện ngoài vườn mà xem.'], ['tc', 'word', 'FFDF89', 'Tưởng là những vòng|tròn đều tăm tắp,'], ['tc', 'word', 'FFDF89', 'nhưng đếm từ tâm lên trên|rồi từ tâm xuống dưới,'], ['tc', 'word', 'FFDF89', 'số ô và độ dài đường|đi có thể khác nhau khá xa.'], ['tc', 'word', 'FFDF89', 'Đặt một điểm chạm|ở gần tâm lệch ấy,'], ['tc', 'word', 'FFDF89', 'rồi thử phía bên kia.'], ['tc', 'word', 'FFDF89', 'Lần này ngay cả những đường|nối ngón tay tới khung'], ['tc', 'word', 'FFDF89', 'cũng khác nhau rõ rệt.']], 6: [['tc', 'word', 'A4F3E1', 'Một nhóm nghiên cứu|đã in cảm biến mềm'], ['tc', 'word', 'A4F3E1', 'bằng vật liệu dẫn điện,|thử bốn kiểu hình.'], ['tc', 'word', 'A4F3E1', 'Một lưới ô vuông, một kiểu|có các vòng đều quanh tâm,'], ['tc', 'word', 'A4F3E1', 'hai kiểu còn lại lấy|cảm hứng từ mạng nhện thật.'], ['tc', 'word', 'A4F3E1', 'Họ ấn vào nhiều chỗ|rồi cho máy học cách'], ['tc', 'word', 'A4F3E1', 'ghép những tín hiệu nó nhận|được với vùng vừa bị ấn.'], ['tc', 'word', 'A4F3E1', 'Đến lượt kiểm tra,|máy phải tự gọi tên vùng ấy.']], 7: [['bc', 'word', 'FFDF96', 'Hai kiểu lấy cảm hứng|từ mạng nhện đoán đúng'], ['bc', 'word', 'FFDF96', 'vùng chạm trong hơn chín mươi|hai phần trăm số lần thử,'], ['bc', 'word', 'FFDF96', 'tốt hơn cả hai kiểu đều đặn.'], ['bc', 'word', 'FFDF96', 'Mô hình còn cho thấy đặt|tâm lệch giúp tạo những mẫu'], ['bc', 'word', 'FFDF96', 'tín hiệu dễ phân biệt.'], ['bc', 'word', 'FFDF96', 'Khi nhóm nghiên cứu cắt|đi một số đường nối,'], ['bc', 'word', 'FFDF96', 'lợi thế của các tấm|lưới phỏng theo mạng nhện'], ['bc', 'word', 'FFDF96', '*vẫn còn.']], 8: [['tc', 'word', 'BFEFD7', 'Giờ mình quấn thử|một tấm cảm biến như'], ['tc', 'word', 'BFEFD7', 'vậy quanh đầu ngón tay máy.'], ['tc', 'word', 'BFEFD7', 'Lúc nhặt một quả nhỏ,|nó cần biết quả'], ['tc', 'word', 'BFEFD7', 'đang tì vào giữa ngón|hay sắp tuột qua mép.'], ['tc', 'word', 'BFEFD7', 'Lần tới nhìn một mạng|nhện có cái tâm hơi lệch,'], ['tc', 'word', 'BFEFD7', 'chắc mình sẽ ngần ngại trước|khi kéo nó về giữa.'], ['tc', 'word', 'BFEFD7', 'Kéo cho ngay ngắn có|khi lại xóa đi'], ['tc', 'word', 'BFEFD7', '*dấu riêng|của từng chỗ chạm.']]}
GIU_CUM = {1: ['ô vuông'], 2: ['mép lưới'], 3: ['đầu đo', 'tín hiệu', 'có thể'], 4: ['đầu đo', 'có thể'], 5: ['tâm lệch', 'có thể'], 6: ['bốn kiểu', 'máy học', 'tín hiệu'], 7: ['vùng chạm', 'tâm lệch', 'tín hiệu'], 8: ['ngón tay']}
CANH = [
    (1, 'Hai tấm cảm biến', khung1, 7.633333333333334, False, False),
    (2, 'Trò đoán ô', khung2, 10.15, 0.18, False),
    (3, 'Lưới nhìn ngang', khung3, 17.6, 0.18, False),
    (4, 'Hai lần chạm', khung4, 19.866666666666667, 0.18, False),
    (5, 'Mạng giăng vườn', khung5, 20.083333333333332, 0.18, False),
    (6, 'Bốn tấm in', khung6, 21.116666666666667, 0.18, False),
    (7, 'Kết quả phân vùng', khung7, 19.533333333333335, 0.18, False),
    (8, 'Ngón kẹp mềm', khung8, 19.433333333333334, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 3.91, 'am': 'swish', 'muc': -35, 'ly_do': 'Tấm mạng thứ hai trượt vào'}, {'khung': 2, 't_hh': 4.61, 'am': 'thud', 'muc': -35, 'ly_do': 'Đặt ngón vào vị trí đang che'}, {'khung': 3, 't_hh': 3.86, 'am': 'thud', 'muc': -35, 'ly_do': 'Mặt lưới lõm dưới ngón'}, {'khung': 4, 't_hh': 6.39, 'am': 'thud', 'muc': -35, 'ly_do': 'Đặt vào ô thứ hai'}, {'khung': 5, 't_hh': 5.51, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Lướt qua sợi tơ có giọt'}, {'khung': 6, 't_hh': 2.34, 'am': 'electric_hum', 'muc': -35, 'ly_do': 'Đầu in chạy'}, {'khung': 6, 't_hh': 17.82, 'am': 'blip', 'muc': -35, 'ly_do': 'Sang lượt kiểm tra'}, {'khung': 7, 't_hh': 3.88, 'am': 'reveal', 'muc': -35, 'ly_do': 'Tỉ lệ nhận đúng vùng trong thử nghiệm'}, {'khung': 7, 't_hh': 14.72, 'am': 'swish', 'muc': -35, 'ly_do': 'Ngắt vài đoạn nan'}, {'khung': 8, 't_hh': 4, 'am': 'thud', 'muc': -35, 'ly_do': 'Đầu kẹp chạm trái nhỏ'}, {'khung': 8, 't_hh': 10.17, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Trở về mạng thật ngoài vườn'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
