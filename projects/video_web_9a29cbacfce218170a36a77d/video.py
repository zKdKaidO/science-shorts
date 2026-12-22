"""Chiếc đèn xanh đứng yên, con vật mang đèn đi đâu rồi?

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

TEN = 'Chiếc đèn xanh đứng yên, con vật mang đèn đi đâu rồi?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', '6FF3FF', 'Trong bóng tối|*có một chấm xanh.'],
        ['tc', 'word', '6FF3FF', 'Giả sử bạn là con cá'],
        ['tc', 'word', '6FF3FF', 'vừa phát hiện|bữa tối ở phía trước.'],
        ['tc', 'word', '6FF3FF', 'Bạn sẽ lao về phía|chấm xanh chứ?'],
    ],
    2: [
        ['tc', 'word', '6FF3FF', 'Giờ bật đèn nhé.'],
        ['tc', 'word', '6FF3FF', 'Thứ đang phát sáng|có thể chỉ là|*một mẩu đuôi.'],
        ['tc', 'word', '6FF3FF', 'Còn con vật bạn muốn|đuổi theo đã có thể bơi|*sang chỗ khác.'],
    ],
    3: [
        ['tc', 'word', '6FF3FF', 'Câu chuyện bắt đầu ở vùng|biển ngoài khơi California.'],
        ['tc', 'word', '6FF3FF', 'Năm hai nghìn, một chiếc tàu|lặn điều khiển từ xa'],
        ['tc', 'word', '6FF3FF', 'gặp một sinh vật|lơ lửng ở độ sâu|*hơn hai nghìn sáu trăm mét.'],
        ['tc', 'word', '6FF3FF', 'Phía trước là cái túi|trong veo mở'],
        ['tc', 'word', '6FF3FF', 'ra như một chiếc mũ trùm.'],
        ['tc', 'word', '6FF3FF', 'Phía sau lại là một mái|chèo có cả dãy ngón dài.'],
        ['tc', 'word', '6FF3FF', 'Bạn đoán nó|*họ hàng nhà ai?'],
    ],
    4: [
        ['tc', 'word', '6FF3FF', 'Nhóm nghiên cứu cũng phải|mang một mẫu về,'],
        ['tc', 'word', '6FF3FF', 'xem cấu tạo cơ thể và đối|chiếu cả vật liệu di truyền.'],
        ['tc', 'word', '6FF3FF', 'Kết quả, đây là|*một loài sên biển.'],
        ['tc', 'word', '6FF3FF', 'Những bà con quen|thuộc của nó thường'],
        ['tc', 'word', '6FF3FF', 'bò trên nền đáy,'],
        ['tc', 'word', '6FF3FF', 'có thể dùng chiếc lưỡi|ráp để cạo thức ăn.'],
        ['tc', 'word', '6FF3FF', 'Còn anh chàng|này ở giữa một khoảng'],
        ['tc', 'word', '6FF3FF', 'nước tối mênh mông,|cách đáy biển rất xa.'],
        ['tc', 'word', '6FF3FF', '*Nó cạo vào đâu|bây giờ?'],
    ],
    5: [
        ['tc', 'word', '6FF3FF', 'Bạn nhìn lại chiếc mũ|ở đầu nó nhé.'],
        ['tc', 'word', '6FF3FF', 'Khi mũ mở rộng, bên|trong có cả một khoảng trống'],
        ['tc', 'word', '6FF3FF', 'đủ để giữ|những con giáp xác nhỏ.'],
        ['tc', 'word', '6FF3FF', 'Chiếc mũ khép lại,|*con mồi bị nhốt|bên trong.'],
        ['tc', 'word', '6FF3FF', 'Cũng chính động tác|*khép nhanh'],
        ['tc', 'word', '6FF3FF', 'ấy còn giúp con sên|phóng đi.'],
        ['tc', 'word', '6FF3FF', 'Còn lúc bơi thong thả,|nó có thể uốn cả thân lên'],
        ['tc', 'word', '6FF3FF', 'xuống hoặc để dòng nước|đưa mình đi.'],
    ],
    6: [
        ['tc', 'word', '6FF3FF', 'Đến đây mình lại muốn|*tắt đèn tàu lặn.'],
        ['tc', 'word', '6FF3FF', 'Để quan sát trong ánh|sáng rất yếu, các nhà'],
        ['tc', 'word', '6FF3FF', 'nghiên cứu dùng một hệ|thống máy quay đặc biệt.'],
        ['tc', 'word', '6FF3FF', 'Trên cơ thể vốn|trong gần như thạch ấy,'],
        ['tc', 'word', '6FF3FF', 'nhiều đốm sáng xanh|hiện ra, cả ở chiếc mũ'],
        ['tc', 'word', '6FF3FF', 'lẫn những phần nhô|ra như ngón tay quanh đuôi.'],
        ['tc', 'word', '6FF3FF', 'Lần này con vật|*tự tạo ra ánh sáng|của nó.'],
    ],
    7: [
        ['tc', 'word', '6FF3FF', 'Trong một lần|quan sát,'],
        ['tc', 'word', '6FF3FF', 'họ thấy nó làm phần|nhô ra ở đuôi sáng lên,'],
        ['tc', 'word', '6FF3FF', '*rồi tách hẳn|phần ấy khỏi cơ thể.'],
        ['tc', 'word', '6FF3FF', 'Mẩu vừa rời đi|*vẫn tiếp tục phát sáng.'],
        ['tc', 'word', '6FF3FF', 'Bạn còn nhớ chấm xanh mình|nhờ bạn đuổi theo không?'],
        ['tc', 'word', '6FF3FF', 'Nếu kẻ đi săn cũng dõi|mắt theo thứ dễ thấy nhất,'],
        ['tc', 'word', '6FF3FF', 'con sên có thể|tranh thủ khoảng'],
        ['tc', 'word', '6FF3FF', 'thời gian ấy|để đi nơi khác.'],
    ],
    8: [
        ['tc', 'word', '6FF3FF', 'Nhóm đã xem lại hơn|*một trăm năm mươi lần'],
        ['tc', 'word', '6FF3FF', 'bắt gặp loài|sên này để mô tả nó.'],
        ['tc', 'word', '6FF3FF', 'Chi tiết mẩu đuôi|phát sáng tách'],
        ['tc', 'word', '6FF3FF', 'ra lại hiếm|hơn rất nhiều.'],
        ['tc', 'word', '6FF3FF', 'Muốn biết nó|đánh lừa được ai,'],
        ['tc', 'word', '6FF3FF', 'còn phải thấy cả phản ứng|của kẻ đi săn.'],
        ['tc', 'word', '6FF3FF', 'Còn trong cuộc rượt đuổi|mình tưởng tượng lúc đầu,'],
        ['tc', 'word', '6FF3FF', 'có một kẻ chắc chắn|đã nhìn nhầm.'],
        ['tc', 'word', '6FF3FF', '*Là mình.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: ['Năm hai nghìn', 'sáu trăm mét'], 4: [], 5: [], 6: [], 7: [], 8: ['một trăm năm mươi']}
CANH = [
    (1, 'cham_xanh', khung1, 8.116666666666667, False, False),
    (2, 'bat_den', khung2, 8.133333333333333, 0.2, False),
    (3, 'gap_o_2614', khung3, 18.916666666666668, 0.2, False),
    (4, 'ho_hang_sen', khung4, 21.466666666666665, 0.2, False),
    (5, 'chiec_mu', khung5, 20.1, 0.2, False),
    (6, 'tu_phat_sang', khung6, 19.7, 0.2, False),
    (7, 'roi_mau_duoi', khung7, 19.066666666666666, 0.2, False),
    (8, 'la_minh', khung8, 19.45, 0.2, False),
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
    "nhac": dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'bi_an', 4: 'bi_an', 5: 'bi_an', 6: 'bi_an', 7: 'bi_an', 8: 'khong_gian'}, duck_db=-12, chuyen_giong=0, seed=1036),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'một chấm xanh', 'glass_ping', -35, 'chấm xanh bật sáng'),
        _cue(1, 'Bạn sẽ lao', 'whoosh', -35, 'lao về phía trước'),
        _cue(2, 'bật đèn', 'pop', -33, 'đèn tàu lặn bật'),
        _cue(2, 'Còn con vật', 'swish', -35, 'con sên trượt đi'),
        _cue(3, 'một chiếc tàu', 'whoosh', -35, 'tàu lặn hạ xuống'),
        _cue(3, 'Phía trước', 'shimmer', -37, 'đèn soi chiếc mũ'),
        _cue(3, 'Phía sau', 'shimmer', -37, 'đèn soi mái chèo'),
        _cue(4, 'Kết quả', 'reveal', -36, 'kết quả hiện ra'),
        _cue(4, 'bò trên', 'crackle', -38, 'lưỡi ráp cạo đá'),
        _cue(4, 'Còn anh chàng', 'whoosh', -37, 'kéo lên giữa tầng nước'),
        _cue(5, 'khép lại', 'pop', -33, 'mũ khép'),
        _cue(5, 'phóng đi', 'whoosh', -34, 'con sên phóng đi'),
        _cue(6, 'tắt đèn', 'pop', -34, 'đèn tắt'),
        _cue(6, 'nhiều đốm', 'shimmer', -35, 'đốm sáng hiện dần'),
        _cue(7, 'tách hẳn', 'pop', -33, 'ngón đuôi rời ra'),
        _cue(7, 'Bạn còn nhớ', 'glass_ping', -36, 'chấm xanh nhấp nháy'),
        _cue(7, 'Nếu kẻ đi săn', 'whoosh', -36, 'bóng cá lao tới'),
        _cue(8, 'hơn một trăm', 'shimmer', -37, 'các lần gặp hiện ra'),
        _cue(8, 'hiếm hơn', 'glass_ping', -36, 'một chấm xanh còn lại'),
        _cue(8, 'Là mình', 'pop', -34, 'đèn bật, chỉ có mẩu đuôi'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
