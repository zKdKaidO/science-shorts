"""Muốn biết ngoài khơi có nhiều cá, sao lại đi cân hải cẩu?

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

TEN = 'Muốn biết ngoài khơi có nhiều cá, sao lại đi cân hải cẩu?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FF9E57', 'Bạn cần biết năm nay đám|cá sống ở khoảng nước sâu'],
        ['tc', 'word', 'FF9E57', 'ngoài Thái Bình Dương có dễ|tìm hơn năm ngoái không.'],
        ['tc', 'word', 'FF9E57', 'Mình hẹn bạn ở|*một bãi cát tại California.'],
    ],
    2: [
        ['tc', 'word', 'FF9E57', 'Dụng cụ đầu tiên|muốn bạn xem|*là một cái cân.'],
        ['tc', 'word', 'FF9E57', 'Còn nhân vật sắp bước lên|cân là một con hải cẩu voi'],
        ['tc', 'word', 'FF9E57', 'vừa trở về sau|nhiều tháng ngoài biển.'],
        ['tc', 'word', 'FF9E57', 'Chỗ này cách|đàn cá xa lắm rồi.'],
    ],
    3: [
        ['tc', 'word', 'FF9E57', 'Đi cùng nó ra khơi|một đoạn nhé.'],
        ['tc', 'word', 'FF9E57', 'Nắng còn xuyên xuống|được lớp nước trên cùng.'],
        ['tc', 'word', 'FF9E57', 'Từ khoảng hai trăm|đến một nghìn mét'],
        ['tc', 'word', 'FF9E57', 'bên dưới là vùng|ánh sáng yếu dần,'],
        ['tc', 'word', 'FF9E57', 'thường được gọi là|*tầng chạng vạng.'],
        ['tc', 'word', 'FF9E57', 'Ở đó có rất nhiều cá.'],
        ['tc', 'word', 'FF9E57', 'Nhưng nếu cho một chiếc tàu|đi kéo lưới lấy mẫu,'],
        ['tc', 'word', 'FF9E57', 'ta chỉ chạm được vào|*một phần nhỏ xíu|của cả vùng biển mênh mông.'],
    ],
    4: [
        ['tc', 'word', 'FF9E57', 'Những con hải cẩu voi|lại có lý do'],
        ['tc', 'word', 'FF9E57', 'để quay xuống đó hết|lần này đến lần khác.'],
        ['tc', 'word', 'FF9E57', 'Chúng cần ăn.'],
        ['tc', 'word', 'FF9E57', 'Các nhà nghiên cứu|theo dõi hành trình'],
        ['tc', 'word', 'FF9E57', 'và hoạt động|kiếm mồi của chúng.'],
        ['tc', 'word', 'FF9E57', 'Trong một chuyến đi|khoảng bảy tháng,'],
        ['tc', 'word', 'FF9E57', 'trung bình một con có thể|thực hiện chừng'],
        ['tc', 'word', 'FF9E57', '*bảy mươi lăm nghìn lần|cố bắt mồi.'],
        ['tc', 'word', 'FF9E57', 'Bạn để ý giúp|mình chữ cố nhé.'],
    ],
    5: [
        ['tc', 'word', 'FF9E57', 'Nếu mình|thả câu cả buổi,'],
        ['tc', 'word', 'FF9E57', '*giật cần một trăm lần|mà vớt lên được có vài|con thì bạn đâu thể ghi'],
        ['tc', 'word', 'FF9E57', 'vào sổ rằng mình bắt|được một trăm con cá.'],
        ['tc', 'word', 'FF9E57', 'Ở đây cũng vậy.|Số lần con vật|*tìm cách bắt mồi'],
        ['tc', 'word', 'FF9E57', 'cho ta biết nó|đã thử nhiều tới đâu.'],
        ['tc', 'word', 'FF9E57', 'Còn để xem chuyến đi|có bõ công,'],
        ['tc', 'word', 'FF9E57', 'mình quay lại chỗ|cái cân trên bãi cát.'],
    ],
    6: [
        ['tc', 'word', 'FF9E57', 'Trong tháng ngày|đi săn, thức ăn|*mang năng lượng vào cơ thể.'],
        ['tc', 'word', 'FF9E57', 'Mỗi cú lặn,|mỗi chặng bơi và cả việc'],
        ['tc', 'word', 'FF9E57', 'duy trì sự sống đều|tiêu tốn một phần.'],
        ['tc', 'word', 'FF9E57', '*So khối lượng|lúc đi và lúc trở về,'],
        ['tc', 'word', 'FF9E57', 'cùng thông tin|theo dõi trên biển,'],
        ['tc', 'word', 'FF9E57', 'ta có thêm manh mối|về phần con vật đã tích lũy'],
        ['tc', 'word', 'FF9E57', 'được sau khi trang trải|cho cả hành trình dài.'],
    ],
    7: [
        ['tc', 'word', 'FF9E57', 'Bây giờ thử tính|cho mười bốn con,'],
        ['tc', 'word', 'FF9E57', 'mỗi con bảy mươi lăm nghìn|lần thử như mức trung bình.'],
        ['tc', 'word', 'FF9E57', 'Cộng lại đã|*hơn một triệu lần.'],
        ['tc', 'word', 'FF9E57', 'Lặp việc theo dõi|qua nhiều năm,'],
        ['tc', 'word', 'FF9E57', 'nếu nhiều con cùng|kiếm ăn kém đi,'],
        ['tc', 'word', 'FF9E57', 'đó là dấu hiệu|đáng để kiểm tra.'],
        ['tc', 'word', 'FF9E57', 'Có thể mồi khó tìm hơn,|cũng có thể chúng phải'],
        ['tc', 'word', 'FF9E57', 'bơi xa hơn hoặc gặp loại|mồi ít năng lượng hơn.'],
    ],
    8: [
        ['tc', 'word', 'FF9E57', 'Vậy cuối ngày mình|có thể ghi lên bảng'],
        ['tc', 'word', 'FF9E57', 'ngoài biển còn đúng|bao nhiêu con cá không?'],
        ['tc', 'word', 'FF9E57', '*Cái cân không trả lời được|câu ấy.'],
        ['tc', 'word', 'FF9E57', 'Nó giúp mình|trả lời một câu'],
        ['tc', 'word', 'FF9E57', 'gần với cuộc sống|của con vật hơn.'],
        ['tc', 'word', 'FF9E57', 'Với một kẻ đã lặn tìm|thức ăn suốt nhiều tháng,'],
        ['tc', 'word', 'FF9E57', 'năm nay biển có dễ|kiếm sống không?'],
        ['tc', 'word', 'FF9E57', 'Và nó mang một phần|câu trả lời về ngay'],
        ['tc', 'word', 'FF9E57', '*dưới lớp da|của mình.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: ['bảy mươi lăm nghìn', 'bảy tháng'], 5: [], 6: [], 7: ['một triệu', 'mười bốn', 'bảy mươi lăm nghìn'], 8: []}
CANH = [
    (1, 'hen_o_bai_cat', khung1, 9.833333333333334, False, False),
    (2, 'buoc_len_can', khung2, 11.066666666666666, 0.2, False),
    (3, 'tang_chang_vang', khung3, 20.583333333333332, 0.2, False),
    (4, 'lan_co_bat_moi', khung4, 17.366666666666667, 0.2, False),
    (5, 'giat_can_tram_lan', khung5, 18.35, 0.2, False),
    (6, 'nang_luong_vao_ra', khung6, 18.8, 0.2, False),
    (7, 'hon_mot_trieu_lan', khung7, 19.85, 0.2, False),
    (8, 'cau_tra_loi_duoi_da', khung8, 20.166666666666668, 0.2, False),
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
    "nhac": dict(mood={1: 'nhe_nhang', 2: 'nhe_nhang', 3: 'nhe_nhang', 4: 'nhe_nhang', 5: 'nhe_nhang', 6: 'nhe_nhang', 7: 'nhe_nhang', 8: 'nhe_nhang'}, duck_db=-12, chuyen_giong=0, seed=1406),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 0.3, 'bubble', -37, 'dưới nước'),
        _cue(1, 'Mình hẹn', 'whoosh', -36, 'lên bãi cát'),
        _cue(2, 'là một cái cân', 'thud', -35, 'cân đặt xuống'),
        _cue(2, 'Chỗ này', 'swish', -37, 'hải cẩu trườn lên cân'),
        _cue(3, 'ra khơi', 'bubble', -36, 'lặn xuống'),
        _cue(3, 'tầng chạng', 'reveal', -37, 'tầng nước hiện'),
        _cue(4, 'Chúng cần ăn', 'swish', -36, 'cú đớp'),
        _cue(4, 'bảy mươi lăm', 'shimmer', -38, 'bộ đếm chạy'),
        _cue(5, 'giật cần', 'swish', -35, 'giật cần'),
        _cue(5, 'chỗ cái cân', 'reveal', -37, 'cân trở lại'),
        _cue(6, 'mang năng lượng', 'shimmer', -37, 'năng lượng vào'),
        _cue(6, 'tiêu tốn', 'whoosh', -38, 'năng lượng ra'),
        _cue(6, 'So khối', 'thud', -36, 'hai bàn cân'),
        _cue(7, 'mười bốn con', 'pop', -36, 'đàn hải cẩu hiện'),
        _cue(7, 'Cộng lại', 'shimmer', -37, 'phép nhân'),
        _cue(7, 'Có thể mồi', 'pop', -37, 'các khả năng'),
        _cue(8, 'Cái cân', 'thud', -37, 'bảng bị xóa'),
        _cue(8, 'Với một kẻ', 'whoosh', -38, 'ảnh hải cẩu'),
        _cue(8, 'dưới lớp da', 'glass_ping', -35, 'lớp mỡ sáng lên'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
