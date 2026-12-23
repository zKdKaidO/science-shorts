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
TEN = 'Trứng cá chia đôi, sao lòng đỏ vẫn nguyên?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Có một quả trứng cá và hai người ngồi đếm tế bào. Người nhìn từ trên xuống bảo “Hai rồi!” Người nhìn ngang chỉ vào khối tròn bên dưới, bảo “Vẫn còn nguyên đây mà!” Nếu là bạn, bạn sẽ đặt nét bút chia đôi quả trứng ở đâu?', 0.0, 14.25)], 2: [('Thử lấy bút vẽ tiếp cái rãnh ở giữa nhé. Nếu cứ kéo một đường thẳng xuống tận đáy, bạn sẽ được hai nửa quả trứng rất đẹp. Mỗi nửa có một phần lòng đỏ. Bây giờ cho hình chạy tiếp. Đến sát lòng đỏ, đường chia lại dừng. Nó dừng đúng chỗ ấy vì sao?', 0.0, 15.783333333333333)], 3: [('Đây là trứng cá ngựa vằn vừa thụ tinh. Khối tròn chiếm gần hết quả trứng là phần lòng đỏ, còn gọi là noãn hoàng. Đó là kho thức ăn của phôi. Bạn nhìn lên trên một chút. Có một cái chóp trong veo, nom như giọt nước đọng trên quả nho. Chính chóp ấy đang chia đôi.', 0.0, 16.583333333333332)], 4: [('Mình từng hình dung tế bào tự chia giống như lúc mình kéo dây rút miệng túi. Sợi dây chạy một vòng, càng kéo thì cái lỗ ở giữa càng nhỏ. Nhưng thử luồn sợi dây ấy quanh cả quả trứng xem. Siết đến cùng, mình sẽ thắt luôn cả kho thức ăn ở phía dưới.', 0.0, 15.583333333333334)], 5: [('Qua kính hiển vi, các nhà nghiên cứu thấy một sợi dây tí hon hiện ra ở trên chóp. Dây này dệt từ những sợi đạm có thể co lại. Nó chỉ ôm thành một cung. Khi cung ấy co, mặt chóp lõm xuống. Các sợi xung quanh dạt ra, giúp dây bớt bị níu lại. Cái rãnh lan sang hai bên, tới chỗ gặp lòng đỏ.', 0.0, 18.416666666666668)], 6: [('Giờ đến đoạn dễ bỏ lỡ nhất. Cứ nhìn miệng rãnh, bạn sẽ thấy nó gần như đứng yên rồi. Nhưng thử xoay sang nhìn mặt cắt. Có một đường rất mảnh ở đáy rãnh vẫn đang dài dần xuống dưới. Lúc này, rãnh ở trên mặt gần như đã tạo xong. Đến lượt cái vách phía dưới lớn lên.', 0.0, 16.85)], 7: [('Bạn dựng hai bàn tay đối diện nhau, cho mấy đầu ngón tay chạm trước. Giờ áp dần hai bàn tay vào nhau, từ đầu ngón xuống đến cổ tay. Bạn thấy chỗ hai bàn tay dính sát cứ dài ra chứ? Hai bên màng ở đáy rãnh cũng gập vào, gặp nhau rồi bám lấy nhau, tạo thành một vách ngăn ngày càng sâu.', 0.0, 18.316666666666666)], 8: [('Quay lại hai góc máy lúc đầu. Bây giờ, nếu mình hỏi có mấy phần, bạn phải hỏi lại mình đang đếm cái gì. Đếm những tế bào vừa hình thành trên chóp, có hai. Đếm kho thức ăn dưới chân chúng, vẫn chỉ có một. Thế nên, muốn vẽ đúng đường chia đôi, bạn chỉ cần nhấc bút lên sớm một chút.', 0.0, 17.45)]}
DAN_CHU = {1: [['tl', 'word', '87F5E4', 'Có một quả trứng cá|và hai người ngồi đếm tế bào.'], ['tl', 'word', '87F5E4', 'Người nhìn từ trên xuống bảo|*“Hai rồi!”'], ['tl', 'word', '87F5E4', 'Người nhìn ngang chỉ|vào khối tròn bên dưới,'], ['tl', 'word', '87F5E4', 'bảo “Vẫn còn nguyên đây mà!”'], ['tl', 'word', '87F5E4', 'Nếu là bạn,|bạn sẽ đặt nét bút'], ['tl', 'word', '87F5E4', 'chia đôi quả trứng ở đâu?']], 2: [['tc', 'word', 'FFDB83', 'Thử lấy bút vẽ tiếp|cái rãnh ở giữa nhé.'], ['tc', 'word', 'FFDB83', 'Nếu cứ kéo một đường|thẳng xuống tận đáy,'], ['tc', 'word', 'FFDB83', 'bạn sẽ được hai|nửa quả trứng rất đẹp.'], ['tc', 'word', 'FFDB83', 'Mỗi nửa có một phần lòng đỏ.'], ['tc', 'word', 'FFDB83', 'Bây giờ cho hình chạy tiếp.'], ['tc', 'word', 'FFDB83', 'Đến sát lòng đỏ,|đường chia lại'], ['tc', 'word', 'FFDB83', '*dừng.'], ['tc', 'word', 'FFDB83', 'Nó|*dừng'], ['tc', 'word', 'FFDB83', 'đúng chỗ ấy vì sao?']], 3: [['tl', 'word', '87F5E4', 'Đây là trứng cá|ngựa vằn vừa thụ tinh.'], ['tl', 'word', '87F5E4', 'Khối tròn chiếm gần hết|quả trứng là phần lòng đỏ,'], ['tl', 'word', '87F5E4', 'còn gọi là|*noãn hoàng.'], ['tl', 'word', '87F5E4', 'Đó là kho thức ăn của phôi.'], ['tl', 'word', '87F5E4', 'Bạn nhìn lên trên một chút.'], ['tl', 'word', '87F5E4', 'Có một cái chóp trong veo,|nom như giọt nước'], ['tl', 'word', '87F5E4', 'đọng trên quả nho.'], ['tl', 'word', '87F5E4', 'Chính chóp ấy đang chia đôi.']], 4: [['bc', 'word', 'FFDB83', 'Mình từng hình dung tế bào|tự chia giống như lúc'], ['bc', 'word', 'FFDB83', 'mình kéo dây rút miệng túi.'], ['bc', 'word', 'FFDB83', 'Sợi dây chạy|*một vòng,'], ['bc', 'word', 'FFDB83', 'càng kéo thì cái|lỗ ở giữa càng nhỏ.'], ['bc', 'word', 'FFDB83', 'Nhưng thử luồn sợi dây ấy|quanh cả quả trứng xem.'], ['bc', 'word', 'FFDB83', 'Siết đến cùng,|mình sẽ thắt luôn cả'], ['bc', 'word', 'FFDB83', 'kho thức ăn ở phía dưới.']], 5: [['tc', 'word', '87F5E4', 'Qua kính hiển vi,|các nhà nghiên cứu thấy'], ['tc', 'word', '87F5E4', 'một sợi dây tí hon|hiện ra ở trên chóp.'], ['tc', 'word', '87F5E4', 'Dây này dệt từ những sợi đạm|có thể co lại.'], ['tc', 'word', '87F5E4', 'Nó chỉ ôm thành|*một cung.'], ['tc', 'word', '87F5E4', 'Khi cung ấy co,|mặt chóp lõm xuống.'], ['tc', 'word', '87F5E4', 'Các sợi xung quanh dạt ra,|giúp dây bớt bị níu lại.'], ['tc', 'word', '87F5E4', 'Cái rãnh lan sang hai bên,|tới chỗ gặp lòng đỏ.']], 6: [['tr', 'word', 'FFDB83', 'Giờ đến đoạn dễ bỏ lỡ nhất.'], ['tr', 'word', 'FFDB83', 'Cứ nhìn miệng rãnh,|bạn sẽ thấy nó gần như'], ['tc', 'word', 'FFDB83', '*đứng yên rồi.', [515, 339]], ['tc', 'word', 'FFDB83', 'Nhưng thử xoay', [515, 339]], ['tc', 'word', 'FFDB83', 'sang nhìn mặt cắt.', [515, 339]], ['tc', 'word', 'FFDB83', 'Có một đường rất mảnh', [515, 339]], ['tc', 'word', 'FFDB83', 'ở đáy rãnh vẫn', [515, 339]], ['tc', 'word', 'FFDB83', 'đang dài dần xuống dưới.', [515, 339]], ['tr', 'word', 'FFDB83', 'Lúc này, rãnh ở trên|mặt gần như đã tạo xong.'], ['tr', 'word', 'FFDB83', 'Đến lượt cái vách|phía dưới lớn lên.']], 7: [['tc', 'word', '87F5E4', 'Bạn dựng hai bàn tay|đối diện nhau, cho mấy'], ['tc', 'word', '87F5E4', 'đầu ngón tay chạm trước.'], ['tc', 'word', '87F5E4', 'Giờ áp dần hai|bàn tay vào nhau,'], ['tc', 'word', '87F5E4', 'từ đầu ngón xuống đến cổ tay.'], ['tc', 'word', '87F5E4', 'Bạn thấy chỗ hai bàn tay|dính sát cứ dài ra chứ?'], ['tc', 'word', '87F5E4', 'Hai bên màng ở đáy rãnh|cũng gập vào, gặp nhau rồi'], ['tc', 'word', '87F5E4', '*bám lấy nhau,|tạo thành một vách'], ['tc', 'word', '87F5E4', 'ngăn ngày càng sâu.']], 8: [['tl', 'word', 'FFDB83', 'Quay lại hai góc máy lúc đầu.'], ['tl', 'word', 'FFDB83', 'Bây giờ,|nếu mình hỏi có mấy phần,'], ['tl', 'word', 'FFDB83', 'bạn phải hỏi lại mình|đang đếm cái gì.'], ['tl', 'word', 'FFDB83', 'Đếm những tế bào vừa hình|thành trên chóp, có hai.'], ['tl', 'word', 'FFDB83', 'Đếm kho thức ăn dưới|chân chúng, vẫn chỉ có'], ['tl', 'word', 'FFDB83', '*một.'], ['tl', 'word', 'FFDB83', 'Thế nên, muốn vẽ|đúng đường chia đôi,'], ['tl', 'word', 'FFDB83', 'bạn chỉ cần nhấc|bút lên sớm một chút.']]}
GIU_CUM = {1: ['quả trứng', 'tế bào'], 2: ['lòng đỏ'], 3: ['noãn hoàng', 'ngựa vằn'], 4: ['dây rút', 'tế bào'], 5: ['sợi đạm', 'có thể'], 6: ['miệng rãnh', 'mặt cắt'], 7: ['bàn tay', 'đầu ngón'], 8: ['tế bào', 'kho thức ăn']}
CANH = [
    (1, 'Hai góc máy', khung1, 14.25, False, False),
    (2, 'Nét bút thừa', khung2, 15.783333333333333, 0.18, False),
    (3, 'Giọt trên quả nho', khung3, 16.583333333333332, 0.18, False),
    (4, 'Sợi dây của túi', khung4, 15.583333333333334, 0.18, False),
    (5, 'Cung co lại', khung5, 18.416666666666668, 0.18, False),
    (6, 'Miệng rãnh đứng yên', khung6, 16.85, 0.18, False),
    (7, 'Hai bàn tay', khung7, 18.316666666666666, 0.18, False),
    (8, 'Đặt bút lại', khung8, 17.45, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'nhe_nhang', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 3.34, 'am': 'tick', 'muc': -33, 'ly_do': 'Khóa hai khung hình của cùng một thời điểm'}, {'khung': 2, 't_hh': 3.34, 'am': 'suck', 'muc': -33, 'ly_do': 'Trên bản vẽ, nét đứt thử đi xuyên khối vàng'}, {'khung': 3, 't_hh': 7.9, 'am': 'shimmer', 'muc': -33, 'ly_do': 'Từ ảnh hiển vi thật ở Hình 1, nối sang mặt cắt vẽ theo đường biên'}, {'khung': 4, 't_hh': 5.22, 'am': 'tick', 'muc': -33, 'ly_do': 'Thu miệng một chiếc túi vải'}, {'khung': 5, 't_hh': 8.96, 'am': 'riser', 'muc': -33, 'ly_do': 'Hai đầu cung lan về rìa chóp'}, {'khung': 6, 't_hh': 9.52, 'am': 'tick', 'muc': -33, 'ly_do': 'Dùng cặp ảnh ở Hình 6 của [1] nếu đủ quyền'}, {'khung': 7, 't_hh': 4.68, 'am': 'pop', 'muc': -33, 'ly_do': 'Hai bàn tay chạm đầu ngón rồi áp dần xuống'}, {'khung': 8, 't_hh': 8.32, 'am': 'ding', 'muc': -33, 'ly_do': 'Lặp cú mở, bút vẽ lại lần nữa rồi nhấc lên ở chỗ tiếp giáp'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
