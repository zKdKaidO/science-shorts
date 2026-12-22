"""Đã chạm đúng cành, sao con sóc còn phải vặn bàn chân?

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

TEN = 'Đã chạm đúng cành, sao con sóc còn phải vặn bàn chân?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', 'FFC56B', 'Bạn đặt một hạt lạc|ở đầu cành bên kia,'],
        ['tc', 'word', 'FFC56B', 'con sóc nhún chân,'],
        ['tc', 'word', 'FFC56B', 'phóng khỏi chỗ đứng và|*đáp xuống đúng nơi|nó muốn.'],
        ['tc', 'word', 'FFC56B', 'Mình xin tua|lại một chút.'],
    ],
    2: [
        ['bc', 'word', 'FFC56B', 'Ở khung hình này,|hai bàn chân trước|*đã chạm cành.'],
        ['bc', 'word', 'FFC56B', 'Hai chân sau|còn cách xa lắm.'],
        ['bc', 'word', 'FFC56B', 'Nếu bây giờ mình dán|chặt hai bàn chân trước'],
        ['bc', 'word', 'FFC56B', 'ấy vào cành, con sóc|còn có thể ngã|*không?'],
    ],
    3: [
        ['tc', 'word', 'FFC56B', 'Bạn thử móc quai|một chiếc túi lên'],
        ['tc', 'word', 'FFC56B', 'thanh ngang rồi đẩy|đáy túi về phía trước.'],
        ['tc', 'word', 'FFC56B', 'Cái quai vẫn ở nguyên|trên thanh,'],
        ['tc', 'word', 'FFC56B', 'còn cả chiếc túi đã đánh|đu sang phía bên kia.'],
        ['bc', 'word', 'FFC56B', 'Khi con sóc vừa chạm cành,|thân nó cũng còn|*đang lao tới.'],
        ['bc', 'word', 'FFC56B', 'Bám trúng chỗ|chỉ mới giữ được|*điểm tiếp xúc.'],
        ['bc', 'word', 'FFC56B', 'Nó còn phải lo phần|cơ thể đang đuổi theo.'],
    ],
    4: [
        ['bc', 'word', 'FFC56B', 'Mình muốn biết|*cái cành cảm thấy gì|vào đúng khoảnh khắc ấy.'],
        ['bc', 'word', 'FFC56B', 'Nhóm nghiên cứu|ở Berkeley'],
        ['bc', 'word', 'FFC56B', 'đã làm một cành|cây đặc biệt.'],
        ['bc', 'word', 'FFC56B', 'Nó đo được con sóc|*đè vào nó|mạnh đến đâu,'],
        ['bc', 'word', 'FFC56B', 'và còn đo được một thứ bạn|rất khó nhìn thấy trên phim.'],
        ['bc', 'word', 'FFC56B', 'Con sóc đang cố|*vặn cành|theo chiều nào,'],
        ['bc', 'word', 'FFC56B', 'mạnh đến mức nào,|trong lúc nó đáp xuống.'],
    ],
    5: [
        ['tc', 'word', 'FFC56B', 'Khi ghép những số đo|với phim quay chậm,'],
        ['tc', 'word', 'FFC56B', 'họ thấy một tư thế|rất giống người|*trồng cây chuối.'],
        ['tc', 'word', 'FFC56B', 'Hai chân trước|đón thân mình,'],
        ['tc', 'word', 'FFC56B', 'hướng lực|qua vùng vai.'],
        ['tc', 'word', 'FFC56B', 'Chỉ riêng đôi chân|ấy đã hấp thụ khoảng'],
        ['tc', 'word', 'FFC56B', '*tám mươi sáu phần trăm|động năng trong phép đo.'],
        ['tc', 'word', 'FFC56B', 'Nghĩa là khi hai chân|sau còn trên không,'],
        ['tc', 'word', 'FFC56B', 'phần lớn công việc|hãm cú nhảy đã xong.'],
    ],
    6: [
        ['bc', 'word', 'FFC56B', 'Nhưng nhớ chiếc túi|lúc nãy chứ?'],
        ['bc', 'word', 'FFC56B', 'Nếu thân sóc có đà|chúi qua phía bên kia,'],
        ['bc', 'word', 'FFC56B', 'nó cần một tác động|*xoay ngược lại.'],
        ['bc', 'word', 'FFC56B', 'Những đệm ở bàn chân|giúp con sóc|*nắm cành rồi vặn.'],
        ['bc', 'word', 'FFC56B', 'Cành cũng tác động|trở lại lên bàn chân.'],
        ['bc', 'word', 'FFC56B', 'Và nếu cú nhảy hơi thiếu,|cơ thể sắp tụt về phía cũ,'],
        ['bc', 'word', 'FFC56B', 'chiều cần sửa lại|*đổi theo.'],
    ],
    7: [
        ['tc', 'word', 'FFC56B', 'Một nhóm kỹ sư cùng|trường có một anh chàng'],
        ['tc', 'word', 'FFC56B', 'một chân nhảy|rất giỏi, tên là|*Salto.'],
        ['tc', 'word', 'FFC56B', 'Anh chàng này đáp|được trên nền phẳng,'],
        ['tc', 'word', 'FFC56B', 'nhưng đặt một thanh hẹp giữa|đường thì khó hơn nhiều.'],
        ['tc', 'word', 'FFC56B', 'Họ thử dùng chính|động cơ từng phóng'],
        ['tc', 'word', 'FFC56B', 'nó lên để hãm|lúc chạm thanh.'],
        ['tc', 'word', 'FFC56B', 'Chiếc máy cuối cùng|đã thực hiện được cú nhảy|*từ thanh này sang thanh khác.'],
    ],
    8: [
        ['bc', 'word', 'FFC56B', 'Giờ bạn nhìn|lại con sóc,'],
        ['bc', 'word', 'FFC56B', 'lần này cứ|*để ý cái cành|thay vì nhìn cái đuôi.'],
        ['tc', 'word', 'FFC56B', 'Chỉ trong khoảng ngắn|từ lúc hai chân trước'],
        ['tc', 'word', 'FFC56B', 'chạm vào đến lúc|hai chân sau đặt xuống,'],
        ['tc', 'word', 'FFC56B', 'nó vừa phải thắng|*đà lao tới,'],
        ['tc', 'word', 'FFC56B', 'vừa phải thắng cả|*đà quay.'],
        ['tc', 'word', 'FFC56B', 'Và cái tay nắm để nó|làm cả hai việc ấy'],
        ['tc', 'word', 'FFC56B', 'có khi chỉ là một nhánh cây|*bé xíu.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: [], 5: ['tám mươi sáu phần trăm', 'động năng'], 6: [], 7: [], 8: ['bé xíu']}
CANH = [
    (1, 'tua_lai', khung1, 8.983333333333333, False, False),
    (2, 'khung_dung', khung2, 10.333333333333334, 0.2, False),
    (3, 'chiec_tui', khung3, 19.75, 0.2, False),
    (4, 'canh_do_luc', khung4, 18.4, 0.2, False),
    (5, 'trong_chuoi', khung5, 19.683333333333334, 0.2, False),
    (6, 'van_nguoc', khung6, 18.35, 0.2, False),
    (7, 'ro_bot_salto', khung7, 20.85, 0.2, False),
    (8, 'nhin_cai_canh', khung8, 18.733333333333334, 0.2, False),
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
    "nhac": dict(mood={1: 'hao_hung', 2: 'hao_hung', 3: 'hao_hung', 4: 'hao_hung', 5: 'hao_hung', 6: 'hao_hung', 7: 'kham_pha', 8: 'hao_hung'}, duck_db=-12, chuyen_giong=0, seed=259),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'phóng', 'swish', -32, 'sóc bật khỏi cành'),
        _cue(1, 'đáp', 'thud', -32, 'bàn chân chạm cành'),
        _cue(1, 'Mình xin', 'whoosh', -34, 'hình chạy lùi'),
        _cue(2, 'dán chặt', 'pop', -33, 'hai bàn chân bị khóa'),
        _cue(3, 'đẩy đáy', 'swish', -33, 'đáy túi bị đẩy đi'),
        _cue(3, 'vừa chạm', 'thud', -34, 'sóc chạm cành'),
        _cue(4, 'đặc biệt', 'reveal', -34, 'ruột cành lộ cảm biến'),
        _cue(4, 'đè vào', 'thud', -34, 'lực đè tăng'),
        _cue(4, 'vặn cành', 'swish', -34, 'mũi tên vặn quay'),
        _cue(5, 'cây chuối', 'glass_ping', -35, 'tư thế khớp hình'),
        _cue(5, 'hấp thụ', 'shimmer', -35, 'cột động năng tụt'),
        _cue(6, 'xoay ngược', 'swish', -34, 'mũi tên xoay hiện'),
        _cue(6, 'nắm cành', 'pop', -34, 'đệm chân siết lại'),
        _cue(6, 'đổi theo', 'swish', -34, 'mũi tên đảo chiều'),
        _cue(7, 'đáp được', 'thud', -34, 'đáp trên nền phẳng'),
        _cue(7, 'hãm lúc', 'crackle', -38, 'động cơ hãm'),
        _cue(7, 'đã thực hiện', 'whoosh', -34, 'nhảy sang thanh kia'),
        _cue(8, 'chạm vào', 'thud', -34, 'chân trước chạm'),
        _cue(8, 'đặt xuống', 'thud', -35, 'chân sau đặt xuống'),
        _cue(8, 'nhánh cây', 'glass_ping', -36, 'nhánh cây sáng lên'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
