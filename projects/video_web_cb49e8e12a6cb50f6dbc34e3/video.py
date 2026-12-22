"""Vòng sáng đỏ trên đầu cơn giông đang chạy đi đâu?

Thiết kế từng khung ở shot_plan.md. Mốc hình và chữ lấy từ WAV đã duyệt trong voice/.
"""
from pathlib import Path
from core.chu_dong import bind, layout
from tools import loi_doc
from .kit import at
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8

TEN = 'Vòng sáng đỏ trên đầu cơn giông đang chạy đi đâu?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FF7A92', 'Nếu hôm ấy đứng cạnh|người quay phim ở Ý,'],
        ['tc', 'word', 'FF7A92', 'có lẽ mình sẽ chĩa máy xuống|*thấp hơn một chút.'],
        ['tc', 'word', 'FF7A92', 'Cơn giông ở xa ngoài biển,|ai cũng chờ tia sét lóe lên|*bên dưới mây.'],
    ],
    2: [
        ['tc', 'word', 'FF7A92', 'May mà người|quay đã chừa'],
        ['tc', 'word', 'FF7A92', 'cả một khoảng trời|lớn phía trên.'],
        ['tc', 'word', 'FF7A92', '*Trong đúng một khung hình,'],
        ['tc', 'word', 'FF7A92', 'ở đó hiện ra những tua|đỏ và một cái vòng sáng|*rộng đến khó tin.'],
    ],
    3: [
        ['tc', 'word', 'FF7A92', 'Bạn cứ tìm phần trông'],
        ['tc', 'word', 'FF7A92', 'giống mấy|*con sứa treo ngược|trước.'],
        ['tc', 'word', 'FF7A92', 'Đó là một kiểu lóe sáng|ngắn ở tầng khí quyển cao,'],
        ['tc', 'word', 'FF7A92', 'có thể xuất hiện|sau phóng điện'],
        ['tc', 'word', 'FF7A92', 'trong cơn giông|phía dưới.'],
        ['tc', 'word', 'FF7A92', 'Trong không khí Trái Đất có|*nhiều phân tử nitơ.'],
        ['tc', 'word', 'FF7A92', 'Khi nhận năng lượng|rồi phát sáng,'],
        ['tc', 'word', 'FF7A92', 'chúng góp vào màu đỏ|mà máy quay ghi được.'],
        ['tc', 'word', 'FF7A92', 'Còn cái vòng mảnh|phía ngoài lại là|*câu chuyện khác.'],
    ],
    4: [
        ['tc', 'word', 'FF7A92', 'Mình lấy một quả bóng|trong suốt,'],
        ['tc', 'word', 'FF7A92', 'giữ tâm của nó bên dưới|*một tấm kính nằm ngang.'],
        ['tc', 'word', 'FF7A92', 'Bây giờ cho quả bóng lớn|dần, còn tâm đứng yên.'],
        ['tc', 'word', 'FF7A92', 'Lúc đầu nó|chưa chạm kính.'],
        ['tc', 'word', 'FF7A92', 'Rồi tới đúng|*một điểm tiếp xúc.'],
        ['tc', 'word', 'FF7A92', 'Bạn nhìn từ trên|xuống xem.'],
        ['tc', 'word', 'FF7A92', 'Nếu cho mặt bóng đi xuyên|qua tấm kính trong mô hình,'],
        ['tc', 'word', 'FF7A92', 'vết giao của hai mặt bây giờ|*có hình gì?'],
    ],
    5: [
        ['tc', 'word', 'FF7A92', '*Một đường tròn.'],
        ['tc', 'word', 'FF7A92', 'Quả bóng càng lớn,'],
        ['tc', 'word', 'FF7A92', 'đường tròn càng loang|ra xa điểm chạm đầu tiên.'],
        ['tc', 'word', 'FF7A92', 'Mình chấm một dấu lên|kính rồi âm thầm chờ.'],
        ['tc', 'word', 'FF7A92', 'Đường tròn|*đi qua dấu ấy rất nhanh.'],
        ['tc', 'word', 'FF7A92', 'Thế mà từ đầu|đến giờ tấm kính|*chưa hề xê dịch,'],
        ['tc', 'word', 'FF7A92', 'cũng chẳng có một giọt|mực nào chạy từ tâm'],
        ['tc', 'word', 'FF7A92', 'vòng tròn tới chỗ|mình vừa đánh dấu.'],
    ],
    6: [
        ['tc', 'word', 'FF7A92', 'Giờ thay tâm bóng|bằng nơi vừa có một cú'],
        ['tc', 'word', 'FF7A92', 'phóng điện mạnh|trong cơn giông.'],
        ['tc', 'word', 'FF7A92', 'Từ đó có thể phát đi|*một xung điện từ|lan rất nhanh.'],
        ['tc', 'word', 'FF7A92', 'Thay tấm kính bằng vùng|khí quyển ở cao phía trên.'],
        ['tc', 'word', 'FF7A92', 'Khi xung tới, nó có thể|*truyền năng lượng|cho các hạt mang điện ở đó.'],
        ['tc', 'word', 'FF7A92', 'Qua những va chạm,'],
        ['tc', 'word', 'FF7A92', 'các phân tử khí|nhận năng lượng rồi|*lóe sáng.'],
    ],
    7: [
        ['tc', 'word', 'FF7A92', 'Vùng gần ngay|phía trên cơn giông|*nhận xung trước.'],
        ['tc', 'word', 'FF7A92', 'Những chỗ ở xa hơn nhận nó|*muộn hơn một chút.'],
        ['tc', 'word', 'FF7A92', 'Mỗi chỗ chỉ sáng|rất ngắn rồi tắt,'],
        ['tc', 'word', 'FF7A92', 'nên thay vì cả một cái đĩa|đỏ cứ sáng mãi,'],
        ['tc', 'word', 'FF7A92', 'ta có thể nhìn thấy|*một vành đang mở rộng.'],
        ['tc', 'word', 'FF7A92', 'Lớp không khí thật có bề|dày và Trái Đất cũng cong,'],
        ['tc', 'word', 'FF7A92', 'nên chiếc kính'],
        ['tc', 'word', 'FF7A92', 'phẳng chỉ giúp mình|hình dung bước đầu.'],
    ],
    8: [
        ['tc', 'word', 'FF7A92', 'Trở lại bức ảnh,|mình vẫn thấy'],
        ['tc', 'word', 'FF7A92', 'mấy cái tua đỏ ở giữa|và đường vòng mỏng ở xa.'],
        ['tc', 'word', 'FF7A92', 'Lần này nếu bạn|hỏi cái gì đã chạy'],
        ['tc', 'word', 'FF7A92', 'từ giữa ra tận|mép nhanh đến thế,'],
        ['tc', 'word', 'FF7A92', 'mình sẽ chỉ vào|*dấu chấm còn nguyên|trên tấm kính.'],
        ['tc', 'word', 'FF7A92', 'Điều đã di chuyển là|*nơi vừa kịp sáng lên.'],
        ['tc', 'word', 'FF7A92', 'Những phân tử phát|sáng ở mép vòng vốn|*đã ở ngoài đó từ trước.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: []}
CANH = [
    (1, 'may_quay_chia_xuong_thap', khung1, 10.3, False, False),
    (2, 'khoang_troi_lon_phia_tren', khung2, 10.033333333333333, 0.2, False),
    (3, 'con_sua_treo_nguoc', khung3, 22.0, 0.2, False),
    (4, 'qua_bong_cham_tam_kinh', khung4, 20.166666666666668, 0.2, False),
    (5, 'dau_cham_khong_xe_dich', khung5, 18.916666666666668, 0.2, False),
    (6, 'xung_dien_tu_len_cao', khung6, 19.166666666666668, 0.2, False),
    (7, 'cho_gan_truoc_cho_xa_sau', khung7, 20.6, 0.2, False),
    (8, 'dau_cham_con_nguyen', khung8, 19.516666666666666, 0.2, False),
]
LOI = {int(k): " ".join(v["hien_thi"].split()) for k, v in loi_doc.doc(GOC / "voice" / "loi_doc.json")["khung"].items()}
MOC = loi_doc.nhip_chu(GOC / "voice")
cards = {k: layout(LOI[k], DAN_CHU[k], D, MOC.get(f"{k:02d}", ()), keep=GIU_CUM[k]) for k, _, _, D, *_ in CANH}
CUES = {}
KHUNG = [(k, ten, bind(fn, cards[k]), D, vao, ra) for k, ten, fn, D, vao, ra in CANH]


def _cue(k, moc, am, muc, ly_do):
    return dict(khung=k, t_hh=round(at(k, moc) if isinstance(moc, str) else moc, 3), am=am, muc=muc, ly_do=ly_do)


AM_THANH = {
    "phien_ban": 2, "giong": dict(preset="ban_B", loc_click=True),
    "nhac": dict(mood={1: 'khong_gian', 2: 'khong_gian', 3: 'khong_gian', 4: 'khong_gian', 5: 'khong_gian', 6: 'khong_gian', 7: 'khong_gian', 8: 'khong_gian'}, duck_db=-12, chuyen_giong=0, seed=1850),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'chĩa máy', 'swish', -38, 'khung ngắm hạ'),
        _cue(1, 'tia sét', 'crackle', -37, 'sét trong mây'),
        _cue(2, 'những tua đỏ', 'shimmer', -36, 'tua đỏ'),
        _cue(2, 'vòng sáng', 'reveal', -37, 'vành'),
        _cue(3, 'phát sáng', 'glass_ping', -37, 'phân tử sáng'),
        _cue(3, 'Còn cái vòng', 'reveal', -38, 'khoanh vành'),
        _cue(4, 'một quả bóng', 'pop', -38, 'bóng hiện'),
        _cue(4, 'đúng một điểm', 'glass_ping', -36, 'chạm kính'),
        _cue(4, 'đi xuyên', 'swish', -38, 'xuyên qua'),
        _cue(5, 'Một đường tròn', 'shimmer', -38, 'vòng nở'),
        _cue(5, 'Mình chấm', 'pop', -36, 'chấm dấu'),
        _cue(5, 'đi qua dấu', 'swish', -36, 'vòng quét qua'),
        _cue(6, 'cú phóng điện', 'crackle', -36, 'sét'),
        _cue(6, 'phát đi một xung', 'whoosh', -37, 'xung lan'),
        _cue(6, 'va chạm', 'pop', -38, 'va chạm'),
        _cue(7, 'nhận xung trước', 'glass_ping', -37, 'giữa sáng'),
        _cue(7, 'một vành đang', 'shimmer', -36, 'vành nở'),
        _cue(7, 'bề dày', 'swish', -38, 'lớp dày lên'),
        _cue(8, 'mình sẽ chỉ', 'pop', -37, 'dấu xanh'),
        _cue(8, 'nơi vừa kịp', 'shimmer', -37, 'vòng quét'),
        _cue(8, 'ở ngoài đó', 'glass_ping', -35, 'mép vòng'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
