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
TEN = 'Đang bơi dưới nước, làm sao robot vỗ cánh bay thẳng lên?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Con robot này đang ở dưới nước. Chỉ một lát nữa, nó sẽ lao lên khỏi mặt hồ rồi bay luôn. Bạn thử tìm xem chân vịt của nó giấu ở đâu nhé. Mình xoay hẳn cái bụng lên cho bạn xem. Trống trơn. Đến một đôi chân để đạp nước nó cũng chẳng có.', 0.0, 14.833333333333334)], 2: [('Ý tưởng đến từ những con chim lặn. Nhìn con chim này trên mặt biển, bạn dễ đoán đôi cánh dùng để làm gì. Nhưng khi lặn đuổi cá, nó vẫn vỗ cánh để bơi. Thế là các kỹ sư muốn biết một đôi cánh làm được cả hai việc ấy thì phải có gì đặc biệt.', 0.0, 15.383333333333333)], 3: [('Bạn thử xòe bàn tay, quạt một cái trong không khí. Giờ tưởng tượng làm y hệt như thế khi bàn tay đang chìm trong bể bơi. Muốn quạt nhanh và rộng như cũ, bạn phải gắng sức hơn hẳn. Nếu là một cỗ máy, bạn sẽ phải tính xem động cơ có chịu nổi cú quạt ấy không.', 0.0, 16.633333333333333)], 4: [('Mình chấm màu vàng lên đầu cánh robot. Dưới nước, sức cản lớn làm cánh mềm uốn đi, nên chấm vàng chỉ quét một quãng ngắn. Lên không trung, cánh quét rộng hơn mà vẫn đủ cứng để nâng thân lên. Trong ba cỡ đem thử, đôi cánh có sải tám mươi xăng ti mét làm được cả hai việc rất ổn định.', 0.0, 17.85)], 5: [('Thử đếm cùng mình trong một giây nhé. Khi vỗ khoảng năm lần mỗi giây, con robot này bơi được gần một mét mỗi giây. Trên không, cũng ở nhịp vỗ gần như thế, nó bay được khoảng sáu mét mỗi giây. Bơi được rồi. Bay cũng được rồi. Nhưng ở giữa hai việc ấy còn đúng một cú vỗ rất khó.', 0.0, 17.966666666666665)], 6: [('Mình dừng hình ở đây. Mũi đã lên, thân cũng sắp ra khỏi nước. Còn chấm vàng thì sao? Nếu con robot lao lên thoai thoải, lúc cánh vỗ xuống, đầu cánh vẫn có thể đập trở lại mặt hồ. Bạn thử ngẩng mũi nó cao thêm chút nữa xem. Lần này đầu cánh đã có chỗ để quét.', 0.0, 16.616666666666667)], 7: [('Thế thì cứ dựng thẳng đứng cho chắc, được không? Nhóm nghiên cứu đã thử thay đổi cả góc đuôi lẫn nhịp vỗ. Với mẫu này, thân nghiêng khoảng bảy mươi độ so với mặt nước thì cú thoát diễn ra suôn sẻ. Dốc hơn nữa, nó lại có thể ngửa ra sau rồi rơi tõm xuống hồ.', 0.0, 16.3)], 8: [('Bây giờ mình cho chạy lại từ nửa mét dưới nước. Cứ nhìn chấm vàng. Quét ngắn, nhô lên, rồi quét rộng ngay trên mặt hồ. Từ nãy mình cứ rủ bạn tìm chân vịt dưới bụng nó. Trong khi thứ giúp nó bơi lên mặt hồ đang ở hai bên sườn, và vẫn đang vỗ khi nó đã bay xa.', 0.0, 16.583333333333332)]}
DAN_CHU = {1: [['bc', 'word', 'FFD84A', 'Con robot này|đang ở dưới nước.'], ['bc', 'word', 'FFD84A', 'Chỉ một lát nữa,|nó sẽ lao lên khỏi'], ['bc', 'word', 'FFD84A', 'mặt hồ rồi bay luôn.'], ['bc', 'word', 'FFD84A', 'Bạn thử tìm xem chân vịt|của nó giấu ở đâu nhé.'], ['bc', 'word', 'FFD84A', 'Mình xoay hẳn cái|bụng lên cho bạn xem.'], ['bc', 'word', 'FFD84A', '*Trống trơn.'], ['bc', 'word', 'FFD84A', 'Đến một đôi chân để đạp|nước nó cũng chẳng có.']], 2: [['tc', 'word', 'FFD84A', 'Ý tưởng|đến từ những con chim lặn.'], ['tc', 'word', 'FFD84A', 'Nhìn con chim này trên|mặt biển, bạn dễ đoán'], ['tc', 'word', 'FFD84A', 'đôi cánh dùng để làm gì.'], ['tc', 'word', 'FFD84A', 'Nhưng khi lặn đuổi cá, nó|*vẫn vỗ cánh'], ['tc', 'word', 'FFD84A', 'để bơi.'], ['tc', 'word', 'FFD84A', 'Thế là các kỹ sư|muốn biết một đôi cánh'], ['tc', 'word', 'FFD84A', 'làm được cả hai việc ấy|thì phải có gì đặc biệt.']], 3: [['bl', 'word', 'FFD84A', 'Bạn thử xòe bàn tay,|quạt một cái trong không khí.'], ['bl', 'word', 'FFD84A', 'Giờ tưởng tượng làm y|hệt như thế khi bàn tay'], ['bl', 'word', 'FFD84A', 'đang chìm trong bể bơi.'], ['bl', 'word', 'FFD84A', 'Muốn quạt nhanh và rộng|như cũ, bạn phải'], ['bl', 'word', 'FFD84A', '*gắng sức|hơn hẳn.'], ['bl', 'word', 'FFD84A', 'Nếu là một cỗ máy,|bạn sẽ phải tính'], ['bl', 'word', 'FFD84A', 'xem động cơ có chịu|nổi cú quạt ấy không.']], 4: [['tc', 'word', 'FFD84A', 'Mình chấm màu vàng|lên đầu cánh robot.'], ['tc', 'word', 'FFD84A', 'Dưới nước, sức cản|lớn làm cánh mềm'], ['tc', 'word', 'FFD84A', '*uốn đi,|nên chấm vàng chỉ'], ['tc', 'word', 'FFD84A', 'quét một quãng ngắn.'], ['tc', 'word', 'FFD84A', 'Lên không trung, cánh|*quét rộng hơn'], ['tc', 'word', 'FFD84A', 'mà vẫn đủ cứng|để nâng thân lên.'], ['tc', 'word', 'FFD84A', 'Trong ba cỡ đem thử,|đôi cánh có sải'], ['tc', 'word', 'FFD84A', 'tám mươi xăng ti mét làm|được cả hai việc rất ổn định.']], 5: [['mc', 'word', 'FFD84A', 'Thử đếm cùng mình|trong một giây nhé.'], ['mc', 'word', 'FFD84A', 'Khi vỗ khoảng|năm lần mỗi giây,'], ['mc', 'word', 'FFD84A', 'con robot này bơi|được gần một mét mỗi giây.'], ['mc', 'word', 'FFD84A', 'Trên không, cũng ở nhịp vỗ|gần như thế, nó bay'], ['mc', 'word', 'FFD84A', 'được khoảng sáu mét mỗi giây.'], ['mc', 'word', 'FFD84A', 'Bơi được rồi.'], ['mc', 'word', 'FFD84A', 'Bay cũng được rồi.'], ['mc', 'word', 'FFD84A', 'Nhưng ở giữa hai|việc ấy còn đúng'], ['mc', 'word', 'FFD84A', '*một cú vỗ|rất khó.']], 6: [['bl', 'word', 'FFD84A', 'Mình dừng hình ở đây.'], ['bl', 'word', 'FFD84A', 'Mũi đã lên,|thân cũng sắp ra khỏi nước.'], ['bl', 'word', 'FFD84A', 'Còn chấm vàng thì sao?'], ['bl', 'word', 'FFD84A', 'Nếu con robot lao lên|thoai thoải, lúc cánh vỗ xuống,'], ['bl', 'word', 'FFD84A', 'đầu cánh vẫn có thể|đập trở lại mặt hồ.'], ['bl', 'word', 'FFD84A', 'Bạn thử ngẩng mũi nó|cao thêm chút nữa xem.'], ['bl', 'word', 'FFD84A', 'Lần này đầu cánh|đã có chỗ để quét.']], 7: [['tc', 'word', 'FFD84A', 'Thế thì cứ dựng thẳng đứng|cho chắc, được không?'], ['tc', 'word', 'FFD84A', 'Nhóm nghiên cứu|đã thử thay đổi cả'], ['tc', 'word', 'FFD84A', 'góc đuôi lẫn nhịp vỗ.'], ['tc', 'word', 'FFD84A', 'Với mẫu này,|thân nghiêng khoảng'], ['tc', 'word', 'FFD84A', '*bảy mươi độ|so với mặt nước thì'], ['tc', 'word', 'FFD84A', 'cú thoát diễn ra suôn sẻ.'], ['tc', 'word', 'FFD84A', 'Dốc hơn nữa,|nó lại có thể ngửa ra sau'], ['tc', 'word', 'FFD84A', 'rồi rơi tõm xuống hồ.']], 8: [['bc', 'word', 'FFD84A', 'Bây giờ mình cho|chạy lại từ nửa mét dưới nước.'], ['bc', 'word', 'FFD84A', 'Cứ nhìn chấm vàng.'], ['bc', 'word', 'FFD84A', 'Quét ngắn, nhô lên,|rồi quét rộng ngay trên mặt hồ.'], ['bc', 'word', 'FFD84A', 'Từ nãy mình cứ rủ bạn|tìm chân vịt dưới bụng nó.'], ['bc', 'word', 'FFD84A', 'Trong khi thứ giúp nó|bơi lên mặt hồ đang ở'], ['bc', 'word', 'FFD84A', '*hai bên sườn,|và vẫn đang vỗ'], ['bc', 'word', 'FFD84A', 'khi nó đã bay xa.']]}
GIU_CUM = {1: ['chân vịt', 'mặt hồ', 'dưới nước', 'đôi chân'], 2: ['chim lặn', 'mặt biển', 'đôi cánh', 'kỹ sư'], 3: ['bàn tay', 'không khí', 'bể bơi', 'động cơ', 'cỗ máy'], 4: ['sức cản', 'đầu cánh', 'không trung', 'chấm vàng', 'tám mươi xăng ti mét'], 5: ['nhịp vỗ', 'năm lần mỗi giây', 'một mét mỗi giây', 'sáu mét mỗi giây'], 6: ['đầu cánh', 'mặt hồ', 'chấm vàng', 'ra khỏi nước', 'có thể'], 7: ['thẳng đứng', 'góc đuôi', 'nhịp vỗ', 'mặt nước', 'bảy mươi độ', 'thay đổi', 'có thể'], 8: ['nửa mét', 'chấm vàng', 'mặt hồ', 'chân vịt', 'hai bên sườn', 'chạy lại']}
CANH = [
    (1, 'Robot cánh màng dưới mặt hồ, phần bụng nhẵn.', khung1, 14.833333333333334, False, False),
    (2, 'Chim hải âu cổ rụt trên mặt biển rồi dưới nước, sau đó là robot.', khung2, 15.383333333333333, 0.18, False),
    (3, 'Bàn tay xòe quạt trong không khí rồi trong bể bơi, sau đó là trục khuỷ', khung3, 16.633333333333333, 0.18, False),
    (4, 'Robot nhìn từ phía trước với cung quét của chấm vàng.', khung4, 17.85, 0.18, False),
    (5, 'Hai làn đường của robot trong nước và trên không, cùng một thước mét.', khung5, 17.966666666666665, 0.18, False),
    (6, 'Robot lúc nửa thân ra khỏi nước, đầu cánh sát mặt hồ.', khung6, 16.616666666666667, 0.18, False),
    (7, 'Robot ở ba góc thân trên cùng một mặt hồ.', khung7, 16.3, 0.18, False),
    (8, 'Robot chạy trọn hành trình từ nửa mét dưới nước lên trời.', khung8, 16.583333333333332, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': 'gio', 'sfx': {'cue': [{'khung': 1, 't_hh': 8.2, 'am': 'bubble', 'muc': -32, 'ly_do': 'Thân robot lăn dưới nước để lộ bụng'}, {'khung': 3, 't_hh': 6.4, 'am': 'bubble', 'muc': -32, 'ly_do': 'Bàn tay chìm trong nước'}, {'khung': 4, 't_hh': 0.9, 'am': 'pop', 'muc': -34, 'ly_do': 'Chấm sơn vàng chạm đầu cánh'}, {'khung': 6, 't_hh': 10.2, 'am': 'thud', 'muc': -33, 'ly_do': 'Đầu cánh đập trở lại mặt hồ'}, {'khung': 7, 't_hh': 14.9, 'am': 'thud', 'muc': -31, 'ly_do': 'Robot rơi xuống hồ'}, {'khung': 8, 't_hh': 4.8, 'am': 'swish', 'muc': -33, 'ly_do': 'Robot nhô khỏi mặt nước'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
