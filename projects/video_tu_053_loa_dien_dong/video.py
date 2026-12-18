from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
TEN = 'Chiếc loa biến dòng điện thành giọng người bằng cách nào?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Câu nói qua sợi dây', khung1, 15.966666666666667, False, False),
    (2, 'Bên trong chiếc loa', khung2, 17.2, 0.18, False),
    (3, 'Đẩy tới, kéo lui', khung3, 21.15, 0.18, False),
    (4, 'Nén và giãn', khung4, 13.133333333333333, 0.18, False),
    (5, 'Phân tử đứng gần chỗ cũ', khung5, 12.9, 0.18, False),
    (6, 'Nốt La và chữ a', khung6, 18.883333333333333, 0.18, False),
    (7, 'Nặng quá, đi xa quá', khung7, 23.333333333333332, 0.18, True),
]
CHIA_CUM = {1: [('Câu nói bạn\nđang nghe vừa đi', 0, 1.59), ('qua một sợi dây dưới\ndạng [dòng điện].', 1.59, 4.35), ('Trong dây chẳng có', 4.35, 5.51), ('không khí mang\ntiếng nói chạy', 5.51, 7.03), ('đến tai bạn.', 7.03, 8.59), ('Vậy ở đúng\nkhoảnh khắc', 8.59, 10.09), ('âm thanh rời\nchiếc loa,', 10.09, 11.41), ('bộ phận nào\nđã lấy tín hiệu điện', 11.41, 13.65), ('và dựng lại từng tiếng\ntrong câu?', 13.65, 15.966666666666667)], 2: [('Bóc lớp\nlưới bảo vệ,', 0, 1.01), ('bạn sẽ thấy\nmột [màng] nhẹ,', 1.01, 2.79), ('có thể chuyển động\ntới lui.', 2.79, 5.23), ('Gắn phía sau [màng]', 5.23, 6.53), ('là một [cuộn dây]\nrất nhỏ.', 6.53, 8.43), ('Cuộn nằm\ntrong khe hẹp', 8.43, 9.91), ('của hệ [nam châm],', 9.91, 10.81), ('nơi từ trường được\nbố trí sao cho', 10.81, 12.91), ('những đoạn dây quanh\nvòng cùng góp lực', 12.91, 15.43), ('theo hướng trục\ncủa loa.', 15.43, 17.2)], 3: [('Để dễ nhìn,\nta bắt đầu', 0, 1.43), ('với một tín hiệu\nthay đổi rất chậm', 1.43, 3.03), ('trong mô phỏng.', 3.03, 3.91), ('Cho dòng chạy\ntheo chiều thứ nhất,', 3.91, 5.97), ('[cuộn dây] bị\nđẩy về phía', 5.97, 7.53), ('trước và kéo\ntheo [màng].', 7.53, 9.53), ('Đổi chiều\n[dòng điện],', 9.53, 10.71), ('[lực từ]\ncũng đổi chiều,', 10.71, 12.15), ('[màng] bị kéo\nvề phía sau.', 12.15, 14.43), ('Vành treo mềm giữ', 14.43, 16.07), ('cho cụm chuyển động\ngần vị trí giữa', 16.07, 18.25), ('và giúp nó trở lại\nkhi lực mất đi.', 18.25, 21.15)], 4: [('Nhìn nghiêng,\nlúc [màng] tiến ra,', 0, 1.81), ('nó đẩy những phân tử\nkhông khí phía', 1.81, 3.97), ('trước lại gần\nnhau hơn một chút.', 3.97, 6.39), ('Khi [màng] lùi vào,', 6.39, 7.67), ('một vùng [áp suất thấp]\nhơn hình thành.', 7.67, 10.15), ('Những [vùng nén]', 10.15, 11.15), ('và giãn lần\nlượt truyền đi.', 11.15, 13.133333333333333)], 5: [('Nếu tô màu một\nphân tử sát loa,', 0, 1.77), ('nó chỉ [dao động]\nquanh chỗ cũ chứ', 1.77, 4.05), ('chẳng lao thẳng\ntới tai bạn.', 4.05, 6.07), ('Bạn có thể kiểm tra ngay\ntrên hình', 6.07, 8.17), ('bằng cách đếm xem\nbao nhiêu vùng', 8.17, 10.01), ('nén đi qua một vị trí\ntrong một giây.', 10.01, 12.9)], 6: [('Tăng [tần số]\ntín hiệu', 0, 1.03), ('lên bốn trăm bốn mươi\nchu kì mỗi giây,', 1.03, 3.15), ('ta có thể nghe\nmột [nốt La].', 3.15, 5.17), ('Nhưng hãy\nthử phát âm chữ a', 5.17, 7.15), ('bằng giọng người\nvới cùng độ cao ấy.', 7.15, 9.92), ('[Màng] loa bây\ngiờ thực hiện', 9.92, 11.91), ('một chuyển động\nphức tạp hơn', 11.91, 13.33), ('vì trong giọng nói\ncòn có nhiều', 13.33, 15.21), ('thành phần [tần số]\nkhác cùng tồn', 15.21, 17.25), ('tại và biến đổi.', 17.25, 18.883333333333333)], 7: [('Cuối cùng,\nnếu [màng] quá nặng hoặc bị', 0, 2.09), ('yêu cầu đi xa hơn\ngiới hạn cơ học,', 2.09, 4.47), ('nó khó bám\ntheo chính xác tín hiệu.', 4.47, 7.43), ('Âm nghe\ncó thể [méo]', 7.43, 8.85), ('dù bản ghi\nvẫn sạch.', 8.85, 10.35), ('Vì vậy một chiếc loa\nhay phải giải', 10.35, 12.41), ('đồng thời hai việc\ntrái ngược nhau.', 12.41, 14.57), ('[Màng] phải đủ sức đẩy\nkhông khí', 14.57, 16.61), ('để bạn nghe rõ,\nlại phải [đủ nhẹ]', 16.61, 18.99), ('và linh hoạt\nđể kịp đổi hướng ngay', 18.99, 20.99), ('giữa hai âm tiết\ncủa câu vừa rồi.', 20.99, 23.333333333333332)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 8.59, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Chiếc loa', 'lech_dinh': 0}, {'khung': 2, 't_hh': 8.43, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Khe nam châm', 'lech_dinh': 0}, {'khung': 3, 't_hh': 14.43, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Vành treo', 'lech_dinh': 0}, {'khung': 5, 't_hh': 6.07, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Đếm vùng nén', 'lech_dinh': 0}, {'khung': 6, 't_hh': 5.17, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Chữ a cùng độ cao', 'lech_dinh': 0}, {'khung': 7, 't_hh': 10.35, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Khỏe mà nhẹ', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang', 7: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
