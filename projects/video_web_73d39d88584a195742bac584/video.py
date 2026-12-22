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
TEN = 'Chỉ đổi giấy dán tường, sao ong tưởng mình đã bay xa hơn?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {}
DAN_CHU = {1: [['tc', 'word', 'FFDE75', 'Muốn một con ong|báo với cả tổ rằng'], ['tc', 'word', 'FFDE75', 'quán ăn ở xa hơn,|bạn sẽ làm gì?'], ['tc', 'word', 'FFDE75', 'Bê đĩa nước|đường ra cuối vườn?'], ['tc', 'word', 'FFDE75', 'Có một cách lạ hơn nhiều.'], ['tc', 'word', 'FFDE75', '*Giữ nguyên|đĩa nước đường.'], ['bc', 'word', 'FFDE75', '*Giữ nguyên|tổ ong.'], ['bc', 'word', 'FFDE75', 'Ngay cả quãng đường|con ong phải bay cũng'], ['bc', 'word', 'FFDE75', '*giữ nguyên.'], ['bc', 'word', 'FFDE75', 'Ta chỉ thay hoa|văn trên đường đi.']], 2: [['tc', 'word', 'FFDE75', 'Trước khi xem người ta|đánh lừa con ong thế nào,'], ['tc', 'word', 'FFDE75', 'mình phải học cách|nghe nó kể đường đã.'], ['tc', 'word', 'FFDE75', 'Khi một con ong mật|tìm thấy nguồn thức ăn'], ['tc', 'word', 'FFDE75', 'hấp dẫn ở đủ xa,|nó có thể trở về,'], ['bc', 'word', 'FFDE75', 'chen vào giữa đám|ong trên mặt tổ'], ['bc', 'word', 'FFDE75', 'rồi vừa chạy thẳng vừa|*lắc bụng.'], ['bc', 'word', 'FFDE75', 'Hết đoạn ấy, nó vòng lại,|làm thêm lần nữa.']], 3: [['tc', 'word', 'FFDE75', 'Giả sử con ong|chạy thẳng lên trên.'], ['tc', 'word', 'FFDE75', 'Ra khỏi tổ, các bạn|của nó cần tìm về phía'], ['tc', 'word', 'FFDE75', '*Mặt Trời.'], ['tc', 'word', 'FFDE75', 'Còn nếu nó|chạy ngang sang phải?'], ['tc', 'word', 'FFDE75', 'Lấy hướng|*Mặt Trời'], ['bc', 'word', 'FFDE75', 'làm gốc rồi quay|sang phải một góc vuông.'], ['bc', 'word', 'FFDE75', 'Bức vách dựng đứng trong|tổ bỗng trở thành tấm'], ['bc', 'word', 'FFDE75', 'bản đồ của cả cánh|đồng nằm ngang bên ngoài.']], 4: [['tc', 'word', 'FFDE75', 'Còn khoảng cách|thì giấu ở đâu?'], ['tc', 'word', 'FFDE75', 'Bấm giờ riêng đoạn con ong|vừa chạy thẳng vừa lắc bụng.'], ['tc', 'word', 'FFDE75', 'Trong cùng điều kiện,|*đoạn lắc'], ['tc', 'word', 'FFDE75', 'kéo dài thường báo|thức ăn ở xa hơn.'], ['bc', 'word', 'FFDE75', 'Đến đây ta đã có|cách hỏi một con ong'], ['bc', 'word', 'FFDE75', 'rằng nó vừa bay bao xa.'], ['bc', 'word', 'FFDE75', 'Và bây giờ,|mời nó vào đường hầm.']], 5: [['tc', 'word', 'FFDE75', 'Trong một loạt thí nghiệm,|ong được tập bay'], ['tc', 'word', 'FFDE75', 'tới chỗ ăn nằm sâu|*sáu mét'], ['tc', 'word', 'FFDE75', 'bên trong một đường hầm hẹp.'], ['tc', 'word', 'FFDE75', 'Khi các vạch trên vách cứ|lần lượt vụt qua trước mắt,'], ['bc', 'word', 'FFDE75', 'chúng về tổ và nhảy như|thể vừa vượt qua một quãng'], ['bc', 'word', 'FFDE75', 'đường dài hơn nhiều.'], ['bc', 'word', 'FFDE75', '*Sáu mét|có gì ghê gớm thế?']], 6: [['tc', 'word', 'FFDE75', 'Bạn đã từng ngồi sát|cửa sổ tàu hỏa chưa?'], ['tc', 'word', 'FFDE75', 'Mấy cột rào ngay|cạnh đường ray lướt'], ['tc', 'word', 'FFDE75', 'qua nhanh đến hoa mắt.'], ['tc', 'word', 'FFDE75', 'Dãy núi phía xa|gần như đứng yên.'], ['tc', 'word', 'FFDE75', 'Cùng một chuyến tàu,|cùng tốc độ.'], ['bc', 'word', 'FFDE75', 'Chỉ vì|*ở gần,'], ['bc', 'word', 'FFDE75', 'hàng rào đã quét qua tầm|nhìn một quãng lớn hơn hẳn.'], ['bc', 'word', 'FFDE75', 'Vách hầm thì gần|mắt ong biết mấy.'], ['bc', 'word', 'FFDE75', 'Thử đoán chuyện gì xảy ra|nếu các cột rào nằm'], ['bc', 'word', 'FFDE75', 'ngang dọc theo đường ray.']], 7: [['tc', 'word', 'FFDE75', 'Giờ đến lượt|đổi giấy dán tường.'], ['tc', 'word', 'FFDE75', 'Cho các sọc chạy|dọc theo hướng bay.'], ['tc', 'word', 'FFDE75', 'Con ong tiến lên,|trước mắt nó vẫn'], ['tc', 'word', 'FFDE75', 'là vệt sáng dài ấy,|bên cạnh vẫn là vệt tối ấy.'], ['bc', 'word', 'FFDE75', 'Hình ảnh ít thay đổi hẳn.'], ['bc', 'word', 'FFDE75', 'Lần này, về đến tổ,|điệu nhảy của ong'], ['bc', 'word', 'FFDE75', 'lại báo một quãng đường|*rất ngắn.']], 8: [['tc', 'word', 'FFDE75', 'Thế là cái thước ta|đặt dưới sàn vẫn chỉ đúng'], ['tc', 'word', 'FFDE75', '*sáu mét|sau cả hai chuyến đi.'], ['tc', 'word', 'FFDE75', 'Còn chiếc thước của ong|thì cộng dồn những gì'], ['bc', 'word', 'FFDE75', 'trôi qua mắt nó|trên đường tới bữa ăn.'], ['bc', 'word', 'FFDE75', 'Bạn chẳng hề dời quán.'], ['bc', 'word', 'FFDE75', 'Bạn vừa kéo cả cánh đồng|qua trước mắt một con ong.']]}
GIU_CUM = {1: [], 2: ['có thể'], 3: [], 4: ['khoảng cách', 'đường hầm'], 5: ['đường hầm'], 6: ['tốc độ'], 7: ['hình ảnh'], 8: []}
CANH = [
    (1, 'Đường bay giữa tổ và đĩa mật', khung1, 16.8, False, False),
    (2, 'Ong mật trên mặt sáp', khung2, 17.783333333333335, 0.18, False),
    (3, 'Trục đứng trên tổ cạnh Mặt Trời', khung3, 17.416666666666668, 0.18, False),
    (4, 'Ong sắp chạy vào giữa vệt sáng', khung4, 16.283333333333335, 0.18, False),
    (5, 'Phối cảnh vách hầm hội tụ về đĩa thức ăn', khung5, 15.916666666666666, 0.18, False),
    (6, 'Khung cửa sổ tàu nhìn ra núi', khung6, 22.183333333333334, 0.18, False),
    (7, 'Các vạch cắt ngang hướng bay', khung7, 16.216666666666665, 0.18, False),
    (8, 'Hai hành trình ngang nhau cạnh thước', khung8, 15.0, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'nhe_nhang', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 14.96, 'am': 'paper', 'muc': -35, 'ly_do': 'Lật giấy lúc đổi sọc'}, {'khung': 2, 't_hh': 13.56, 'am': 'swish', 'muc': -35, 'ly_do': 'Rung ngắn tại trục lắc'}, {'khung': 4, 't_hh': 1.8, 'am': 'pop', 'muc': -35, 'ly_do': 'Tiếng bấm đồng hồ'}, {'khung': 5, 't_hh': 7.7, 'am': 'whoosh', 'muc': -35, 'ly_do': 'Gió lướt sát'}, {'khung': 7, 't_hh': 2.88, 'am': 'paper', 'muc': -35, 'ly_do': 'Tiếng thay giấy'}, {'khung': 8, 't_hh': 6.28, 'am': 'ding', 'muc': -35, 'ly_do': 'Hai chấm nhẹ kết phim'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
