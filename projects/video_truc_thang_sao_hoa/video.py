from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
TEN = 'Trực thăng bay thế nào trong khí quyển loãng của Sao Hỏa?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Chuyến bay đầu tiên', khung1, 17.55, False, False),
    (2, 'Cùng khối lượng', khung2, 18.75, 0.18, False),
    (3, 'Cùng một thể tích', khung3, 18.466666666666665, 0.18, False),
    (4, 'Lực nâng đến từ đâu?', khung4, 29.033333333333335, 0.18, False),
    (5, 'Hai tầng cánh quạt', khung5, 19.816666666666666, 0.18, False),
    (6, 'Ba mét đầu tiên', khung6, 21.316666666666666, 0.18, True),
]
CHIA_CUM = {1: [('Có một đoạn phim', 0.0, 1.24), ('quay chiếc [trực thăng] bé xíu\nnhấc mình lên khỏi mặt đất,', 1.24, 4.26), ('đứng [lơ lửng] vài giây', 4.26, 5.86), ('rồi hạ xuống\ngần đúng chỗ cũ.', 5.86, 8.54), ('Chuyến bay ấy\ntrông đơn giản đến mức', 8.54, 10.72), ('một chiếc máy bay', 10.72, 11.58), ('đồ chơi ngoài công viên\ncũng làm được.', 11.58, 13.86), ('Chỉ có điều, dưới chân nó\nlà đất [Sao Hỏa].', 13.86, 17.55)], 2: [('Chiếc [trực thăng]\nmang tên Ingenuity', 0.0, 1.5), ('có [khối lượng] khoảng\nmột phẩy tám kilôgam.', 1.5, 4.7), ('Trên [Sao Hỏa],', 4.7, 5.76), ('[trọng lực] tác dụng lên nó\nchỉ bằng hơn một phần ba', 5.76, 9.1), ('so với khi ở Trái Đất.', 9.1, 10.86), ('Nghe vậy, có vẻ', 10.86, 12.36), ('các kĩ sư đã được tặng\nmột lợi thế rất lớn.', 12.36, 15.32), ('Thế rồi họ phải tính đến thứ\nngay bên trên [cánh quạt].', 15.32, 18.75)], 3: [('Hãy lấy hai chiếc hộp', 0.0, 0.98), ('trong suốt có\ncùng thể tích.', 0.98, 2.96), ('Một hộp chứa không khí\nsát mặt đất ở đây,', 2.96, 5.48), ('hộp còn lại chứa', 5.48, 6.62), ('[khí quyển] gần\nbề mặt Sao Hỏa.', 6.62, 8.42), ('Nếu mỗi chấm đại diện cho\ncùng một [khối lượng] khí,', 8.42, 11.4), ('hộp thứ hai\ntrông gần như trống rỗng.', 11.4, 14.68), ('Mật độ khí ở đó\nchỉ cỡ [một phần trăm]', 14.68, 17.3), ('ở Trái Đất.', 17.3, 18.466666666666665)], 4: [('Muốn [lơ lửng],', 0.0, 0.82), ('[cánh quạt] phải liên tục\nlàm một lượng khí', 0.82, 3.12), ('chuyển động xuống dưới.', 3.12, 4.78), ('Đổi lại, khí đẩy\n[trực thăng] lên.', 4.78, 7.46), ('Khi mỗi vòng quay\ngặp quá ít khí,', 7.46, 9.64), ('chỉ việc giảm nhẹ\ntrọng lượng vẫn chưa đủ.', 9.64, 12.48), ('Bạn có thể quét qua\nmột vùng rộng hơn,', 12.48, 14.62), ('hoặc khiến dòng khí\nđi xuống nhanh hơn.', 14.62, 17.9), ('[Ingenuity] tận dụng\ncả hai cách.', 17.9, 20.36), ('Hãy nhìn vệt màu\ntheo đầu cánh.', 20.36, 22.5), ('Nó quét qua\ncả một đĩa tròn rộng,', 22.5, 24.6), ('trong khi thân máy bên dưới\nchỉ chiếm một góc nhỏ', 24.6, 27.54), ('của chiếc đĩa đó.', 27.54, 29.033333333333335)], 5: [('Nhìn từ trên cao,\nhai bộ cánh', 0.0, 1.8), ('có đường kính hơn một mét\nquay ngược chiều nhau.', 1.8, 4.8), ('Cách bố trí này\ncòn giúp hạn chế', 4.8, 7.18), ('xu hướng thân máy', 7.18, 7.94), ('xoay ngược lại\nkhi động cơ kéo cánh.', 7.94, 10.62), ('Nhưng quay nhanh đến đâu\ncũng có giới hạn.', 10.62, 13.22), ('Đầu cánh đi nhanh hơn\nphần sát trục', 13.22, 15.4), ('và có thể gặp rắc rối', 15.4, 17.06), ('khi tiến gần\n[tốc độ âm thanh] địa phương.', 17.06, 19.816666666666666)], 6: [('Ngày [19.04.2021],', 0.0, 2.52), ('chiếc máy nhỏ ấy\nđã bay lên khoảng ba mét.', 2.52, 5.9), ('Ở một hành tinh', 5.9, 7.08), ('xa đến mức người dưới đất\nchẳng thể điều khiển', 7.08, 10.4), ('từng nhịp nghiêng\ntheo thời gian thực,', 10.4, 12.14), ('nó còn phải\ntự giữ [thăng bằng].', 12.14, 15.16), ('Vài giây cái bóng\ntách khỏi những chân đáp', 15.16, 17.76), ('chính là khoảnh khắc\ncả bài toán đã có lời giải.', 17.76, 21.316666666666666)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 8.54, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Phía dưới là Sao Hỏa', 'lech_dinh': 0}, {'khung': 3, 't_hh': 8.42, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Chỉ khoảng một phần trăm', 'lech_dinh': 0}, {'khung': 5, 't_hh': 10.62, 'am': 'glass_ping', 'muc': -47, 'ly_do': 'Nhấn khi chuyển sang Càng xa trục càng nhanh', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'khong_gian', 2: 'khong_gian', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))