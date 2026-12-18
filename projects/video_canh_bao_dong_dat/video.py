from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
TEN = 'Vì sao điện thoại có thể báo động đất trước khi bạn thấy rung?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Lúc điện thoại rung', khung1, 15.066666666666666, False, False),
    (2, 'Trượt dọc đứt gãy', khung2, 17.083333333333332, 0.18, False),
    (3, 'Sóng P đi trước', khung3, 33.516666666666666, 0.18, False),
    (4, 'Từ trạm đo đến điện thoại', khung4, 15.916666666666666, 0.18, False),
    (5, 'Ở xa tâm chấn', khung5, 18.766666666666666, 0.18, False),
    (6, 'Cái giá của chờ đợi', khung6, 22.016666666666666, 0.18, True),
]
CHIA_CUM = {1: [('[Điện thoại] của bạn\nrung lên báo có động đất.', 0.0, 2.84), ('Chiếc đèn trần\nvẫn đứng yên.', 2.84, 4.6), ('Vài giây sau,', 4.6, 5.74), ('nó mới bắt đầu đung đưa.', 5.74, 7.74), ('Nếu [điện thoại]\nđã biết sớm như vậy,', 7.74, 9.82), ('tại sao người ta\nchẳng báo từ tối hôm trước', 9.82, 12.26), ('để mọi người\ncó cả đêm chuẩn bị?', 12.26, 15.066666666666666)], 2: [('Cùng tua ngược\nvề khoảnh khắc đầu tiên.', 0.0, 1.88), ('Ở một đoạn [đứt gãy]\ncách thành phố khá xa,', 1.88, 5.04), ('hai khối đá\nđã bắt đầu trượt.', 5.04, 7.46), ('Năng lượng lan ra theo\nnhiều kiểu sóng khác nhau.', 7.46, 10.72), ('Lúc chiếc đèn nhà bạn\ncòn bất động,', 10.72, 12.8), ('ở gần nơi phát sinh\ntrận [động đất],', 12.8, 15.14), ('mặt đất đã rung rồi.', 15.14, 17.083333333333332)], 3: [('Đây là một lò xo dài.', 0.0, 1.48), ('Đẩy một đầu\ndọc theo thân lò xo,', 1.48, 3.52), ('bạn tạo ra những vùng\nnén và giãn chạy đi.', 3.52, 6.84), ('Sóng đầu tiên\nmà máy địa chấn', 6.84, 8.52), ('thường ghi được có kiểu\nchuyển động như vậy,', 8.52, 10.7), ('gọi là [sóng P].', 10.7, 12.02), ('Lắc đầu lò xo sang bên,', 12.02, 14.2), ('bạn sẽ thấy\nmột kiểu dao động ngang,', 14.2, 16.42), ('gợi hình dung\nvề [sóng S] đi chậm hơn.', 16.42, 20.16), ('[Địa chấn kế]\nghi lại các rung động', 20.16, 22.0), ('ấy thành những\nđường ngoằn ngoèo.', 22.0, 23.7), ('Ghép thời điểm sóng đến\nở nhiều trạm khác nhau,', 23.7, 26.8), ('hệ thống có thêm manh mối\nđể khoanh vùng', 26.8, 29.74), ('nơi phát sinh sự kiện\nvà ước tính quy mô của nó.', 29.74, 33.516666666666666)], 4: [('Những trạm gần nguồn', 0.0, 1.04), ('có thể ghi nhận\nđợt sóng đầu,', 1.04, 2.56), ('chuyển dữ liệu\ncho hệ thống xử lí', 2.56, 4.6), ('và gửi [cảnh báo] tới vùng\ncó khả năng rung mạnh.', 4.6, 8.2), ('Thông tin điện tử', 8.2, 9.22), ('truyền đi nhanh hơn\nsóng địa chấn rất nhiều.', 9.22, 11.52), ('Khoảng thời gian\nbạn nhận được', 11.52, 13.06), ('là phần còn dư\ntrong cuộc đua ấy.', 13.06, 15.916666666666666)], 5: [('Thử một ví dụ giả định.', 0.0, 1.66), ('Nếu đợt rung mạnh\ncần [hai mươi giây]', 1.66, 3.68), ('để tới một địa điểm,', 3.68, 4.88), ('còn việc phát hiện,\ntính toán và chuyển tin', 4.88, 7.74), ('mất [tám giây],', 7.74, 8.74), ('người ở đó có thể\nđược báo trước', 8.74, 10.8), ('khoảng [mười hai giây].', 10.8, 12.7), ('Chuyển căn nhà\nlại gần nguồn', 12.7, 14.42), ('đến mức sóng\nchỉ mất [năm giây],', 14.42, 16.1), ('chính hệ thống ấy\ncó thể [báo muộn].', 16.1, 18.766666666666666)], 6: [('Và đây là lí do các kĩ sư\ncân nhắc từng giây.', 0.0, 3.06), ('Chờ thêm dữ liệu có thể giúp\nước tính tốt hơn,', 3.06, 6.0), ('nhưng cũng làm mất\nthời gian phản ứng.', 6.0, 8.62), ('Có thể tận dụng\nmột thông điệp sớm', 8.62, 10.86), ('để tự động giảm tốc tàu\nhay tạm dừng máy móc.', 10.86, 14.62), ('Chiếc [điện thoại]\nđã thắng cuộc đua', 14.62, 16.32), ('với một đợt sóng\nđang trên đường tới.', 16.32, 18.86), ('Còn trận [động đất]\nthì đã bắt đầu từ trước đó.', 18.86, 22.016666666666666)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 7.74, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Biết trước động đất?', 'lech_dinh': 0}, {'khung': 3, 't_hh': 16.42, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Sóng S theo sau', 'lech_dinh': 0}, {'khung': 5, 't_hh': 12.7, 'am': 'glass_ping', 'muc': -43, 'ly_do': 'Nhấn khi chuyển sang Nếu ở ngay gần?', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))