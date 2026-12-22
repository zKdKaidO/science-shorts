"""Gợn đá cao sáu milimét kể gì về mặt hồ trên Sao Hỏa?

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

TEN = 'Gợn đá cao sáu milimét kể gì về mặt hồ trên Sao Hỏa?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', '9FE8DC', 'Mình lấy thước|chặn ngang'],
        ['tc', 'word', '9FE8DC', 'mấy đường lượn sóng|trên tảng đá này.'],
        ['tc', 'word', '9FE8DC', 'Từ đáy rãnh|lên đến đỉnh,'],
        ['tc', 'word', '9FE8DC', '*cao khoảng sáu milimét.|Bạn đặt đầu bút chì cạnh|nó là đã thấy khá rõ rồi.'],
    ],
    2: [
        ['tc', 'word', '9FE8DC', 'Vậy mà từ mấy đường|thấp như thế,'],
        ['tc', 'word', '9FE8DC', 'người ta lại lần|được đến một chuyện cách đây|*hàng tỷ năm.'],
        ['tc', 'word', '9FE8DC', 'Mặt hồ trên Sao Hỏa|lúc ấy có bị|*phủ kín bằng băng không?'],
    ],
    3: [
        ['tc', 'word', '9FE8DC', 'Đầu tiên mình đổ'],
        ['tc', 'word', '9FE8DC', 'một lớp cát mịn xuống|đáy khay trong suốt,'],
        ['tc', 'word', '9FE8DC', 'thêm nước rồi đưa một đầu|khay lên xuống thật nhẹ.'],
        ['tc', 'word', '9FE8DC', 'Bạn nhìn|*một hạt cát sẫm màu|ở đây.'],
        ['tc', 'word', '9FE8DC', 'Đợt sóng đi về bên phải,|hạt nhích theo.'],
        ['tc', 'word', '9FE8DC', 'Một lát sau nó|lại chạy về phía trái.'],
        ['tc', 'word', '9FE8DC', 'Cứ nhìn mỗi hạt ấy,|bạn sẽ thấy nó đi mãi mà|*chẳng đến đâu xa.'],
    ],
    4: [
        ['bc', 'word', '9FE8DC', 'Nhưng nhìn|cả mặt cát thì khác.'],
        ['bc', 'word', '9FE8DC', 'Những chỗ hơi gồ lên làm|thay đổi cách nước đi qua.'],
        ['bc', 'word', '9FE8DC', 'Cát bị nhấc khỏi chỗ|này rồi lắng ở chỗ kia.'],
        ['bc', 'word', '9FE8DC', 'Qua nhiều lượt|nước qua lại,'],
        ['bc', 'word', '9FE8DC', 'đáy khay có thể hiện thành|*những sống cát nối nhau.'],
        ['bc', 'word', '9FE8DC', 'Ngay cả khi mình dừng tay,|mặt nước đã phẳng rồi,'],
        ['bc', 'word', '9FE8DC', 'dưới cát vẫn còn|*dấu của những đợt sóng|vừa tắt.'],
    ],
    5: [
        ['tc', 'word', '9FE8DC', 'Trên Sao Hỏa, xe tự|hành Curiosity đã gặp'],
        ['tc', 'word', '9FE8DC', '*hai nhóm gợn cổ|trong đá,|ở hai vị trí khác nhau.'],
        ['tc', 'word', '9FE8DC', 'Gió thổi trên cát khô|cũng tạo được những đường'],
        ['tc', 'word', '9FE8DC', 'nhấp nhô, nên chỉ thấy|vài vạch ngang là|*chưa đủ.'],
        ['tc', 'word', '9FE8DC', 'Hình dạng của những gợn|ở đây mang dấu vết cát'],
        ['tc', 'word', '9FE8DC', 'bị dòng nước dưới sóng|*đưa qua đưa lại,'],
        ['tc', 'word', '9FE8DC', 'giống điều vừa xảy|ra trong khay.'],
    ],
    6: [
        ['tc', 'word', '9FE8DC', 'Bây giờ quay về mặt hồ.'],
        ['tc', 'word', '9FE8DC', 'Muốn gió khơi|được sóng nhỏ như thế,'],
        ['tc', 'word', '9FE8DC', 'nó phải có một khoảng|mặt nước để thổi lên.'],
        ['tc', 'word', '9FE8DC', 'Nếu cả mặt hồ lúc ấy bị đậy|kín dưới một tấm băng liền,|*gió chỉ lướt trên mặt băng.'],
        ['tc', 'word', '9FE8DC', 'Chi tiết ở dưới đáy hóa|ra lại cho ta một cách'],
        ['tc', 'word', '9FE8DC', '*nhìn lên|xem có gì nằm giữa|nước và không khí.'],
    ],
    7: [
        ['tc', 'word', '9FE8DC', 'Còn có thể đoán|được cả độ sâu.'],
        ['tc', 'word', '9FE8DC', 'Chuyển động do|sóng nhỏ gây ra|*yếu đi khi xuống sâu.'],
        ['tc', 'word', '9FE8DC', 'Nếu nước quá sâu,|cát dưới đáy chẳng'],
        ['tc', 'word', '9FE8DC', 'mấy khi biết có sóng|nhỏ vừa đi qua bên trên.'],
        ['tc', 'word', '9FE8DC', 'Đưa chiều cao sáu milimét|cùng khoảng cách'],
        ['tc', 'word', '9FE8DC', 'bốn đến năm xentimét giữa|các gợn vào mô hình,'],
        ['tc', 'word', '9FE8DC', 'nhóm nghiên cứu suy|ra chỗ này khi ấy nông|*chưa tới khoảng hai mét.'],
    ],
    8: [
        ['tc', 'word', '9FE8DC', 'Mình nhấc|cây thước ra nhé.'],
        ['tc', 'word', '9FE8DC', 'Trong bức ảnh này,|cả gió ngày ấy lẫn nước hồ|*đều đã biến mất.'],
        ['tc', 'word', '9FE8DC', 'Nhưng nếu quay về chỗ|chiếc xe đang đỗ khoảng'],
        ['tc', 'word', '9FE8DC', 'ba phẩy bảy tỷ năm trước,'],
        ['tc', 'word', '9FE8DC', 'ít nhất vào những lúc|các gợn kia hình thành,'],
        ['tc', 'word', '9FE8DC', 'có lẽ bạn sẽ thấy|thứ rất quen.'],
        ['tc', 'word', '9FE8DC', 'Một cơn gió đang làm|nhăn mặt nước|*ngay trên đầu mình.'],
    ],
}
GIU_CUM = {1: ['sáu milimét'], 2: [], 3: [], 4: [], 5: [], 6: [], 7: ['hai mét', 'sáu milimét', 'năm xentimét'], 8: ['ba phẩy bảy tỷ năm']}
CANH = [
    (1, 'thuoc_do', khung1, 10.9, False, False),
    (2, 'hai_mat_ho', khung2, 9.316666666666666, 0.2, False),
    (3, 'khay_cat', khung3, 18.566666666666666, 0.2, False),
    (4, 'song_cat', khung4, 19.416666666666668, 0.2, False),
    (5, 'hai_kieu_gon', khung5, 19.733333333333334, 0.2, False),
    (6, 'tam_bang', khung6, 17.85, 0.2, False),
    (7, 'do_sau', khung7, 21.233333333333334, 0.2, False),
    (8, 'gio_tren_dau', khung8, 18.983333333333334, 0.2, False),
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
    "nhac": dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'bi_an', 6: 'bi_an', 7: 'bi_an', 8: 'bi_an'}, duck_db=-12, chuyen_giong=0, seed=444),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'Từ đáy rãnh', 'glass_ping', -35, 'vạch đo hiện'),
        _cue(1, 'đầu bút', 'thud', -36, 'bút chì đặt xuống'),
        _cue(2, 'Mặt hồ', 'bubble', -35, 'nước dâng'),
        _cue(2, 'phủ kín', 'crackle', -38, 'mặt nước đông lại'),
        _cue(3, 'thêm nước', 'bubble', -34, 'nước rót vào'),
        _cue(3, 'về bên phải', 'swish', -35, 'sóng sang phải'),
        _cue(3, 'về phía trái', 'swish', -35, 'sóng sang trái'),
        _cue(4, 'Cát bị nhấc', 'swish', -35, 'cát bị nhấc lên'),
        _cue(4, 'dừng tay', 'thud', -37, 'nước lặng xuống'),
        _cue(5, 'Gió thổi', 'whoosh', -37, 'gió thổi trên cát'),
        _cue(5, 'Hình dạng', 'reveal', -36, 'gợn đối xứng hiện'),
        _cue(6, 'đậy kín', 'crackle', -36, 'băng phủ mặt hồ'),
        _cue(6, 'gió chỉ', 'whoosh', -38, 'gió lướt trên băng'),
        _cue(6, 'nhìn lên', 'shimmer', -37, 'tia nhìn đi ngược lên'),
        _cue(7, 'quá sâu', 'sonar', -37, 'xuống sâu, vòng tắt dần'),
        _cue(7, 'chiều cao', 'glass_ping', -36, 'số đo gợn hiện'),
        _cue(7, 'nông chưa', 'thud', -36, 'đáy dừng ở độ sâu nông'),
        _cue(8, 'nhấc cây', 'swish', -36, 'thước nhấc lên'),
        _cue(8, 'quay về', 'bubble', -34, 'nước dâng phủ đá'),
        _cue(8, 'Một cơn gió', 'whoosh', -36, 'gió làm nhăn mặt nước'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
