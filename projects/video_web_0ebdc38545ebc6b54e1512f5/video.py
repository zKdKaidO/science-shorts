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
TEN = '109 tỷ mét khối nước biến mất. Ai cân được ngần ấy nước dưới đất?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {}
DAN_CHU = {1: [['tc', 'word', 'FFDA79', 'Hãy tưởng tượng trước|cửa nhà bạn có'], ['tc', 'word', 'FFDA79', 'một khối nước hình lập phương.'], ['tc', 'word', 'FFDA79', 'Đi bộ dọc một cạnh|mất cả cây số.'], ['tc', 'word', 'FFDA79', 'Ngẩng lên, nó cũng cao|*một cây số.'], ['tc', 'word', 'FFDA79', 'Bây giờ hãy đặt|thêm một trăm lẻ tám|khối như vậy bên cạnh.'], ['bc', 'word', 'FFDA79', 'Làm thế nào người ta|phát hiện một lượng nước'], ['bc', 'word', 'FFDA79', 'lớn đến thế đã biến mất,|khi chẳng ai nhìn thấy'], ['bc', 'word', 'FFDA79', 'mặt hồ nào cạn đi?']], 2: [['tc', 'word', 'FFDA79', 'Ở vùng tây bắc Ấn Độ,|người ta đã thấy dấu'], ['tc', 'word', 'FFDA79', 'hiệu nước ngầm suy giảm.'], ['tc', 'word', 'FFDA79', 'Bạn có thể thả dây|xuống giếng để kiểm tra.'], ['tc', 'word', 'FFDA79', 'Nhưng ngay cả khi biết|mực nước tụt bao'], ['bc', 'word', 'FFDA79', 'nhiêu ngay trong sân nhà,|bạn vẫn còn rất xa'], ['bc', 'word', 'FFDA79', 'con số cần tìm cho|*cả vùng.']], 3: [['tc', 'word', 'FFDA79', 'Thử đặt hai hộp trong|suốt cạnh nhau, một hộp rỗng,'], ['tc', 'word', 'FFDA79', 'một hộp đầy sỏi.'], ['tc', 'word', 'FFDA79', 'Đánh dấu cùng|hai vạch trên thành.'], ['tc', 'word', 'FFDA79', 'Để hạ mực nước|từ vạch trên xuống vạch dưới,'], ['bc', 'word', 'FFDA79', 'hộp đầy sỏi cần rút|*ít nước hơn.'], ['bc', 'word', 'FFDA79', 'Một phần chỗ ấy|đã có đá chiếm rồi.'], ['bc', 'word', 'FFDA79', 'Dưới chân ta, khoảng trống|chứa nước cũng thay đổi'], ['bc', 'word', 'FFDA79', 'từ nơi này sang nơi khác.']], 4: [['tc', 'word', 'FFDA79', 'Nhóm nghiên cứu chọn|một thứ mà nước nằm'], ['tc', 'word', 'FFDA79', 'ở khe nào cũng có.'], ['tc', 'word', 'FFDA79', '*Khối lượng.'], ['tc', 'word', 'FFDA79', 'Dù bị vùi dưới đất,|lượng nước ấy vẫn hút'], ['tc', 'word', 'FFDA79', 'mọi vật ở xung quanh,|kể cả một cặp'], ['bc', 'word', 'FFDA79', 'vệ tinh đang bay|nối đuôi nhau trên trời.'], ['bc', 'word', 'FFDA79', 'Việc hai vệ tinh làm|là liên tục đo xem'], ['bc', 'word', 'FFDA79', 'chúng cách nhau bao xa.']], 5: [['tc', 'word', 'FFDA79', 'Giả sử đêm qua cả|vùng nhận thêm rất nhiều nước.'], ['tc', 'word', 'FFDA79', 'Chiếc đi đầu đến gần|vùng có thêm khối lượng trước,'], ['tc', 'word', 'FFDA79', 'được kéo về phía|trước mạnh hơn một chút.'], ['tc', 'word', 'FFDA79', 'Khoảng cách mở ra.'], ['bc', 'word', 'FFDA79', 'Lát sau, chiếc đầu đã qua,|bị kéo lại,'], ['bc', 'word', 'FFDA79', 'còn chiếc sau được kéo tới.'], ['bc', 'word', 'FFDA79', 'Khoảng cách|*thu hẹp.'], ['bc', 'word', 'FFDA79', 'Những thay đổi nhỏ như thế|giúp lập bản đồ lực hút.']], 6: [['tc', 'word', 'FFDA79', 'Nhưng núi cũng hút.'], ['tc', 'word', 'FFDA79', 'Sông cũng hút.'], ['tc', 'word', 'FFDA79', 'Làm sao biết phần nào là|*nước ngầm?'], ['tc', 'word', 'FFDA79', 'So nhiều tháng với nhau,|phần lực hút của dãy núi'], ['tc', 'word', 'FFDA79', 'gần như giữ nguyên sẽ ít|ảnh hưởng đến chênh lệch.'], ['bc', 'word', 'FFDA79', 'Còn lượng nước trong đất,|trên mặt và những nơi khác,'], ['bc', 'word', 'FFDA79', 'nhóm nghiên cứu phải dùng|thêm dữ liệu và mô'], ['bc', 'word', 'FFDA79', 'hình để tính riêng.']], 7: [['tc', 'word', 'FFDA79', 'Từ tháng tám năm hai|nghìn lẻ hai đến tháng'], ['tc', 'word', 'FFDA79', 'mười năm hai nghìn lẻ tám,|lượng mưa hằng năm'], ['tc', 'word', 'FFDA79', 'ở vùng nghiên cứu|gần mức bình thường.'], ['bc', 'word', 'FFDA79', 'Vậy mà sau khi tách|các phần khác, họ ước'], ['bc', 'word', 'FFDA79', 'tính lượng nước ngầm đã|*giảm ròng'], ['bc', 'word', 'FFDA79', 'khoảng một trăm lẻ|chín tỷ mét khối.']], 8: [['tc', 'word', 'FFDA79', 'Đấy là phần thiếu đi sau|khi đã tính cả'], ['tc', 'word', 'FFDA79', 'nước vào lẫn nước ra.'], ['tc', 'word', 'FFDA79', 'Nếu hỏi sáng nay giếng|nhà mình còn sâu bao nhiêu,'], ['tc', 'word', 'FFDA79', 'bạn vẫn cần sợi dây.'], ['bc', 'word', 'FFDA79', 'Nhưng để biết|*cả vùng'], ['bc', 'word', 'FFDA79', 'đã mất bao nhiêu nước,|một trong những thước đo hữu'], ['bc', 'word', 'FFDA79', 'ích nhất lại căng giữa hai|vật đang bay quanh Trái Đất.']]}
GIU_CUM = {1: ['khối nước'], 2: ['nước ngầm', 'Ấn Độ', 'mực nước', 'có thể'], 3: ['mực nước'], 4: ['vệ tinh', 'khối lượng'], 5: ['khối lượng', 'khoảng cách'], 6: ['nước ngầm'], 7: ['nước ngầm', 'mét khối'], 8: []}
CANH = [
    (1, 'Khối nước xanh trên mái nhà nhỏ', khung1, 19.983333333333334, False, False),
    (2, 'Vùng giếng trên nền đất', khung2, 13.933333333333334, 0.18, False),
    (3, 'Hai bình cùng mực có và không có sỏi', khung3, 19.1, 0.18, False),
    (4, 'Lát cắt vùng chứa nước', khung4, 15.833333333333334, 0.18, False),
    (5, 'Đôi vệ tinh phía trước vùng xanh', khung5, 19.533333333333335, 0.18, False),
    (6, 'Hai cảnh núi nhìn cùng góc', khung6, 19.0, 0.18, False),
    (7, 'Mưa trên đường thời gian nghiên cứu', khung7, 14.866666666666667, 0.18, False),
    (8, 'Khối nước bên giếng', khung8, 17.166666666666668, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 10.62, 'am': 'shimmer', 'muc': -33, 'ly_do': 'Điểm tiếng lấp lánh lúc đổi tỷ lệ'}, {'khung': 2, 't_hh': 4.72, 'am': 'bubble', 'muc': -33, 'ly_do': 'Bọt nhẹ khi chạm nước'}, {'khung': 3, 't_hh': 7.12, 'am': 'bubble', 'muc': -33, 'ly_do': 'Hai tiếng nước nhỏ'}, {'khung': 4, 't_hh': 9.14, 'am': 'sonar', 'muc': -33, 'ly_do': 'Âm quét theo đường đo'}, {'khung': 6, 't_hh': 6, 'am': 'card_flip', 'muc': -33, 'ly_do': 'Tiếng lật khi so hai lớp'}, {'khung': 7, 't_hh': 11.68, 'am': 'sub_drop', 'muc': -33, 'ly_do': 'Nhấn trầm vào số âm'}, {'khung': 8, 't_hh': 14.24, 'am': 'ding', 'muc': -33, 'ly_do': 'Tiếng ngân ngắn khép vòng'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
