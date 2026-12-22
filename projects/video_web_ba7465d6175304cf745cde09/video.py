"""Máy bay bớt gây tiếng nổ, sao phi công lại mất cửa sổ phía trước?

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

TEN = 'Máy bay bớt gây tiếng nổ, sao phi công lại mất cửa sổ phía trước?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', '9BE870', 'Bạn thử ngồi vào ghế|lái chiếc máy bay này.'],
        ['tc', 'word', '9BE870', 'Bên trái có cửa kính,|bên phải cũng có.'],
        ['tc', 'word', '9BE870', 'Nhưng ngay trước mặt,'],
        ['tc', 'word', '9BE870', 'đúng chỗ lẽ ra mình phải|nhìn thấy đường băng,|*lại là một màn hình.'],
    ],
    2: [
        ['tc', 'word', '9BE870', 'Vì sao phải|bỏ ô kính này?'],
        ['tc', 'word', '9BE870', 'Muốn hiểu, bạn|*thử đứng dưới đất|nghe tiếng máy bay lướt qua.'],
    ],
    3: [
        ['tc', 'word', '9BE870', 'Mình đặt một|*máy đo áp suất|ngay cạnh người ấy.'],
        ['tc', 'word', '9BE870', 'Ở rất xa phía trên,|một chiếc máy bay'],
        ['tc', 'word', '9BE870', 'đang rẽ không khí|để tiến về phía trước.'],
        ['tc', 'word', '9BE870', 'Không chỉ cái mũi,|từng chỗ thân phình ra,'],
        ['tc', 'word', '9BE870', 'từng mép cánh và cửa hút khí|đều làm thay đổi áp suất.'],
        ['tc', 'word', '9BE870', 'Nếu có cách nhìn thấy|không khí bị nén ở đâu,'],
        ['tc', 'word', '9BE870', 'quanh thân máy bay|sẽ hiện lên|*khá nhiều đường.'],
    ],
    4: [
        ['tc', 'word', '9BE870', 'Khi máy bay đi|nhanh hơn âm thanh,'],
        ['tc', 'word', '9BE870', 'những thay đổi ấy có thể|dồn thành các mặt sóng'],
        ['tc', 'word', '9BE870', 'mà qua đó áp suất|*nhảy vọt rất đột ngột.'],
        ['tc', 'word', '9BE870', 'Chúng đi|ra xa máy bay.'],
        ['tc', 'word', '9BE870', 'Trên đường|xuống mặt đất,'],
        ['tc', 'word', '9BE870', 'nhiều mặt sóng|có thể nhập lại.'],
        ['tc', 'word', '9BE870', 'Thế là từ rất nhiều thay|đổi nhỏ dọc theo cả thân'],
        ['tc', 'word', '9BE870', 'máy bay, người|dưới này lại nhận được|*vài cú thay đổi lớn.'],
    ],
    5: [
        ['tc', 'word', '9BE870', 'Bạn nhìn cây kim|trên máy đo.'],
        ['tc', 'word', '9BE870', 'Chỗ đáng chú ý là nó|*bị hất nhanh đến thế nào.'],
        ['tc', 'word', '9BE870', 'Tai người cũng nhận|chính những biến đổi'],
        ['tc', 'word', '9BE870', 'áp suất đó|thành tiếng nổ.'],
        ['tc', 'word', '9BE870', 'Giờ thay vì tìm cách|bọc một lớp cách âm'],
        ['tc', 'word', '9BE870', 'quanh động cơ, nhóm thiết|kế thử một việc khác.'],
        ['tc', 'word', '9BE870', 'Liệu có thể làm|cho mấy cú nhảy'],
        ['tc', 'word', '9BE870', 'áp suất tới dưới này|*cách nhau ra một chút|không?'],
    ],
    6: [
        ['tc', 'word', '9BE870', 'Đó là lúc chiếc mũi dài|bất thường xuất hiện.'],
        ['tc', 'word', '9BE870', 'Trên chiếc máy bay|thử nghiệm của NASA,'],
        ['tc', 'word', '9BE870', 'riêng mũi đã chiếm|*gần một phần ba|chiều dài cả máy bay.'],
        ['tc', 'word', '9BE870', 'Dọc đường không khí đi qua,|hình dáng thon dài'],
        ['tc', 'word', '9BE870', 'được tính để chia tác|động phía trước thành|*nhiều sóng nhỏ.'],
        ['tc', 'word', '9BE870', 'Gầm được làm nhẵn,|còn động cơ chuyển lên trên,'],
        ['tc', 'word', '9BE870', 'nơi cánh giúp che|bớt sóng từ cửa hút.'],
    ],
    7: [
        ['tc', 'word', '9BE870', 'Nhưng chiếc mũi|dài ấy đẩy'],
        ['tc', 'word', '9BE870', 'chỗ ngồi của phi|công lùi xa về sau.'],
        ['tc', 'word', '9BE870', 'Nếu làm một vòm kính|nhô lên thật cao'],
        ['tc', 'word', '9BE870', 'cho dễ nhìn qua mũi,|ta lại đưa vào đường đi'],
        ['tc', 'word', '9BE870', 'của không khí|*một chỗ phình|mà mình vừa vất vả tránh.'],
        ['tc', 'word', '9BE870', 'Thế là phía trước|buồng lái'],
        ['tc', 'word', '9BE870', 'không có cửa kính|nhìn thẳng.'],
        ['tc', 'word', '9BE870', 'Hình ảnh bên ngoài được|*camera chuyển tới|màn hình trước mặt phi công.'],
    ],
    8: [
        ['tc', 'word', '9BE870', 'Trở lại máy đo|dưới đất nhé.'],
        ['tc', 'word', '9BE870', 'Điều người ta muốn'],
        ['tc', 'word', '9BE870', 'đạt tới là|*một tiếng thụp nhẹ hơn|khi máy bay vượt qua,'],
        ['tc', 'word', '9BE870', 'dù nó vẫn đang bay|nhanh hơn âm thanh.'],
        ['tc', 'word', '9BE870', 'Còn trên kia,|một trong những cái giá'],
        ['tc', 'word', '9BE870', 'cho tiếng thụp ấy nằm|ngay trước mắt người lái.'],
        ['tc', 'word', '9BE870', 'Nhìn về phía đường băng,|anh phải nhìn qua|*mắt của một chiếc máy quay.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: []}
CANH = [
    (1, 'man_hinh_truoc_mat', khung1, 10.833333333333334, False, False),
    (2, 'xuong_dat_ma_nghe', khung2, 5.95, 0.2, False),
    (3, 'may_do_va_nhung_duong_nen', khung3, 19.966666666666665, 0.2, False),
    (4, 'cac_mat_song_nhap_lai', khung4, 19.75, 0.2, False),
    (5, 'cay_kim_bi_hat', khung5, 19.383333333333333, 0.2, False),
    (6, 'chiec_mui_dai', khung6, 21.383333333333333, 0.2, False),
    (7, 'vom_kinh_va_camera', khung7, 20.7, 0.2, False),
    (8, 'tieng_thup_va_mat_may_quay', khung8, 18.033333333333335, 0.2, False),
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
    "nhac": dict(mood={1: 'kham_pha', 2: 'kham_pha', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'kham_pha', 7: 'kham_pha', 8: 'kham_pha'}, duck_db=-12, chuyen_giong=0, seed=1554),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'Bên trái', 'pop', -37, 'kính trái sáng'),
        _cue(1, 'lại là', 'reveal', -35, 'màn hình bật'),
        _cue(2, 'dưới đất', 'whoosh', -37, 'hạ xuống mặt đất'),
        _cue(3, 'máy đo', 'pop', -37, 'máy đo đặt xuống'),
        _cue(3, 'từng chỗ thân', 'glass_ping', -38, 'điểm phình sáng'),
        _cue(3, 'Nếu có cách', 'reveal', -37, 'ảnh đường nén'),
        _cue(4, 'nhanh hơn âm thanh', 'whoosh', -37, 'vượt âm'),
        _cue(4, 'nhập lại', 'swish', -37, 'sóng dồn'),
        _cue(4, 'vài cú', 'thud', -34, 'cú áp suất'),
        _cue(5, 'hất nhanh', 'thud', -34, 'kim giật'),
        _cue(5, 'tiếng nổ', 'crackle', -37, 'âm tới tai'),
        _cue(5, 'cách nhau ra', 'swish', -37, 'cú lớn tách ra'),
        _cue(6, 'riêng mũi', 'reveal', -37, 'thước đo mũi'),
        _cue(6, 'thành nhiều', 'shimmer', -37, 'sóng nhỏ tách'),
        _cue(6, 'chuyển lên trên', 'swish', -37, 'động cơ lên lưng'),
        _cue(7, 'lùi xa', 'swish', -37, 'ghế lùi'),
        _cue(7, 'một chỗ phình', 'thud', -37, 'sóng đỏ'),
        _cue(7, 'Hình ảnh', 'glass_ping', -36, 'tín hiệu camera'),
        _cue(8, 'tiếng thụp', 'thud', -38, 'tiếng nhẹ'),
        _cue(8, 'Còn trên kia', 'whoosh', -37, 'lên cao'),
        _cue(8, 'mắt của', 'glass_ping', -35, 'ống kính sáng'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
