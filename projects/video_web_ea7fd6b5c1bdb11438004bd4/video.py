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
TEN = 'Đầu giọt kính chịu được búa, sao gãy đuôi lại tan cả giọt?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Nếu được chọn một chỗ để làm vỡ cái đầu tròn bằng thủy tinh này, bạn chọn chỗ nào? Đây là kết quả khi người ta đánh búa vào đầu nó. Vẫn nguyên. Còn đây là chuyện xảy ra khi một mẩu nhỏ tận cuối đuôi bị gãy. Cái đầu vừa chịu được nhát búa bỗng tan thành vô số mảnh.', 0.0, 16.45)], 2: [('Thứ bạn đang thấy có tên là giọt thủy tinh Rupert. Nó có một đầu tròn mập và một cái đuôi mảnh như sợi chỉ. Đuôi mảnh dễ gãy thì chẳng có gì lạ. Điều khó hiểu là cái đầu. Khi đuôi gãy, đâu có ai đụng đến nó nữa. Năng lượng để nghiền nát ngần ấy kính từ đâu ra?', 0.0, 16.283333333333335)], 3: [('Các nhà nghiên cứu đã quay quá trình này với tốc độ khoảng một triệu hình mỗi giây. Thứ chạy từ đuôi về đầu là một vết nứt. Đang chạy, nó tách làm hai. Những nhánh mới lại tiếp tục chia đôi. Mặt nứt lao qua giọt kính với tốc độ hơn một nghìn ba trăm mét mỗi giây.', 0.0, 17.183333333333334)], 4: [('Muốn tìm thứ đã nuôi cả mạng vết nứt ấy, phải quay về lúc giọt kính ra đời. Khi thủy tinh nóng chảy rơi vào nước lạnh, phần tiếp xúc với nước nguội rất nhanh. Một lớp vỏ cứng hình thành trong khi sâu bên trong, phần ruột vẫn còn nóng. Hai phần này sắp gặp một rắc rối.', 0.0, 17.0)], 5: [('Lõi nguội sau và muốn co nhỏ lại. Khổ nỗi, nó đã gắn liền với lớp ngoài vừa cứng. Cứ như bạn căng dây chun rồi dán cố định hai đầu lên một chiếc thước mềm. Dây chun muốn ngắn lại, ép hai đầu thước vào nhau. Còn chiếc thước giữ dây chun trong trạng thái bị kéo căng.', 0.0, 17.016666666666666)], 6: [('Đo bằng ánh sáng phân cực, các nhà nghiên cứu thấy một lớp ngoài chịu nén rất mạnh, bao quanh phần ruột chịu kéo. Để mở một vết nứt trên đầu giọt, trước tiên phải thắng sức ép đang giữ hai mép vết nứt sát nhau. Nhát búa gặp đúng lớp bảo vệ ấy.', 0.0, 15.083333333333334)], 7: [('Nhưng một chỗ gãy sâu ở cái đuôi mảnh lại mở đường vào phần đang căng. Tới đó, hai mép vết nứt bị kéo ra xa. Năng lượng cất sẵn từ lúc nguội được giải phóng. Và một phiên bản khác của câu chuyện đang có mặt ở nhiều ô kính quanh ta. Trên những tấm kính cường lực tôi bằng nhiệt, người ta cũng tạo lớp mặt chịu nén và phần giữa chịu kéo. Đó là lý do một vết nứt đủ sâu có thể kéo theo cả tấm kính vỡ vụn.', 0.0, 25.283333333333335)], 8: [('Nhát búa chẳng làm giọt vỡ. Cái đuôi gãy lại khiến nó tan tành. Phần lớn công để phá vỡ cái đầu tròn ấy đã được chuẩn bị từ rất lâu trước khi chiếc búa xuất hiện, ngay lúc người ta làm ra nó.', 0.0, 12.5)]}
DAN_CHU = {1: [['tc', 'word', '8AEFEB', 'Nếu được chọn một chỗ|để làm vỡ cái đầu'], ['tc', 'word', '8AEFEB', 'tròn bằng thủy tinh này,|bạn chọn chỗ nào?'], ['tc', 'word', '8AEFEB', 'Đây là kết quả khi người|ta đánh búa vào đầu nó.'], ['tc', 'word', '8AEFEB', '*Vẫn nguyên.'], ['bc', 'word', '8AEFEB', 'Còn đây là chuyện xảy ra|khi một mẩu nhỏ'], ['bc', 'word', '8AEFEB', 'tận cuối đuôi bị gãy.'], ['bc', 'word', '8AEFEB', 'Cái đầu vừa chịu|được nhát búa bỗng'], ['bc', 'word', '8AEFEB', 'tan thành vô số mảnh.']], 2: [['tc', 'word', '8AEFEB', 'Thứ bạn đang thấy có|tên là giọt thủy tinh Rupert.'], ['tc', 'word', '8AEFEB', 'Nó có một đầu|tròn mập và một cái'], ['tc', 'word', '8AEFEB', 'đuôi mảnh như sợi chỉ.'], ['tc', 'word', '8AEFEB', 'Đuôi mảnh dễ gãy|thì chẳng có gì lạ.'], ['bc', 'word', '8AEFEB', 'Điều khó hiểu là cái đầu.'], ['bc', 'word', '8AEFEB', 'Khi đuôi gãy, đâu có|ai đụng đến nó nữa.'], ['bc', 'word', '8AEFEB', '*Năng lượng|để nghiền nát ngần ấy'], ['bc', 'word', '8AEFEB', 'kính từ đâu ra?']], 3: [['tc', 'word', '8AEFEB', 'Các nhà nghiên cứu|đã quay quá trình này'], ['tc', 'word', '8AEFEB', 'với tốc độ khoảng|một triệu hình mỗi giây.'], ['tc', 'word', '8AEFEB', 'Thứ chạy từ đuôi về|đầu là một vết nứt.'], ['bc', 'word', '8AEFEB', 'Đang chạy, nó tách làm hai.'], ['bc', 'word', '8AEFEB', 'Những nhánh mới lại tiếp tục|*chia đôi.'], ['bc', 'word', '8AEFEB', 'Mặt nứt lao qua giọt kính|với tốc độ hơn một nghìn|ba trăm mét mỗi giây.']], 4: [['tc', 'word', '8AEFEB', 'Muốn tìm thứ đã nuôi|cả mạng vết nứt ấy,'], ['tc', 'word', '8AEFEB', 'phải quay về lúc|giọt kính ra đời.'], ['tc', 'word', '8AEFEB', 'Khi thủy tinh nóng chảy|rơi vào nước lạnh, phần tiếp'], ['tc', 'word', '8AEFEB', 'xúc với nước nguội rất nhanh.'], ['bc', 'word', '8AEFEB', 'Một lớp|*vỏ cứng'], ['bc', 'word', '8AEFEB', 'hình thành trong|khi sâu bên trong,'], ['bc', 'word', '8AEFEB', 'phần ruột vẫn còn nóng.'], ['bc', 'word', '8AEFEB', 'Hai phần này sắp|gặp một rắc rối.']], 5: [['tc', 'word', '8AEFEB', 'Lõi nguội sau|và muốn co nhỏ lại.'], ['tc', 'word', '8AEFEB', 'Khổ nỗi, nó đã gắn|liền với lớp ngoài vừa cứng.'], ['tc', 'word', '8AEFEB', 'Cứ như bạn căng dây chun|rồi dán cố định hai'], ['bc', 'word', '8AEFEB', 'đầu lên một chiếc thước mềm.'], ['bc', 'word', '8AEFEB', 'Dây chun muốn ngắn lại,|ép hai đầu thước vào nhau.'], ['bc', 'word', '8AEFEB', 'Còn chiếc thước giữ dây|chun trong trạng thái bị'], ['bc', 'word', '8AEFEB', '*kéo căng.']], 6: [['tc', 'word', '8AEFEB', 'Đo bằng ánh sáng phân cực,|các nhà nghiên cứu thấy'], ['tc', 'word', '8AEFEB', 'một lớp ngoài chịu nén|rất mạnh, bao quanh phần ruột'], ['tc', 'word', '8AEFEB', '*chịu kéo.'], ['tc', 'word', '8AEFEB', 'Để mở một vết nứt|trên đầu giọt, trước tiên'], ['bc', 'word', '8AEFEB', 'phải thắng sức ép đang giữ|hai mép vết nứt sát nhau.'], ['bc', 'word', '8AEFEB', 'Nhát búa gặp đúng|lớp bảo vệ ấy.']], 7: [['tc', 'word', '8AEFEB', 'Nhưng một chỗ gãy sâu|ở cái đuôi mảnh lại mở'], ['tc', 'word', '8AEFEB', 'đường vào phần đang căng.'], ['tc', 'word', '8AEFEB', 'Tới đó, hai mép|vết nứt bị kéo ra xa.'], ['tc', 'word', '8AEFEB', 'Năng lượng cất sẵn|từ lúc nguội được giải phóng.'], ['tc', 'word', '8AEFEB', 'Và một phiên bản khác|của câu chuyện đang có mặt'], ['bc', 'word', '8AEFEB', 'ở nhiều ô kính quanh ta.'], ['bc', 'word', '8AEFEB', 'Trên những tấm|*kính cường lực'], ['bc', 'word', '8AEFEB', 'tôi bằng nhiệt, người ta|cũng tạo lớp mặt chịu'], ['bc', 'word', '8AEFEB', 'nén và phần giữa chịu kéo.'], ['bc', 'word', '8AEFEB', 'Đó là lý do một vết nứt|đủ sâu có thể kéo'], ['bc', 'word', '8AEFEB', 'theo cả tấm kính vỡ vụn.']], 8: [['tc', 'word', '8AEFEB', 'Nhát búa chẳng làm giọt vỡ.'], ['tc', 'word', '8AEFEB', 'Cái đuôi gãy|lại khiến nó tan tành.'], ['tc', 'word', '8AEFEB', 'Phần lớn công để phá|vỡ cái đầu tròn ấy'], ['bc', 'word', '8AEFEB', 'đã được chuẩn bị|*từ rất lâu'], ['bc', 'word', '8AEFEB', 'trước khi chiếc búa xuất hiện,|ngay lúc người ta làm ra nó.']]}
GIU_CUM = {1: ['thủy tinh'], 2: ['thủy tinh'], 3: ['tốc độ', 'vết nứt'], 4: ['vết nứt', 'thủy tinh'], 5: [], 6: ['vết nứt', 'ánh sáng', 'phân cực'], 7: ['vết nứt', 'có thể'], 8: []}
CANH = [
    (1, 'Đầu kính tròn dưới búa thép', khung1, 16.45, False, False),
    (2, 'Giọt Rupert có đầu phình và đuôi cong', khung2, 16.283333333333335, 0.18, False),
    (3, 'Giọt kính phóng lớn', khung3, 17.183333333333334, 0.18, False),
    (4, 'Giọt nóng trên mặt nước', khung4, 17.0, 0.18, False),
    (5, 'Lõi tròn trong vỏ cố định', khung5, 17.016666666666666, 0.18, False),
    (6, 'Mặt cắt màu xanh ngoài cam trong', khung6, 15.083333333333334, 0.18, False),
    (7, 'Đuôi gãy lộ phần màu cam chịu kéo', khung7, 25.283333333333335, 0.18, False),
    (8, 'Búa trên đầu giọt nguyên', khung8, 12.5, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'bi_an', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 6.36, 'am': 'thud', 'muc': -34, 'ly_do': 'Búa vừa chạm đầu tròn'}, {'khung': 1, 't_hh': 12.92, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Mảnh vỡ đầu tiên tách khỏi giọt'}, {'khung': 3, 't_hh': 6.48, 'am': 'crackle', 'muc': -36, 'ly_do': 'Vết nứt chạy dọc đuôi'}, {'khung': 4, 't_hh': 6.92, 'am': 'bubble', 'muc': -35, 'ly_do': 'Thủy tinh tiếp nước'}, {'khung': 5, 't_hh': 1.56, 'am': 'suck', 'muc': -36, 'ly_do': 'Lõi bắt đầu co'}, {'khung': 7, 't_hh': 20.93, 'am': 'crackle', 'muc': -36, 'ly_do': 'Mặt nứt lan trên tấm kính tôi'}, {'khung': 8, 't_hh': 7.16, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Lộ màu quy ước ở lõi'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
