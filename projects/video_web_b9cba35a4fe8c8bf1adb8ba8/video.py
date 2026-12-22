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
TEN = 'Muốn thử dù cho Sao Hỏa, sao lại thả từ trên trời Thụy Điển?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Ở miền bắc Thụy Điển có một quả bóng khổng lồ đang kéo một kiện hàng lên trời. Những người đứng dưới đất bỏ công đưa nó lên gần ba mươi cây số, chỉ để cắt cho nó rơi xuống.', 0.0, 10.783333333333333)], 2: [('Bí mật nằm trong hai chiếc túi. Đó là hai chiếc dù được thiết kế cho một nơi cách đây hàng triệu cây số.', 0.0, 6.416666666666667)], 3: [('Sao không thả từ máy bay cho tiện? Mình mượn chiếc ô của bạn một lát. Cầm ô đứng yên trong phòng, tay bạn chẳng thấy bị kéo mấy. Đưa cùng chiếc ô ra trước luồng gió, bàn tay lập tức phải giữ chặt hơn. Muốn hãm một vật đang rơi, cái dù cần đẩy vào không khí trên đường đi.', 0.0, 16.983333333333334)], 4: [('Bây giờ cho hai chiếc dù giống nhau đi qua không khí với cùng tốc độ. Ở nơi khí loãng, mỗi giây chiếc dù gặp ít phân tử khí hơn để đẩy sang bên. Lực cản vì thế cũng nhỏ đi. Ngay gần bề mặt Sao Hỏa, mật độ khí chỉ cỡ một phần trăm so với không khí ngang mực biển ở Trái Đất.', 0.0, 17.133333333333333)], 5: [('Trên Trái Đất, cứ lên cao thì không khí cũng loãng dần. Trong lần thử này, quả bóng đưa mô hình lên khoảng hai mươi chín cây số. Tách khỏi bóng, nó còn rơi tự do chừng hai mươi giây, nhanh gần bằng âm thanh. Nhóm kỹ sư cần cả hai thứ cùng lúc, đúng độ loãng của khí và tốc độ thích hợp khi dù bắt đầu bung.', 0.0, 19.25)], 6: [('Chiếc dù chính đầu tiên bung ra rộng mười lăm mét. Sau khi mô hình đã chậm đi, mới đến lượt tán thứ hai rộng ba mươi lăm mét. Thử tưởng tượng hai vòng tròn mình vừa vẽ trên sân. Đường kính tán sau lớn hơn gấp đôi, diện tích hình tròn tương ứng còn lớn hơn gấp năm. Khi tốc độ đã giảm, diện tích lớn giúp nó tiếp tục đón được nhiều khí.', 0.0, 21.766666666666666)], 7: [('Còn một chi tiết bạn dễ bỏ qua nếu quay phim từ quá xa. Mỗi chiếc dù lớn lại có một chiếc dù nhỏ đi trước để kéo nó ra khỏi túi. Chỉ riêng bộ dây của tán thứ hai đã dài tổng cộng hơn bốn cây số. Làm sao để cả đám dây ấy đi ra đúng thứ tự, không vướng, cũng là việc cần xem trong lần thả thật.', 0.0, 18.683333333333334)], 8: [('Tới khi mô hình chạm đất, nó vẫn ở Thụy Điển. Chuyến hạ cánh trên Sao Hỏa còn cần cả tấm chắn nhiệt và hệ động cơ hãm ở chặng cuối. Nhưng có một đoạn ngắn của hành trình ấy đã được thử ngay trên trời nhà mình. Muốn biết cái dù gặp gì ở xa đến thế, người ta đã đưa nó lên cao, rồi đợi đúng lúc rơi đủ nhanh.', 0.0, 19.25)]}
DAN_CHU = {1: [['bc', 'word', 'FFDE91', 'Ở miền bắc Thụy Điển|có một quả bóng'], ['bc', 'word', 'FFDE91', 'khổng lồ đang kéo|một kiện hàng lên trời.'], ['bc', 'word', 'FFDE91', 'Những người đứng dưới đất|bỏ công đưa nó lên'], ['bc', 'word', 'FFDE91', 'gần ba mươi cây số,|chỉ để cắt cho nó'], ['bc', 'word', 'FFDE91', '*rơi xuống.']], 2: [['tc', 'word', 'FFD494', 'Bí mật nằm trong|*hai chiếc túi.'], ['tc', 'word', 'FFD494', 'Đó là hai chiếc dù|được thiết kế cho một nơi'], ['tc', 'word', 'FFD494', 'cách đây hàng triệu cây số.']], 3: [['tc', 'word', '8DE6FF', 'Sao không thả|từ máy bay cho tiện?'], ['tc', 'word', '8DE6FF', 'Mình mượn chiếc ô|của bạn một lát.'], ['tc', 'word', '8DE6FF', 'Cầm ô đứng yên trong phòng,|tay bạn chẳng'], ['tc', 'word', '8DE6FF', 'thấy bị kéo mấy.'], ['tc', 'word', '8DE6FF', 'Đưa cùng chiếc ô|ra trước luồng gió,'], ['bc', 'word', '8DE6FF', 'bàn tay lập tức phải|*giữ chặt'], ['bc', 'word', '8DE6FF', 'hơn.'], ['bc', 'word', '8DE6FF', 'Muốn hãm một vật đang rơi,|cái dù cần đẩy vào'], ['bc', 'word', '8DE6FF', 'không khí trên đường đi.']], 4: [['tc', 'word', 'FFDE91', 'Bây giờ cho hai chiếc|dù giống nhau đi qua'], ['tc', 'word', 'FFDE91', 'không khí với cùng tốc độ.'], ['tc', 'word', 'FFDE91', 'Ở nơi khí loãng,|mỗi giây chiếc dù gặp'], ['tc', 'word', 'FFDE91', '*ít phân tử|khí hơn để đẩy sang bên.'], ['tc', 'word', 'FFDE91', 'Lực cản vì thế cũng nhỏ đi.'], ['tc', 'word', 'FFDE91', 'Ngay gần bề mặt Sao Hỏa,|mật độ khí chỉ cỡ'], ['tc', 'word', 'FFDE91', 'một phần trăm so với không khí|ngang mực biển ở Trái Đất.']], 5: [['bc', 'word', 'A3E9FF', 'Trên Trái Đất, cứ lên cao|thì không khí cũng loãng dần.'], ['bc', 'word', 'A3E9FF', 'Trong lần thử này,|quả bóng đưa mô hình lên'], ['bc', 'word', 'A3E9FF', 'khoảng hai mươi chín cây số.'], ['bc', 'word', 'A3E9FF', 'Tách khỏi bóng,|nó còn rơi tự do'], ['bc', 'word', 'A3E9FF', 'chừng hai mươi giây,|nhanh gần bằng âm thanh.'], ['bc', 'word', 'A3E9FF', 'Nhóm kỹ sư cần cả hai thứ|*cùng lúc,'], ['bc', 'word', 'A3E9FF', 'đúng độ loãng của khí|và tốc độ thích hợp'], ['bc', 'word', 'A3E9FF', 'khi dù bắt đầu bung.']], 6: [['tc', 'word', 'FFCF88', 'Chiếc dù chính đầu tiên|bung ra rộng mười lăm mét.|Sau khi mô hình đã chậm đi,'], ['tc', 'word', 'FFCF88', 'mới đến lượt tán thứ'], ['tc', 'word', 'FFCF88', 'hai rộng ba mươi lăm mét.'], ['tc', 'word', 'FFCF88', 'Thử tưởng tượng hai vòng|tròn mình vừa vẽ trên sân.'], ['tc', 'word', 'FFCF88', 'Đường kính tán sau lớn|hơn gấp đôi, diện tích'], ['tc', 'word', 'FFCF88', 'hình tròn tương ứng còn|*lớn hơn gấp năm.'], ['tc', 'word', 'FFCF88', 'Khi tốc độ đã giảm,|diện tích lớn giúp nó'], ['tc', 'word', 'FFCF88', 'tiếp tục đón được nhiều khí.']], 7: [['bc', 'word', '9DEEFF', 'Còn một chi tiết|bạn dễ bỏ qua'], ['bc', 'word', '9DEEFF', 'nếu quay phim từ quá xa.'], ['bc', 'word', '9DEEFF', 'Mỗi chiếc dù lớn lại có|một chiếc dù nhỏ đi trước'], ['bc', 'word', '9DEEFF', 'để kéo nó ra khỏi túi.'], ['bc', 'word', '9DEEFF', 'Chỉ riêng bộ dây của tán|thứ hai đã dài tổng'], ['bc', 'word', '9DEEFF', 'cộng hơn bốn cây số.'], ['bc', 'word', '9DEEFF', 'Làm sao để cả|đám dây ấy đi ra'], ['bc', 'word', '9DEEFF', '*đúng thứ tự,|không vướng, cũng là việc'], ['bc', 'word', '9DEEFF', 'cần xem trong lần thả thật.']], 8: [['tc', 'word', 'FFDC93', 'Tới khi mô hình chạm đất,|nó vẫn ở Thụy Điển.'], ['tc', 'word', 'FFDC93', 'Chuyến hạ cánh trên|Sao Hỏa còn cần cả'], ['tc', 'word', 'FFDC93', 'tấm chắn nhiệt và hệ|động cơ hãm ở chặng cuối.'], ['tc', 'word', 'FFDC93', 'Nhưng có một đoạn ngắn|của hành trình ấy đã được thử'], ['tc', 'word', 'FFDC93', 'ngay trên trời nhà mình.'], ['tc', 'word', 'FFDC93', 'Muốn biết cái dù gặp|gì ở xa đến thế,'], ['tc', 'word', 'FFDC93', 'người ta đã đưa nó lên cao,|rồi đợi đúng lúc rơi'], ['tc', 'word', 'FFDC93', '*đủ nhanh.']]}
GIU_CUM = {1: ['Thụy Điển', 'quả bóng'], 2: ['chiếc dù'], 3: ['máy bay', 'luồng gió'], 4: ['Sao Hỏa', 'Trái Đất', 'mật độ', 'tốc độ', 'bề mặt'], 5: ['Trái Đất', 'rơi tự do', 'âm thanh', 'tốc độ'], 6: ['mười lăm mét', 'diện tích', 'tốc độ', 'đường kính'], 7: ['chiếc dù nhỏ', 'bốn cây số'], 8: ['Thụy Điển', 'Sao Hỏa']}
CANH = [
    (1, 'Khí cầu tầng cao và kiện thử', khung1, 10.783333333333333, False, False),
    (2, 'Cặp túi chứa vải và dây', khung2, 6.416666666666667, 0.18, False),
    (3, 'Ô cong có cán móc trước luồng khí', khung3, 16.983333333333334, 0.18, False),
    (4, 'Hai tán có cùng hình và tốc độ', khung4, 17.133333333333333, 0.18, False),
    (5, 'Cột khí quyển và khoang rơi', khung5, 19.25, 0.18, False),
    (6, 'Hai tán dù và hình chiếu trên sân', khung6, 21.766666666666666, 0.18, False),
    (7, 'Dù mồi và túi vải may quai', khung7, 18.683333333333334, 0.18, False),
    (8, 'Điểm chạm đất và hành trình khí cầu', khung8, 19.25, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': 'gio', 'sfx': {'cue': [{'khung': 1, 't_hh': 9.07, 'am': 'swish', 'muc': -35, 'ly_do': 'Dây tách khỏi quả bóng'}, {'khung': 2, 't_hh': 2.3, 'am': 'paper', 'muc': -35, 'ly_do': 'Vải hé dưới quai'}, {'khung': 3, 't_hh': 8.91, 'am': 'whoosh', 'muc': -35, 'ly_do': 'Gió lùa vào ô'}, {'khung': 4, 't_hh': 5.4, 'am': 'swish', 'muc': -35, 'ly_do': 'Khí thưa dần'}, {'khung': 5, 't_hh': 7.79, 'am': 'swish', 'muc': -35, 'ly_do': 'Tách khoang khỏi dây'}, {'khung': 5, 't_hh': 10.4, 'am': 'riser', 'muc': -35, 'ly_do': 'Không khí lướt nhanh'}, {'khung': 6, 't_hh': 1.64, 'am': 'thud', 'muc': -35, 'ly_do': 'Tán đầu căng ra'}, {'khung': 6, 't_hh': 7.05, 'am': 'whoosh', 'muc': -35, 'ly_do': 'Dù thứ hai mở'}, {'khung': 6, 't_hh': 9.1, 'am': 'scribble', 'muc': -35, 'ly_do': 'Vạch tròn trên sân'}, {'khung': 7, 't_hh': 6.49, 'am': 'swish', 'muc': -35, 'ly_do': 'Dù nhỏ đi trước'}, {'khung': 7, 't_hh': 15.1, 'am': 'whoosh', 'muc': -35, 'ly_do': 'Dù vành mở'}, {'khung': 8, 't_hh': 1.01, 'am': 'thud', 'muc': -35, 'ly_do': 'Chạm nền tuyết'}, {'khung': 8, 't_hh': 6.34, 'am': 'whoosh', 'muc': -35, 'ly_do': 'Động cơ hãm'}, {'khung': 8, 't_hh': 17.84, 'am': 'swish', 'muc': -35, 'ly_do': 'Nhìn lại khoảnh khắc căng dù'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
