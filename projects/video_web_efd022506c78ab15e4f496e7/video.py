"""Bay về tổ giữa ban ngày, sao chim biển lại lệch về cùng một phía?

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

TEN = 'Bay về tổ giữa ban ngày, sao chim biển lại lệch về cùng một phía?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FFD76A', 'Bạn đang xem đường về nhà|của một con chim biển.'],
        ['tc', 'word', 'FFD76A', 'Tổ nằm trên|hòn đảo đằng kia.'],
        ['tc', 'word', 'FFD76A', 'Nếu mình căng một sợi|chỉ từ chỗ nó đang bay'],
        ['tc', 'word', 'FFD76A', 'về thẳng tổ,|bạn sẽ thấy nó đang|*bay hơi lệch.'],
    ],
    2: [
        ['tc', 'word', 'FFD76A', 'Gió thổi|à? Có thể lắm.'],
        ['tc', 'word', 'FFD76A', 'Nhưng khi chồng thêm đường|bay của rất nhiều con khác'],
        ['tc', 'word', 'FFD76A', 'lên, người ta nhận thấy|*một chuyện kỳ lạ|về phía chúng bay lệch.'],
    ],
    3: [
        ['tc', 'word', 'FFD76A', 'Để tìm thủ phạm,|mình muốn bạn cầm giúp một|*chiếc đồng hồ.'],
        ['tc', 'word', 'FFD76A', 'Giả sử sáng nay,'],
        ['tc', 'word', 'FFD76A', 'lúc đi dọc bãi biển|về phía nhà mình,'],
        ['tc', 'word', 'FFD76A', 'bạn thấy Mặt Trời|*chếch bên tay trái.'],
        ['tc', 'word', 'FFD76A', 'Chiều nay vẫn đi|theo hướng ấy,'],
        ['tc', 'word', 'FFD76A', 'bạn có còn đặt|Mặt Trời vào đúng'],
        ['tc', 'word', 'FFD76A', 'chỗ cũ bên|tay trái được không?'],
        ['tc', 'word', 'FFD76A', 'Nếu cứ làm vậy, bạn sẽ|*rẽ đi mất.'],
    ],
    4: [
        ['tc', 'word', 'FFD76A', 'Vậy muốn lấy Mặt Trời|làm mốc chỉ đường,'],
        ['tc', 'word', 'FFD76A', 'biết nó ở đâu trên|trời vẫn chưa đủ.'],
        ['tc', 'word', 'FFD76A', 'Ta còn cần biết bây giờ là|*lúc nào trong ngày'],
        ['tc', 'word', 'FFD76A', 'để bù lại phần|nó đã dịch đi.'],
        ['tc', 'word', 'FFD76A', 'Nhiều loài chim có thể|dùng nhịp ngày đêm'],
        ['tc', 'word', 'FFD76A', 'bên trong cơ thể|để làm việc đó.'],
        ['tc', 'word', 'FFD76A', 'Bình minh|là một dịp để chúng'],
        ['tc', 'word', 'FFD76A', '*chỉnh lại giờ|theo nơi đang ở.'],
    ],
    5: [
        ['tc', 'word', 'FFD76A', 'Bây giờ|theo một con chim'],
        ['tc', 'word', 'FFD76A', 'ở ngoài khơi phía tây|nước Anh và Ireland.'],
        ['tc', 'word', 'FFD76A', 'Để tìm thức ăn, có con bay|về phía tây xa tới|*cả nghìn cây số.'],
        ['tc', 'word', 'FFD76A', 'Sáng hôm sau,'],
        ['tc', 'word', 'FFD76A', 'khi nó thấy Mặt Trời|vừa lên ở chỗ kiếm ăn,'],
        ['tc', 'word', 'FFD76A', 'tại hòn đảo có tổ của nó|ở xa về phía đông,'],
        ['tc', 'word', 'FFD76A', 'Mặt Trời đã|*mọc được một lúc rồi.'],
    ],
    6: [
        ['tc', 'word', 'FFD76A', 'Nếu nó bay thật nhanh|về phía đông ngay'],
        ['tc', 'word', 'FFD76A', 'trong ngày, nó liên tục|đi vào những nơi có giờ'],
        ['tc', 'word', 'FFD76A', 'theo Mặt Trời muộn hơn số|giờ cơ thể đang báo.'],
        ['tc', 'word', 'FFD76A', 'Độ chênh có thể lên đến|*khoảng một giờ.'],
        ['tc', 'word', 'FFD76A', 'Với cách tính hướng|dựa vào Mặt Trời,'],
        ['tc', 'word', 'FFD76A', 'người ta còn dự|đoán được chiều sai.'],
        ['tc', 'word', 'FFD76A', 'Trên bản đồ nhìn|từ trên xuống,'],
        ['tc', 'word', 'FFD76A', 'hướng bay|về có xu hướng xoay|*theo chiều kim đồng hồ.'],
    ],
    7: [
        ['tc', 'word', 'FFD76A', 'Nhóm ở Oxford có trong tay|*hơn ba nghìn sáu trăm chuyến|kiếm ăn của hơn một nghìn'],
        ['tc', 'word', 'FFD76A', 'con chim, ghi|lại suốt hai mươi năm.'],
        ['tc', 'word', 'FFD76A', 'Họ so chỗ lệch|thật với chỗ lệch'],
        ['tc', 'word', 'FFD76A', 'dự đoán theo đường đi|và vị trí Mặt Trời.'],
        ['tc', 'word', 'FFD76A', 'Cách giải thích bằng chiếc|*đồng hồ sinh học chậm giờ'],
        ['tc', 'word', 'FFD76A', 'khớp dữ liệu tốt|hơn cả phương án'],
        ['tc', 'word', 'FFD76A', 'dựa vào thay đổi|từ trường Trái Đất.'],
    ],
    8: [
        ['tc', 'word', 'FFD76A', 'Mình trả lại đường bay|ban đầu cho bạn xem.'],
        ['tc', 'word', 'FFD76A', 'Chỉ nhìn một con, ta khó|biết nó đang tránh gió,'],
        ['tc', 'word', 'FFD76A', 'tìm thêm cá hay thực|sự nhầm hướng.'],
        ['tc', 'word', 'FFD76A', 'Nhưng hàng nghìn|chuyến bay cùng để lại|*một kiểu sai rất riêng.'],
        ['tc', 'word', 'FFD76A', 'Thật thú vị, nếu con nào|cũng bay thẳng tắp về tổ,'],
        ['tc', 'word', 'FFD76A', 'có khi chúng ta'],
        ['tc', 'word', 'FFD76A', 'lại khó nhận ra|*chiếc đồng hồ|chúng mang theo bên mình.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: ['nghìn cây số'], 6: ['một giờ'], 7: [], 8: []}
CANH = [
    (1, 'soi_chi', khung1, 11.133333333333333, False, False),
    (2, 'nhieu_duong', khung2, 8.55, 0.2, False),
    (3, 'bai_bien', khung3, 17.716666666666665, 0.2, False),
    (4, 'bu_gio', khung4, 18.1, 0.2, False),
    (5, 'hai_binh_minh', khung5, 16.95, 0.2, False),
    (6, 'dong_ho_cham', khung6, 21.383333333333333, 0.2, False),
    (7, 'ba_nghin', khung7, 20.733333333333334, 0.2, False),
    (8, 'con_chim_mang_dong_ho', khung8, 20.433333333333334, 0.2, False),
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
    "nhac": dict(mood={1: 'kham_pha', 2: 'kham_pha', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'kham_pha', 7: 'kham_pha', 8: 'nhe_nhang'}, duck_db=-12, chuyen_giong=0, seed=666),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'sợi chỉ', 'swish', -34, 'sợi chỉ căng ra'),
        _cue(1, 'hơi lệch', 'glass_ping', -36, 'khoảng lệch sáng lên'),
        _cue(2, 'chồng thêm', 'shimmer', -36, 'các đường bay hiện dần'),
        _cue(3, 'chiếc đồng hồ', 'pop', -35, 'đồng hồ hiện ra'),
        _cue(3, 'Chiều nay', 'whoosh', -37, 'Mặt Trời đổi bên'),
        _cue(3, 'rẽ đi', 'swish', -35, 'dấu chân vòng đi'),
        _cue(4, 'bù lại', 'swish', -36, 'góc nắng đổi'),
        _cue(4, 'Bình minh', 'reveal', -35, 'bình minh ló'),
        _cue(4, 'chỉnh lại', 'glass_ping', -36, 'kim đồng hồ chỉnh lại'),
        _cue(5, 'bay về phía tây', 'swish', -36, 'chim bay ra khơi'),
        _cue(5, 'Mặt Trời vừa lên', 'reveal', -36, 'vạch sáng chạm chim'),
        _cue(6, 'thật nhanh', 'whoosh', -37, 'chim lao về đông'),
        _cue(6, 'một giờ', 'glass_ping', -35, 'độ chênh hiện ra'),
        _cue(6, 'xoay theo', 'swish', -35, 'mũi tên xoay'),
        _cue(7, 'ba nghìn', 'shimmer', -36, 'đường bay dày lên'),
        _cue(7, 'chậm giờ', 'reveal', -35, 'đồng hồ khớp dữ liệu'),
        _cue(8, 'hàng nghìn', 'whoosh', -36, 'đàn chim lướt qua'),
        _cue(8, 'chiếc đồng hồ', 'glass_ping', -35, 'đồng hồ sáng lên'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
