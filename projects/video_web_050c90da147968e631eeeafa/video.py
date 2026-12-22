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
TEN = 'Chân tắc kè dính chặt như thế, làm sao nó đi được bước thứ hai?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Giả sử bạn vừa phát minh ra một đôi găng tay giúp người đeo bám chặt vào trần nhà. Bạn đeo thử, áp cả hai tay lên trần. Thành công. Rồi bạn nhận ra một vấn đề khá lớn. Bây giờ làm sao gỡ một tay ra để bò về phía cái thang?', 0.0, 14.35)], 2: [('Con tắc kè phải giải bài toán ấy ở mỗi bước chân. Nó cần bám đủ chắc để đỡ cả người. Nhưng nhìn kỹ lúc chạy, bạn có thấy nó dừng lại lấy đà giật chân bao giờ không? Muốn bắt chước đôi găng tay của nó, có lẽ nên bắt đầu bằng việc đo xem một ngón chân nhả ra thế nào.', 0.0, 17.483333333333334)], 3: [('Một nhóm nghiên cứu đã đi xa hơn thế. Họ lấy riêng một sợi lông ở dưới ngón chân tắc kè để đo lực. Chỉ một sợi thôi. Hãy hình dung cầm một cây chổi, tách lấy đúng một sợi. Rồi soi kỹ đầu sợi ấy, bạn lại thấy cả một cây chổi nữa. Tận cùng mỗi nhánh là một miếng dẹt tí hon. Giờ việc đầu tiên là làm sao cho sợi ấy chịu dính vào dụng cụ đo.', 0.0, 22.433333333333334)], 4: [('Nếu bạn nghĩ cứ ấn thẳng xuống rồi kéo lên là biết nó dính chặt đến đâu, kết quả có thể làm bạn thất vọng. Mấu chốt nằm ở một động tác nhỏ xíu. Cho sợi chạm mặt đo, ấn nhẹ, rồi kéo rê một đoạn cực ngắn theo chiều thích hợp. Lúc này, khả năng bám mới tăng lên rõ rệt.', 0.0, 17.55)], 5: [('Cứ hình dung đặt một chiếc thìa nằm nghiêng trên bàn. Lúc đầu chỉ có cạnh thìa chạm bàn. Hạ những đầu dẹt vào đúng tư thế, nhiều phần bề mặt có thể đến gần nhau hơn. Ở cự ly rất nhỏ ấy, lực hút yếu giữa các phân tử, gọi là lực van der Waals, bắt đầu giúp ích cho bàn chân.', 0.0, 18.0)], 6: [('Thế còn chiều ngược lại? Người ta cho sợi lông bám vào một sợi dây nhôm mảnh. Kéo, dây nhôm cong theo. Thay đổi góc nâng của sợi lông, nó bỗng rời ra. Trong phép đo này, điều ấy thường xảy ra khi góc giữa thân sợi và bề mặt lên đến khoảng ba mươi độ.', 0.0, 16.666666666666668)], 7: [('Quay về con tắc kè. Khi đặt chân, nó đưa cả đám đầu sợi vào tư thế bám. Muốn nhấc lên, nó cuộn ngón như khi bạn bóc một miếng băng dính từ mép. Góc của từng nhóm sợi lần lượt thay đổi. Con vật có thể nhả chúng ra từng phần thay vì thắng tất cả cùng lúc.', 0.0, 16.633333333333333)], 8: [('Vậy bản vẽ đôi găng tay đầu phim còn thiếu một nét. Phải cho đầu ngón cuộn được. Để treo mình trên trần, ta cần một bề mặt biết bám. Để đi được bước thứ hai, phải làm chủ đúng khoảnh khắc nó chịu buông.', 0.0, 13.283333333333333)]}
DAN_CHU = {1: [['tc', 'word', 'CDFB79', 'Giả sử bạn vừa phát|minh ra một đôi'], ['tc', 'word', 'CDFB79', 'găng tay giúp người đeo|*bám chặt'], ['tc', 'word', 'CDFB79', 'vào trần nhà.'], ['tc', 'word', 'CDFB79', 'Bạn đeo thử,|áp cả hai tay lên trần.'], ['bc', 'word', 'CDFB79', 'Thành công.'], ['bc', 'word', 'CDFB79', 'Rồi bạn nhận ra|một vấn đề khá lớn.'], ['bc', 'word', 'CDFB79', 'Bây giờ làm sao|gỡ một tay ra'], ['bc', 'word', 'CDFB79', 'để bò về phía cái thang?']], 2: [['tc', 'word', 'CDFB79', 'Con tắc kè phải|giải bài toán ấy ở'], ['tc', 'word', 'CDFB79', '*mỗi bước chân.'], ['tc', 'word', 'CDFB79', 'Nó cần bám đủ chắc|để đỡ cả người.'], ['tc', 'word', 'CDFB79', 'Nhưng nhìn kỹ lúc chạy,|bạn có thấy nó dừng lại lấy'], ['bc', 'word', 'CDFB79', 'đà giật chân bao giờ không?'], ['bc', 'word', 'CDFB79', 'Muốn bắt chước đôi|găng tay của nó,'], ['bc', 'word', 'CDFB79', 'có lẽ nên bắt đầu|bằng việc đo xem một ngón'], ['bc', 'word', 'CDFB79', 'chân nhả ra thế nào.']], 3: [['tc', 'word', 'CDFB79', 'Một nhóm nghiên cứu|đã đi xa hơn thế.'], ['tc', 'word', 'CDFB79', 'Họ lấy riêng một sợi|lông ở dưới ngón chân'], ['tc', 'word', 'CDFB79', 'tắc kè để đo lực.'], ['tc', 'word', 'CDFB79', 'Chỉ một sợi thôi.'], ['tc', 'word', 'CDFB79', 'Hãy hình dung cầm một cây|chổi, tách lấy đúng một sợi.'], ['bc', 'word', 'CDFB79', 'Rồi soi kỹ đầu sợi ấy,|bạn lại thấy cả'], ['bc', 'word', 'CDFB79', 'một cây chổi nữa.'], ['bc', 'word', 'CDFB79', 'Tận cùng mỗi nhánh là|một miếng dẹt tí hon.'], ['bc', 'word', 'CDFB79', 'Giờ việc đầu tiên là|làm sao cho sợi ấy'], ['bc', 'word', 'CDFB79', 'chịu dính vào dụng cụ đo.']], 4: [['tc', 'word', 'CDFB79', 'Nếu bạn nghĩ cứ ấn|thẳng xuống rồi kéo lên là'], ['tc', 'word', 'CDFB79', 'biết nó dính chặt đến đâu,|kết quả có thể'], ['tc', 'word', 'CDFB79', 'làm bạn thất vọng.'], ['tc', 'word', 'CDFB79', 'Mấu chốt nằm|ở một động tác nhỏ xíu.'], ['bc', 'word', 'CDFB79', 'Cho sợi chạm mặt đo,|*ấn nhẹ,'], ['bc', 'word', 'CDFB79', 'rồi kéo rê một đoạn|cực ngắn theo chiều thích hợp.'], ['bc', 'word', 'CDFB79', 'Lúc này, khả năng bám|mới tăng lên rõ rệt.']], 5: [['tc', 'word', 'CDFB79', 'Cứ hình dung đặt một chiếc|thìa nằm nghiêng trên bàn.'], ['tc', 'word', 'CDFB79', 'Lúc đầu chỉ có|cạnh thìa chạm bàn.'], ['tc', 'word', 'CDFB79', 'Hạ những đầu dẹt|vào đúng tư thế,'], ['tc', 'word', 'CDFB79', 'nhiều phần bề mặt|có thể đến gần nhau hơn.'], ['bc', 'word', 'CDFB79', 'Ở cự ly rất nhỏ ấy,|lực hút yếu giữa'], ['bc', 'word', 'CDFB79', 'các phân tử, gọi là lực|*van der Waals,'], ['bc', 'word', 'CDFB79', 'bắt đầu giúp ích cho bàn chân.']], 6: [['tc', 'word', 'CDFB79', 'Thế còn chiều ngược lại?'], ['tc', 'word', 'CDFB79', 'Người ta cho sợi lông bám|vào một sợi dây nhôm mảnh.'], ['tc', 'word', 'CDFB79', 'Kéo, dây nhôm cong theo.'], ['tc', 'word', 'CDFB79', 'Thay đổi góc nâng của sợi|lông, nó bỗng rời ra.'], ['bc', 'word', 'CDFB79', 'Trong phép đo này,|điều ấy thường xảy ra'], ['bc', 'word', 'CDFB79', 'khi góc giữa thân sợi|và bề mặt lên đến khoảng'], ['bc', 'word', 'CDFB79', '*ba mươi độ.']], 7: [['tc', 'word', 'CDFB79', 'Quay về con tắc kè.'], ['tc', 'word', 'CDFB79', 'Khi đặt chân,|nó đưa cả đám đầu'], ['tc', 'word', 'CDFB79', 'sợi vào tư thế bám.'], ['tc', 'word', 'CDFB79', 'Muốn nhấc lên,|nó cuộn ngón như'], ['tc', 'word', 'CDFB79', 'khi bạn bóc một miếng|băng dính từ mép.'], ['bc', 'word', 'CDFB79', 'Góc của từng nhóm|sợi lần lượt thay đổi.'], ['bc', 'word', 'CDFB79', 'Con vật có thể nhả chúng ra|*từng phần'], ['bc', 'word', 'CDFB79', 'thay vì thắng tất cả cùng lúc.']], 8: [['tc', 'word', 'CDFB79', 'Vậy bản vẽ đôi găng tay|đầu phim còn thiếu một nét.'], ['tc', 'word', 'CDFB79', 'Phải cho đầu ngón cuộn được.'], ['tc', 'word', 'CDFB79', 'Để treo mình trên trần,|ta cần một bề mặt biết bám.'], ['bc', 'word', 'CDFB79', 'Để đi được bước thứ hai,|phải làm chủ'], ['bc', 'word', 'CDFB79', 'đúng khoảnh khắc nó|*chịu buông.']]}
GIU_CUM = {1: [], 2: ['tắc kè'], 3: ['tắc kè'], 4: ['có thể'], 5: ['bề mặt', 'có thể'], 6: ['bề mặt'], 7: ['tắc kè', 'có thể'], 8: ['bề mặt']}
CANH = [
    (1, 'Găng tay đang bám trần', khung1, 14.35, False, False),
    (2, 'Tắc kè với ngón xòe', khung2, 17.483333333333334, 0.18, False),
    (3, 'Phiến có nhiều sợi ngắn', khung3, 22.433333333333334, 0.18, False),
    (4, 'Hai sợi nghiêng chạm hai mặt đo', khung4, 17.55, 0.18, False),
    (5, 'Đầu dẹt nghiêng cạnh mặt phẳng', khung5, 18.0, 0.18, False),
    (6, 'Thân sợi ở góc nhỏ làm cong dây', khung6, 16.666666666666668, 0.18, False),
    (7, 'Nhiều nhóm đầu sợi bám kính', khung7, 16.633333333333333, 0.18, False),
    (8, 'Hai găng tay trên bản vẽ', khung8, 13.283333333333333, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 11.02, 'am': 'pop', 'muc': -35, 'ly_do': 'Tiếng chạm'}, {'khung': 3, 't_hh': 3.16, 'am': 'swish', 'muc': -35, 'ly_do': 'Âm phóng gần'}, {'khung': 4, 't_hh': 10.96, 'am': 'swish', 'muc': -35, 'ly_do': 'Ma sát rất nhẹ'}, {'khung': 5, 't_hh': 8.82, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Điểm sáng'}, {'khung': 6, 't_hh': 6.82, 'am': 'pop', 'muc': -35, 'ly_do': 'Bật dây'}, {'khung': 7, 't_hh': 5.98, 'am': 'swish', 'muc': -35, 'ly_do': 'Lướt dọc mép'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 0.9833333333333333
KHUNG[1][2].hold_after = 0.7666666666666667
KHUNG[2][2].hold_after = 1.1666666666666667
KHUNG[3][2].hold_after = 1.2166666666666666
KHUNG[4][2].hold_after = 0.7833333333333333
KHUNG[5][2].hold_after = 1.25
KHUNG[6][2].hold_after = 1.1833333333333333
KHUNG[7][2].hold_after = 0.9333333333333333
