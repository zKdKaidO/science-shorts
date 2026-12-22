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
TEN = 'Nhiệt kế chỉ 32,7°C. Vì sao đầu đo lại chảy?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {}
DAN_CHU = {1: [['tl', 'word', 'FFB547', '*Ba mươi hai phẩy bảy|độ C.'], ['tl', 'word', 'FFB547', 'Nếu là nước trong bồn tắm,|có lẽ bạn còn muốn'], ['tl', 'word', 'FFB547', 'vặn thêm chút nước nóng.'], ['tl', 'word', 'FFB547', 'Đấy là con số hiện lên|khi một chiếc tàu'], ['br', 'word', 'FFB547', 'lặn đo nhiệt độ|dưới đáy Thái Bình Dương.'], ['br', 'word', 'FFB547', 'Cuối ngày, người kỹ sư|ra xem lại dụng cụ.'], ['br', 'word', 'FFB547', 'Cái đầu nhựa|*đã chảy.']], 2: [['tr', 'word', 'F2D6A2', 'Chuyện xảy ra vào'], ['tr', 'word', 'F2D6A2', 'tháng tư năm một nghìn|chín trăm|bảy mươi chín.'], ['tr', 'word', 'F2D6A2', 'Qua ô cửa tàu Alvin,|đoàn thám hiểm nhìn'], ['tr', 'word', 'F2D6A2', 'thấy một thứ giống|hệt ống khói nhà máy.'], ['bl', 'word', 'F2D6A2', '*Dòng đen|từ trên đỉnh phụt ra'], ['bl', 'word', 'F2D6A2', 'mạnh đến mức việc điều|khiển tàu trở nên khó khăn.'], ['bl', 'word', 'F2D6A2', 'Người lái đưa đầu đo vào đó.']], 3: [['tc', 'word', 'FFB547', 'Lần đầu, con số nhảy vọt|lên ba mươi hai phẩy bảy.'], ['tc', 'word', 'FFB547', 'Họ thử lại.'], ['tc', 'word', 'FFB547', 'Đúng ba mươi hai phẩy bảy.'], ['tc', 'word', 'FFB547', 'Hai lần đo giống nhau|*đến tận số lẻ,'], ['tc', 'word', 'FFB547', 'nghe rất đáng tin chứ?'], ['bl', 'word', 'FFB547', 'Người lái còn bỏ qua|lần đo ở miệng phun khác'], ['bl', 'word', 'FFB547', 'vì nghĩ máy đã hỏng.'], ['bl', 'word', 'FFB547', 'Nhưng trước khi kết luận,|mình muốn xem thử'], ['bl', 'word', 'FFB547', '*con số cuối cùng|trên thang đo là bao nhiêu.']], 4: [['tr', 'word', 'BFE3FF', 'Tưởng tượng một ống đo mưa|đã đầy tràn từ nửa đêm.'], ['tr', 'word', 'BFE3FF', 'Sáng ra, nhìn vạch nước bạn|có biết sau nửa đêm trời'], ['tr', 'word', 'BFE3FF', 'mưa thêm bao nhiêu không?'], ['tr', 'word', 'BFE3FF', 'Chiếc máy trên tàu cũng đã|*chạm giới hạn.'], ['ml', 'word', 'BFE3FF', 'Phải đến lúc đầu nhựa|biến dạng được đưa lên boong,'], ['ml', 'word', 'BFE3FF', 'người ta mới có một|*manh mối độc lập'], ['ml', 'word', 'BFE3FF', 'về sức nóng dưới ấy.']], 5: [['tl', 'word', 'FF8A3D', 'Với đầu đo|chịu nhiệt thích hợp,'], ['tl', 'word', 'FF8A3D', 'các nhà khoa học trên tàu|Alvin sau đó đo được dòng'], ['tl', 'word', 'FF8A3D', 'phun nóng tới khoảng|ba trăm năm mươi độ C.'], ['br', 'word', 'FF8A3D', 'Nhưng khoan.'], ['br', 'word', 'FF8A3D', 'Nếu một nồi nước trên|bếp đã sôi sùng sục'], ['br', 'word', 'FF8A3D', 'ở khoảng một trăm độ,|thứ đang phun ra kia là'], ['br', 'word', 'FF8A3D', '*nước hay hơi?']], 6: [['ml', 'word', '7FB8E6', 'Muốn một bọt hơi lớn lên,|nó phải đẩy'], ['ml', 'word', '7FB8E6', 'được nước xung quanh ra.'], ['ml', 'word', '7FB8E6', 'Ở độ sâu này,|cả một cột nước'], ['ml', 'word', '7FB8E6', 'khổng lồ đang ép xuống.'], ['br', 'word', '7FB8E6', 'Dưới áp suất lớn như thế,|dòng nước đã len vào'], ['br', 'word', '7FB8E6', 'những khe đá nóng dưới|đáy biển có thể nóng'], ['br', 'word', '7FB8E6', 'đến mức vừa rồi mà|*vẫn ở thể lỏng.']], 7: [['tl', 'word', 'C8E6F5', 'Vậy cái đám đen kịt|ngoài cửa tàu là gì?'], ['tl', 'word', 'C8E6F5', 'Trên đường qua đá nóng, nước|mang theo nhiều chất hòa tan.'], ['tl', 'word', 'C8E6F5', 'Vừa ra khỏi miệng phun,|nó gặp nước biển lạnh.'], ['tl', 'word', 'C8E6F5', 'Những hạt khoáng rất nhỏ,|trong đó có'], ['mr', 'word', 'C8E6F5', '*sulfide sắt màu đen,|xuất hiện.'], ['mr', 'word', 'C8E6F5', 'Hạt bị cuốn đi|tạo thành đám khói.'], ['mr', 'word', 'C8E6F5', 'Hạt bám lại cứ thế|*xây cao dần'], ['mr', 'word', 'C8E6F5', 'chính cái ống.']], 8: [['bl', 'word', 'FFE186', 'Còn một chi tiết|mà đến lúc lên boong'], ['bl', 'word', 'FFE186', 'người ta mới thấm thía.'], ['bl', 'word', 'FFE186', 'Loại nhựa ở đầu đo|nóng chảy ở khoảng'], ['bl', 'word', 'FFE186', 'một trăm tám mươi độ C.'], ['tr', 'word', 'FFE186', 'Và cũng|*chính loại nhựa ấy'], ['tr', 'word', 'FFE186', 'làm nên những ô cửa|mà cả đoàn vừa ghé'], ['tr', 'word', 'FFE186', 'mắt nhìn qua, cách dòng nước|nóng ấy chỉ vài bước chân.']]}
GIU_CUM = {1: ['đầu nhựa', 'Thái Bình Dương', 'nhiệt độ', 'độ C'], 2: ['tàu Alvin', 'ống khói nhà máy', 'đầu đo', 'ô cửa'], 3: ['ba mươi hai phẩy bảy', 'thang đo'], 4: ['ống đo mưa', 'giới hạn'], 5: ['ba trăm năm mươi độ C', 'một trăm độ', 'độ C', 'đầu đo'], 6: ['bọt hơi', 'áp suất', 'thể lỏng', 'đáy biển', 'có thể'], 7: ['sulfide sắt', 'miệng phun', 'nước biển lạnh'], 8: ['đầu đo', 'ô cửa', 'độ C', 'loại nhựa']}
CANH = [
    (1, 'Mặt đồng hồ số kiểu thập niên 1970 hiện 32.7 bằng đèn hổ phách, đặt cạ', khung1, 15.366666666666667, False, False),
    (2, 'Ô cửa tròn của Alvin nhìn ra ống khoáng cao, đỉnh phun khói đen cuồn c', khung2, 16.283333333333335, 0.18, False),
    (3, 'Cột chỉ thị và chữ số hổ phách vọt lên rồi dừng đúng một nấc ở cả hai ', khung3, 19.7, 0.18, False),
    (4, 'Ống đo mưa trong suốt đầy tràn, nước chảy qua miệng ống trong ánh sáng', khung4, 17.916666666666668, 0.18, False),
    (5, 'Một thang nhiệt mới dài hơn, kim vượt qua vạch 100°C có biểu tượng nồi', khung5, 15.133333333333333, 0.18, False),
    (6, 'Mặt cắt từ mặt biển xuống đáy, cột nước khổng lồ ép xuống một bọt hơi ', khung6, 15.666666666666666, 0.18, False),
    (7, 'Ranh giới giữa luồng cam nóng và nước xanh lạnh ở miệng phun, nơi chấm', khung7, 18.566666666666666, 0.18, False),
    (8, 'Mẩu đầu đo nhựa méo trên boong, ánh nắng chiếu qua, rồi hình khớp sang', khung8, 15.6, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 0.4, 'am': 'electric_hum', 'muc': -35, 'ly_do': 'Tiếng ù rất nhỏ của thiết bị khi chữ số 32.7 sáng lên trong bóng tối. Cảnh này không có cue nào ở lúc lộ đầu nhựa, để vật thể tự lên tiếng.'}, {'khung': 2, 't_hh': 14.6, 'am': 'bubble', 'muc': -32, 'ly_do': "Cánh tay máy đẩy đầu đo vào luồng phun ở câu 'Người lái đưa đầu đo vào đó'. Mốc đang ước lượng, cần căn theo tu='đầu đo' khi có mốc từ chắc."}, {'khung': 3, 't_hh': 1.6, 'am': 'riser', 'muc': -33, 'ly_do': 'Cột chỉ thị vọt lên ở lượt đo đầu và tắt đúng lúc dừng ở 32,7. Không dùng tick cho chữ số.'}, {'khung': 3, 't_hh': 5.2, 'am': 'riser', 'muc': -34, 'ly_do': "Lượt đo thứ hai lặp y hệt ở 'Đúng ba mươi hai phẩy bảy'. Sau câu 'nghe rất đáng tin chứ?' để trống, giữ khoảng lặng."}, {'khung': 4, 't_hh': 8.4, 'am': 'swish', 'muc': -33, 'ly_do': "Match cut từ miệng ống đo mưa tràn sang đỉnh thang màn hình ở 'chạm giới hạn'. Mốc ước lượng, cần khớp đúng điểm cắt hình."}, {'khung': 5, 't_hh': 9.8, 'am': 'bubble', 'muc': -34, 'ly_do': "Tiếng sôi nhỏ khi nhắc nồi nước sôi sùng sục ở vạch 100. Câu hỏi 'nước hay hơi?' để lặng."}, {'khung': 6, 't_hh': 14.2, 'am': 'suck', 'muc': -33, 'ly_do': "Bọt hơi bị nén co lại rồi tan ở 'vẫn ở thể lỏng'. Âm ngắn, không gợi rằng nước không bao giờ sôi."}, {'khung': 7, 't_hh': 9.6, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Hạt sulfide sắt hiện ở ranh giới nóng lạnh. Chỉ dùng một lớp mỏng, không gắn âm cho từng hạt. Kiểm xem hạt chưa hiện trước lời.'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
