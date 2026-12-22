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
TEN = 'Hạt ngô bật khỏi chảo trước hay sau tiếng nổ?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {}
DAN_CHU = {1: [['tc', 'word', 'FFD36B', 'Thử làm người ghép tiếng|cho một đoạn phim quay'], ['tc', 'word', 'FFD36B', 'chậm hạt ngô nổ nhé.'], ['tc', 'word', 'FFD36B', 'Mình đưa bạn hai bản.'], ['tc', 'word', 'FFD36B', 'Bản thứ nhất, bạn nghe|*tiếng bụp'], ['tc', 'word', 'FFD36B', 'rồi hạt ngô mới nhảy.'], ['tc', 'word', 'FFD36B', 'Bản thứ hai,|hạt ngô nhảy lên,'], ['bc', 'word', 'FFD36B', 'va vào nắp nồi,|lúc ấy mới nghe'], ['bc', 'word', 'FFD36B', '*tiếng bụp.'], ['bc', 'word', 'FFD36B', 'Một trong hai bản|đã bị mình kéo lệch tiếng.'], ['bc', 'word', 'FFD36B', 'Bạn đặt cược vào bản nào?']], 2: [['tc', 'word', 'FFD36B', 'Có một cách phân|xử rất tốn công cho'], ['tc', 'word', 'FFD36B', 'một chuyện tưởng như nhỏ xíu.'], ['tc', 'word', 'FFD36B', 'Hai nhà nghiên cứu đã đặt|máy quay tốc độ cao và micro'], ['tc', 'word', 'FFD36B', 'để theo dõi bắp rang.'], ['tc', 'word', 'FFD36B', 'Chỉ cần tiếng micro lệch|khỏi hình vài khoảnh khắc'], ['tc', 'word', 'FFD36B', 'là ta có thể đổ|oan cho cái nắp nồi.'], ['bc', 'word', 'FFD36B', 'Họ cần bắt cho được|*ba khoảnh khắc'], ['bc', 'word', 'FFD36B', 'mà tai với mắt chúng|ta vẫn thường gộp làm một.'], ['bc', 'word', 'FFD36B', 'Lúc vỏ rách.'], ['bc', 'word', 'FFD36B', 'Lúc tiếng nổ vang lên.'], ['bc', 'word', 'FFD36B', 'Và lúc hạt ngô rời mặt nóng.']], 3: [['tc', 'word', 'FFD36B', 'Trước khi tua chậm,|thử nhặt hạt ngô cứng'], ['tc', 'word', 'FFD36B', 'ngắc nằm lại dưới đáy túi.'], ['tc', 'word', 'FFD36B', 'Có thể hạt ấy|*thiếu nước.'], ['tc', 'word', 'FFD36B', 'Cũng có thể vỏ|nó đã nứt từ trước.'], ['bc', 'word', 'FFD36B', 'Nghe hơi ngược đời,|muốn làm cho một hạt ngô'], ['bc', 'word', 'FFD36B', 'nổ tung thì lúc đầu|lại rất cần cái vỏ'], ['bc', 'word', 'FFD36B', 'của nó thật khó vỡ.']], 4: [['tc', 'word', 'FFD36B', 'Bên trong hạt còn một ít nước.'], ['tc', 'word', 'FFD36B', 'Khi nóng lên,|hơi nước bị giữ lại khiến'], ['tc', 'word', 'FFD36B', '*áp suất tăng.'], ['tc', 'word', 'FFD36B', 'Cùng lúc, phần tinh bột|bên trong mềm dẻo dần.'], ['tc', 'word', 'FFD36B', 'Trong thí nghiệm, đến khoảng|một trăm tám mươi độ C,'], ['bc', 'word', 'FFD36B', 'phần lớn hạt đã nổ.'], ['bc', 'word', 'FFD36B', 'Vừa khi vỏ bục,|áp suất giảm mạnh,'], ['bc', 'word', 'FFD36B', 'nước nóng hóa hơi rất nhanh,|làm khối tinh bột bung ra.']], 5: [['tc', 'word', 'FFD36B', 'Đây rồi.'], ['tc', 'word', 'FFD36B', 'Dừng đúng ở đỉnh|nhọn trên bản ghi âm.'], ['tc', 'word', 'FFD36B', 'Vỏ đang bung ra,|nhưng nhìn xuống'], ['tc', 'word', 'FFD36B', 'dưới chân hạt xem.'], ['tc', 'word', 'FFD36B', 'Nó còn chạm mặt nóng.'], ['bc', 'word', 'FFD36B', 'Thế là loại được tiếng|va vào nắp nồi.'], ['bc', 'word', 'FFD36B', 'Nhóm nghiên cứu cho rằng|chính việc hơi nước bị nén'], ['bc', 'word', 'FFD36B', 'thoát ra đột ngột đã tạo|nên tiếng bụp quen thuộc.']], 6: [['tc', 'word', 'FFD36B', 'Nếu đã nổ rồi|mà vẫn chưa nhảy,'], ['tc', 'word', 'FFD36B', 'cái gì sẽ đẩy nó lên?'], ['tc', 'word', 'FFD36B', 'Hãy nhìn cục trắng đầu|tiên thò ra khỏi vết rách.'], ['tc', 'word', 'FFD36B', 'Nó còn đang nở.'], ['tc', 'word', 'FFD36B', 'Nó vươn xuống, chạm mặt|nóng, tiếp tục duỗi ra.'], ['bc', 'word', 'FFD36B', 'Trong vài khoảnh khắc,|hạt ngô có một'], ['bc', 'word', 'FFD36B', '*cái chân|làm bằng chính'], ['bc', 'word', 'FFD36B', 'phần ruột của mình.']], 7: [['tc', 'word', 'FFD36B', 'Giống như người đang khuỵu|gối rồi đạp chân'], ['tc', 'word', 'FFD36B', 'xuống sàn để bật lên,|phần tinh bột ấy tì xuống,'], ['tc', 'word', 'FFD36B', 'mặt bên dưới đẩy ngược trở lại.'], ['tc', 'word', 'FFD36B', 'Nếu chân chống lệch sang|một bên, hạt còn có thể'], ['bc', 'word', 'FFD36B', '*lộn cả vòng|trên không.'], ['bc', 'word', 'FFD36B', 'Đến lúc nó rơi xuống,|cái chân đã hòa lẫn'], ['bc', 'word', 'FFD36B', 'vào đám bắp trắng xốp.']], 8: [['tc', 'word', 'FFD36B', 'Vậy bản thứ nhất giữ đúng|thứ tự của lần quay này.'], ['tc', 'word', 'FFD36B', 'Nghe tiếng bụp,|hãy dừng phim.'], ['tc', 'word', 'FFD36B', 'Bạn đã bỏ lỡ khoảnh|khắc cái vỏ chịu thua.'], ['bc', 'word', 'FFD36B', 'Nhưng nếu kịp nhìn|ngay sát đáy hạt ngô,'], ['bc', 'word', 'FFD36B', 'bạn vẫn còn nguyên một cú|*nhào lộn'], ['bc', 'word', 'FFD36B', 'để xem.']]}
GIU_CUM = {1: ['hạt ngô'], 2: ['độ cao', 'tốc độ', 'hạt ngô', 'có thể'], 3: ['hạt ngô', 'có thể'], 4: ['độ C', 'áp suất', 'tinh bột'], 5: [], 6: ['hạt ngô'], 7: ['tinh bột', 'có thể'], 8: ['hạt ngô']}
CANH = [
    (1, 'Hạt ngô trên chảo dưới nắp vòm', khung1, 18.783333333333335, False, False),
    (2, 'Máy quay cùng micro hướng vào hạt', khung2, 24.5, 0.18, False),
    (3, 'Hạt chắc nguyên vỏ', khung3, 14.733333333333333, 0.18, False),
    (4, 'Mặt cắt hạt có giọt nước', khung4, 18.5, 0.18, False),
    (5, 'Hạt sát mặt chảo và đường ghi âm', khung5, 17.25, 0.18, False),
    (6, 'Vết nứt ở đáy hạt', khung6, 16.133333333333333, 0.18, False),
    (7, 'Người khuỵu gối cạnh hạt ngô', khung7, 16.583333333333332, 0.18, False),
    (8, 'Chiếu lại một hạt trước lúc vỡ', khung8, 13.633333333333333, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 6.78, 'am': 'pop', 'muc': -31, 'ly_do': 'Bản đầu bụp lúc hạt còn trên mặt chảo'}, {'khung': 1, 't_hh': 13.28, 'am': 'pop', 'muc': -31, 'ly_do': 'Bản ghép lệch đợi hạt va nắp mới nghe bụp'}, {'khung': 2, 't_hh': 5.54, 'am': 'monitor_beep', 'muc': -36, 'ly_do': 'Đồng bộ máy quay và đường thu'}, {'khung': 4, 't_hh': 13.16, 'am': 'pop', 'muc': -34, 'ly_do': 'Vỏ bục rồi hơi thoát'}, {'khung': 5, 't_hh': 2.37, 'am': 'pop', 'muc': -35, 'ly_do': 'Mốc dừng đỉnh âm lúc chân còn chạm chảo'}, {'khung': 7, 't_hh': 9.36, 'am': 'swish', 'muc': -35, 'ly_do': 'Cú lộn trên không'}, {'khung': 8, 't_hh': 3.88, 'am': 'pop', 'muc': -31, 'ly_do': 'Phát lại đúng khoảnh khắc trước cú giậm'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
