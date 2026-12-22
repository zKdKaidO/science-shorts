"""Cả khu phố chuyển màu hồng, vì sao chỉ xoay hướng nhà đã đổi màu ảnh?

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

TEN = 'Cả khu phố chuyển màu hồng, vì sao chỉ xoay hướng nhà đã đổi màu ảnh?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'F39BFF', 'Mình có tấm ảnh|của một thành phố bên sông.'],
        ['tc', 'word', 'F39BFF', 'Bạn giúp mình|tìm ranh giới'],
        ['tc', 'word', 'F39BFF', 'giữa những dãy nhà|và khu rừng ở đây nhé.'],
        ['tc', 'word', 'F39BFF', 'Nếu bạn định tô|tất cả các chỗ'],
        ['tc', 'word', 'F39BFF', 'xanh lá thành rừng,|*khoan đã.'],
    ],
    2: [
        ['tc', 'word', 'F39BFF', 'Đường dài màu xanh này chạy|qua cả những dãy phố.'],
        ['tc', 'word', 'F39BFF', 'Còn|*một mảng hồng tím|rất nổi bên cạnh'],
        ['tc', 'word', 'F39BFF', 'lại kết thúc ngay chỗ|các con đường đổi hướng.'],
    ],
    3: [
        ['tc', 'word', 'F39BFF', 'Để khỏi lạc,|ta đi tìm một địa vật'],
        ['tc', 'word', 'F39BFF', 'dễ nhận ra trước.|Đây là|*hồ Pontchartrain.'],
        ['tc', 'word', 'F39BFF', 'Vắt qua nước có một cặp cầu|dài gần ba mươi chín cây số,'],
        ['tc', 'word', 'F39BFF', 'trên ảnh chỉ như|*một nét bút mảnh.'],
        ['tc', 'word', 'F39BFF', 'Từ đó đi về phía|thành phố,'],
        ['tc', 'word', 'F39BFF', 'bạn bắt đầu thấy|những mảng màu rất lạ.'],
        ['tc', 'word', 'F39BFF', 'Muốn đọc chúng,|trước hết phải biết'],
        ['tc', 'word', 'F39BFF', '*ai đã chiếu sáng|cho bức ảnh.'],
    ],
    4: [
        ['tc', 'word', 'F39BFF', 'Khi bạn giơ điện thoại|chụp phố ban ngày,'],
        ['tc', 'word', 'F39BFF', 'phần lớn ánh sáng|tới máy đã đi'],
        ['tc', 'word', 'F39BFF', 'từ Mặt Trời xuống phố|rồi phản xạ trở lại.'],
        ['tc', 'word', 'F39BFF', 'Còn vệ tinh chụp bức này|mang theo thiết bị radar.'],
        ['tc', 'word', 'F39BFF', 'Nó|*tự gửi sóng xuống'],
        ['tc', 'word', 'F39BFF', 'một bên đường bay|rồi đón phần quay về.'],
        ['tc', 'word', 'F39BFF', 'Người ta|*gán màu|cho những kênh tín hiệu'],
        ['tc', 'word', 'F39BFF', 'thu được để mắt|mình dễ phân biệt.'],
    ],
    5: [
        ['tc', 'word', 'F39BFF', 'Mình lấy hai tấm bìa|làm vỉa hè và tường nhà.'],
        ['tc', 'word', 'F39BFF', 'Một tia tới đúng hướng,|gặp mặt đường rồi gặp tường,'],
        ['tc', 'word', 'F39BFF', 'có thể|*quay ngược về phía|nó vừa đi tới.'],
        ['tc', 'word', 'F39BFF', 'Xoay cả góc|phố này đi một chút,'],
        ['tc', 'word', 'F39BFF', 'giữ nguyên nơi phát,|*đường trở về đã khác.'],
        ['tc', 'word', 'F39BFF', 'Các tấm bìa vẫn mang|màu cũ suốt từ đầu,'],
        ['tc', 'word', 'F39BFF', 'thế mà lượng tín hiệu máy|nhận được đã thay đổi.'],
    ],
    6: [
        ['tc', 'word', 'F39BFF', 'Ở một số nơi|trong thành phố,'],
        ['tc', 'word', 'F39BFF', 'những con đường chạy|*song song với đường bay|của vệ tinh.'],
        ['tc', 'word', 'F39BFF', 'Sóng dội mạnh|từ các công trình về máy,'],
        ['tc', 'word', 'F39BFF', 'trên tấm ảnh này chúng|nổi lên màu hồng tím.'],
        ['tc', 'word', 'F39BFF', 'Qua khu phố có các tòa|nhà xoay theo nhiều hướng'],
        ['tc', 'word', 'F39BFF', 'khác nhau,|*sóng bị tản đi|nhiều phía.'],
        ['tc', 'word', 'F39BFF', 'Một phần thành phố vì thế|lại hiện ra màu xanh.'],
    ],
    7: [
        ['tc', 'word', 'F39BFF', 'Bây giờ sang bờ bên kia,|ở phía tây sông Mississippi.'],
        ['tc', 'word', 'F39BFF', 'Trong tán rừng, cành|và lá cũng hướng đủ kiểu,'],
        ['tc', 'word', 'F39BFF', 'khiến sóng|đổi hướng nhiều lần'],
        ['tc', 'word', 'F39BFF', 'trước khi một phần|trở lại vệ tinh.'],
        ['tc', 'word', 'F39BFF', 'Rừng ở đây|*cũng có màu xanh sáng.'],
        ['tc', 'word', 'F39BFF', 'Bạn thấy|vấn đề rồi đấy.'],
        ['tc', 'word', 'F39BFF', 'Hai nơi trông giống|màu nhau có thể'],
        ['tc', 'word', 'F39BFF', 'khiến sóng tản đi|theo nhiều phía vì|*hai lý do khác hẳn.'],
    ],
    8: [
        ['tc', 'word', 'F39BFF', 'Mình trả bức ảnh|nguyên vẹn cho bạn.'],
        ['tc', 'word', 'F39BFF', 'Lần này, trước khi gọi|tên một mảng xanh,'],
        ['tc', 'word', 'F39BFF', 'mình sẽ nhìn xem|trong đó có những|*đường thẳng giao nhau'],
        ['tc', 'word', 'F39BFF', 'thành ô phố hay có tán|cây chạy men theo bờ sông.'],
        ['tc', 'word', 'F39BFF', 'Thứ tấm ảnh ghi|được rất giỏi'],
        ['tc', 'word', 'F39BFF', 'là cách mặt đất|trả lại tín hiệu.'],
        ['tc', 'word', 'F39BFF', 'Muốn biết ai|đã trả lời,'],
        ['tc', 'word', 'F39BFF', 'ta còn phải|*nhìn kỹ hàng xóm|của nó.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: []}
CANH = [
    (1, 'xanh_la_chua_chac_la_rung', khung1, 11.4, False, False),
    (2, 'dai_xanh_va_mang_hong', khung2, 9.066666666666666, 0.2, False),
    (3, 'cap_cau_qua_ho', khung3, 19.25, 0.2, False),
    (4, 'tu_gui_song_xuong', khung4, 19.066666666666666, 0.2, False),
    (5, 'hai_tam_bia', khung5, 19.65, 0.2, False),
    (6, 'pho_song_song_va_pho_xoay', khung6, 20.05, 0.2, False),
    (7, 'tan_rung_cung_xanh', khung7, 20.566666666666666, 0.2, False),
    (8, 'nhin_ky_hang_xom', khung8, 19.783333333333335, 0.2, False),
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
    "nhac": dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'bi_an', 4: 'bi_an', 5: 'bi_an', 6: 'bi_an', 7: 'bi_an', 8: 'bi_an'}, duck_db=-12, chuyen_giong=0, seed=1665),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'ranh giới', 'swish', -38, 'bút vẽ thử'),
        _cue(1, 'khoan đã', 'thud', -36, 'dừng lại'),
        _cue(2, 'Đường dài', 'swish', -37, 'men theo dải xanh'),
        _cue(2, 'một mảng hồng', 'glass_ping', -36, 'khoanh mảng hồng'),
        _cue(3, 'Đây là', 'reveal', -37, 'viền hồ'),
        _cue(3, 'Vắt qua nước', 'swish', -37, 'tô đường cầu'),
        _cue(3, 'về phía thành phố', 'pop', -37, 'tới thành phố'),
        _cue(4, 'Còn vệ tinh', 'whoosh', -37, 'sang vệ tinh'),
        _cue(4, 'tự gửi', 'shimmer', -37, 'phát sóng'),
        _cue(4, 'gán màu', 'pop', -37, 'ba kênh màu'),
        _cue(5, 'Một tia tới', 'glass_ping', -37, 'tia phát'),
        _cue(5, 'Xoay cả', 'swish', -36, 'xoay góc phố'),
        _cue(5, 'đã thay đổi', 'thud', -38, 'tín hiệu giảm'),
        _cue(6, 'Sóng dội mạnh', 'shimmer', -37, 'sóng dội về'),
        _cue(6, 'Qua khu phố', 'swish', -37, 'các nhà xoay'),
        _cue(6, 'hiện ra', 'reveal', -37, 'ảnh thật'),
        _cue(7, 'Trong tán', 'swish', -37, 'vào tán lá'),
        _cue(7, 'Rừng ở đây', 'reveal', -37, 'ảnh rừng'),
        _cue(7, 'hai lý do', 'glass_ping', -36, 'hai ô sáng viền'),
        _cue(8, 'những đường thẳng', 'pop', -37, 'kẻ ô phố'),
        _cue(8, 'Thứ tấm ảnh', 'whoosh', -38, 'về toàn cảnh'),
        _cue(8, 'nhìn kỹ', 'glass_ping', -35, 'mở vòng nhìn'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
