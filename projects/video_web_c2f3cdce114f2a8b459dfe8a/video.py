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
TEN = 'Ba tiếng lách tách trên Sao Hỏa đến từ đâu?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Trên bản ghi của một chiếc micro, giữa hai đợt gió có ba tiếng lách tách rất nhỏ. Nếu đang ngồi trong phòng thu, có lẽ mình đã tháo dây micro ra, cắm lại rồi thu từ đầu.', 0.0, 11.15)], 2: [('Tiếc là chiếc micro ấy đang đậu trong một miệng hố trên Sao Hỏa. Và mấy tiếng tưởng như lỗi thu âm lại là thứ người ta đã chờ nghe suốt nhiều năm.', 0.0, 9.733333333333333)], 3: [('Chiếc xe tự hành mang theo micro để làm một việc khá cụ thể. Khi nó dùng tia sáng mạnh bắn vào một mẩu đá, người dưới đất còn muốn nghe cả tiếng phát ra từ cú bắn ấy. Trong những lúc khác, chiếc micro thu được tiếng gió. Có lần một cột bụi xoáy đã đi qua ngay chỗ xe đứng, mang theo vô số hạt nhỏ.', 0.0, 19.25)], 4: [('Bây giờ đứng vào vị trí chiếc xe nhé. Phần ngoài của cột bụi đi tới trước, gió nổi lên. Khi vùng giữa đi qua, âm thanh thay đổi, rồi phần bên kia quét tới. Thế là trên bản ghi có hai mốc giúp ta nhận ra quãng thời gian xe nằm trong cơn lốc. Ba tiếng lách tách bạn vừa nghe nằm gọn giữa hai mốc đó.', 0.0, 19.0)], 5: [('Một hạt cát đập vào micro cũng có thể tạo tiếng động. Vậy làm sao phân biệt? Thử nhớ lần bạn cởi áo len giữa ngày khô, đưa tay tới gần tay nắm cửa kim loại và nghe tách một cái. Lúc áo cọ vào người rồi tách ra, một ít điện tích đã chuyển từ bên này sang bên kia. Trong đám bụi cũng có những cuộc chạm rồi tách như thế.', 0.0, 20.6)], 6: [('Nếu các hạt mang điện khác nhau bị cuốn về những vùng khác nhau, điện trường giữa chúng có thể lớn dần. Đến một mức nào đó, khí ở giữa cho phép điện phóng qua. Trong điều kiện khí quyển loãng gần mặt đất trên Sao Hỏa, những tia lửa nhỏ như vậy có thể xuất hiện với lượng điện tích thấp hơn nhiều so với ở gần mặt đất Trái Đất.', 0.0, 21.3)], 7: [('Điều thú vị nằm ở chiếc micro. Một lần phóng điện có thể gây nhiễu lên phần điện của thiết bị, đồng thời tạo một tiếng nổ nhỏ truyền qua khí tới micro. Nhóm nghiên cứu tìm thấy cả dấu điện từ lẫn âm thanh của những lần phóng điện. Giờ cái tiếng tách có thêm một dấu vết để đối chiếu, bên cạnh việc nó xuất hiện đúng lúc lốc đi qua.', 0.0, 20.733333333333334)], 8: [('Trở lại bản ghi ban đầu nhé. Hai vách gió đi qua. Ở giữa là ba tiếng lách tách. Nếu mình tự tay lọc sạch hết những gì nghe giống nhiễu để giữ lại một bản tiếng gió thật êm, có lẽ mình vừa bỏ đi phần hay nhất. Ở một nơi chưa có người đứng nghe, những hạt bụi đã làm bật ra các tia lửa.', 0.0, 17.95)]}
DAN_CHU = {1: [['tc', 'word', 'FFDA81', 'Trên bản ghi của một chiếc|micro, giữa hai đợt gió có'], ['tc', 'word', 'FFDA81', '*ba tiếng|lách tách rất nhỏ.'], ['tc', 'word', 'FFDA81', 'Nếu đang ngồi trong|phòng thu, có lẽ mình'], ['tc', 'word', 'FFDA81', 'đã tháo dây micro ra,|cắm lại rồi thu từ đầu.']], 2: [['bc', 'word', 'FFCC8E', 'Tiếc là chiếc micro ấy|đang đậu trong một miệng'], ['bc', 'word', 'FFCC8E', 'hố trên Sao Hỏa.'], ['bc', 'word', 'FFCC8E', 'Và mấy tiếng tưởng như|lỗi thu âm lại là'], ['bc', 'word', 'FFCC8E', 'thứ người ta đã chờ|nghe suốt nhiều năm.']], 3: [['tc', 'word', 'FFE197', 'Chiếc xe tự hành|mang theo micro để làm'], ['tc', 'word', 'FFE197', 'một việc khá cụ thể.'], ['tc', 'word', 'FFE197', 'Khi nó dùng tia sáng|mạnh bắn vào một mẩu đá,'], ['tc', 'word', 'FFE197', 'người dưới đất còn|muốn nghe cả tiếng phát'], ['tc', 'word', 'FFE197', 'ra từ cú bắn ấy.'], ['tc', 'word', 'FFE197', 'Trong những lúc khác,|chiếc micro thu được tiếng gió.'], ['tc', 'word', 'FFE197', 'Có lần một cột bụi xoáy|đã đi qua ngay chỗ xe đứng,'], ['tc', 'word', 'FFE197', 'mang theo vô số hạt nhỏ.']], 4: [['bc', 'word', 'FFDC93', 'Bây giờ đứng vào|vị trí chiếc xe nhé.'], ['bc', 'word', 'FFDC93', 'Phần ngoài của cột bụi|đi tới trước, gió nổi lên.'], ['bc', 'word', 'FFDC93', 'Khi vùng giữa đi qua,|âm thanh thay đổi,'], ['bc', 'word', 'FFDC93', 'rồi phần bên kia quét tới.'], ['bc', 'word', 'FFDC93', 'Thế là trên bản ghi có|*hai mốc'], ['bc', 'word', 'FFDC93', 'giúp ta nhận ra quãng thời|gian xe nằm trong cơn lốc.'], ['bc', 'word', 'FFDC93', 'Ba tiếng lách tách|bạn vừa nghe nằm'], ['bc', 'word', 'FFDC93', 'gọn giữa hai mốc đó.']], 5: [['tc', 'word', 'FFE792', 'Một hạt cát đập vào micro|cũng có thể tạo tiếng động.'], ['tc', 'word', 'FFE792', 'Vậy làm sao phân biệt?'], ['tc', 'word', 'FFE792', 'Thử nhớ lần bạn cởi|áo len giữa ngày khô,'], ['tc', 'word', 'FFE792', 'đưa tay tới gần|tay nắm cửa kim loại'], ['tc', 'word', 'FFE792', 'và nghe tách một cái.'], ['tc', 'word', 'FFE792', 'Lúc áo cọ vào người|rồi tách ra,'], ['tc', 'word', 'FFE792', 'một ít điện tích đã chuyển|từ bên này sang bên kia.'], ['tc', 'word', 'FFE792', 'Trong đám bụi|cũng có những cuộc chạm'], ['tc', 'word', 'FFE792', 'rồi tách như thế.']], 6: [['bc', 'word', 'BDEBFF', 'Nếu các hạt mang|điện khác nhau bị cuốn'], ['bc', 'word', 'BDEBFF', 'về những vùng khác nhau,|điện trường giữa chúng'], ['bc', 'word', 'BDEBFF', 'có thể lớn dần.'], ['bc', 'word', 'BDEBFF', 'Đến một mức nào đó,|khí ở giữa cho'], ['bc', 'word', 'BDEBFF', 'phép điện phóng qua.'], ['bc', 'word', 'BDEBFF', 'Trong điều kiện khí|quyển loãng gần mặt'], ['bc', 'word', 'BDEBFF', 'đất trên Sao Hỏa,|những tia lửa nhỏ như'], ['bc', 'word', 'BDEBFF', 'vậy có thể xuất hiện|với lượng điện tích thấp'], ['bc', 'word', 'BDEBFF', 'hơn nhiều so với ở gần|mặt đất Trái Đất.']], 7: [['tc', 'word', 'A4E7FF', 'Điều thú vị nằm ở chiếc micro.'], ['tc', 'word', 'A4E7FF', 'Một lần phóng điện|có thể gây nhiễu lên'], ['tc', 'word', 'A4E7FF', 'phần điện của thiết bị,|đồng thời tạo một tiếng nổ'], ['tc', 'word', 'A4E7FF', 'nhỏ truyền qua khí tới micro.'], ['tc', 'word', 'A4E7FF', 'Nhóm nghiên cứu tìm thấy cả|dấu điện từ lẫn âm thanh'], ['tc', 'word', 'A4E7FF', 'của những lần phóng điện.'], ['tc', 'word', 'A4E7FF', 'Giờ cái tiếng tách có thêm|một dấu vết để đối chiếu,'], ['tc', 'word', 'A4E7FF', 'bên cạnh việc nó xuất|hiện đúng lúc lốc đi qua.']], 8: [['bc', 'word', 'FFDA83', 'Trở lại bản ghi ban đầu nhé.'], ['bc', 'word', 'FFDA83', 'Hai vách gió đi qua.'], ['bc', 'word', 'FFDA83', 'Ở giữa là ba tiếng lách tách.'], ['bc', 'word', 'FFDA83', 'Nếu mình tự tay lọc sạch|hết những gì nghe giống nhiễu'], ['bc', 'word', 'FFDA83', 'để giữ lại một bản|tiếng gió thật êm,'], ['bc', 'word', 'FFDA83', 'có lẽ mình vừa bỏ đi phần|*hay nhất.'], ['bc', 'word', 'FFDA83', 'Ở một nơi chưa|có người đứng nghe,'], ['bc', 'word', 'FFDA83', 'những hạt bụi đã làm|bật ra các tia lửa.']]}
GIU_CUM = {1: ['lách tách'], 2: ['Sao Hỏa'], 3: ['xe tự hành', 'cột bụi'], 4: ['hai mốc', 'lách tách', 'âm thanh'], 5: ['áo len', 'điện tích', 'kim loại', 'có thể'], 6: ['điện trường', 'Sao Hỏa', 'Trái Đất', 'có thể'], 7: ['điện từ', 'âm thanh', 'có thể'], 8: ['ba tiếng', 'tia lửa']}
CANH = [
    (1, 'Micro trong phòng thu', khung1, 11.15, False, False),
    (2, 'Xe trong miệng hố', khung2, 9.733333333333333, 0.18, False),
    (3, 'Đá và đầu laser', khung3, 19.25, 0.18, False),
    (4, 'Lốc nhìn từ trên', khung4, 19.0, 0.18, False),
    (5, 'Tay gần nắm cửa', khung5, 20.6, 0.18, False),
    (6, 'Hai miền hạt bụi', khung6, 21.3, 0.18, False),
    (7, 'Mạch thu và màng mic', khung7, 20.733333333333334, 0.18, False),
    (8, 'Bản ghi hai vách', khung8, 17.95, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'bi_an', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 9.33, 'am': 'click', 'muc': -35, 'ly_do': 'Giắc dây cắm lại ở phòng thu'}, {'khung': 3, 't_hh': 5.71, 'am': 'laser', 'muc': -35, 'ly_do': 'Tia của xe chạm mẩu đá'}, {'khung': 5, 't_hh': 1.12, 'am': 'tick', 'muc': -35, 'ly_do': 'Một hạt va vào lưới để so với tiếng điện'}, {'khung': 5, 't_hh': 10.77, 'am': 'zap', 'muc': -35, 'ly_do': 'Đầu ngón tay gần nắm cửa kim loại'}, {'khung': 6, 't_hh': 9.96, 'am': 'zap', 'muc': -35, 'ly_do': 'Khí cho phép phóng điện'}, {'khung': 6, 't_hh': 15.5, 'am': 'zap', 'muc': -35, 'ly_do': 'Phóng qua khe phía Sao Hỏa'}, {'khung': 1, 't_hh': 3.15, 'am': 'mau:supercam_1296.wav', 'muc': -28, 'ly_do': 'Ba cụm lách tách trên bản thu thật của SuperCam, Sol 1296'}, {'khung': 4, 't_hh': 8.945, 'am': 'mau:supercam_1296.wav', 'muc': -23, 'ly_do': 'Ba cụm lách tách trên bản thu thật của SuperCam, Sol 1296'}, {'khung': 8, 't_hh': 3.53, 'am': 'mau:supercam_1296.wav', 'muc': -28, 'ly_do': 'Ba cụm lách tách trên bản thu thật của SuperCam, Sol 1296'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
