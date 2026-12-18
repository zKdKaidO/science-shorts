from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
TEN = 'Hai cuộn dây không chạm nhau, vì sao bóng đèn vẫn sáng?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Hai cuộn không chạm', khung1, 18.8, False, False),
    (2, 'Lõi thép lá', khung2, 18.833333333333332, 0.18, False),
    (3, 'Mỗi vòng góp một phần', khung3, 14.883333333333333, 0.18, False),
    (4, 'Hai đường kín riêng', khung4, 10.916666666666666, 0.18, False),
    (5, 'Đo trước khi mắc bóng', khung5, 20.216666666666665, 0.18, False),
    (6, 'Không có năng lượng miễn phí', khung6, 20.2, 0.18, False),
    (7, 'Thử dòng một chiều', khung7, 21.65, 0.18, True),
]
CHIA_CUM = {1: [('Đi theo sợi dây nối\nvới [bóng đèn],', 0, 1.69), ('bạn sẽ gặp một\n[cuộn dây] đồng.', 1.69, 3.69), ('Đi từ nguồn\nđiện bên kia,', 3.69, 5.27), ('bạn gặp một\ncuộn khác.', 5.27, 6.81), ('Hai cuộn được cách\nđiện cẩn thận,', 6.81, 8.67), ('chẳng có một mối', 8.67, 9.85), ('nối kim loại nào\ngiữa chúng.', 9.85, 12.07), ('Thế nhưng\nkhi bật nguồn xoay chiều,', 12.07, 13.97), ('[bóng đèn]\nvẫn sáng.', 13.97, 15.55), ('Năng lượng vừa\nqua khoảng cách ấy', 15.55, 17.47), ('bằng đường nào?', 17.47, 18.8)], 2: [('Mình tháo lớp vỏ để', 0, 0.85), ('bạn thấy hai cuộn\ncùng quấn quanh', 0.85, 2.65), ('một [lõi sắt] ghép\ntừ nhiều lá mỏng.', 2.65, 5.51), ('Dòng điện\nxoay chiều', 5.51, 6.69), ('trong cuộn\nnối nguồn tạo', 6.69, 7.85), ('ra từ trường\nbiến thiên.', 7.85, 10.01), ('Lõi giúp\ndẫn phần lớn', 10.01, 11.29), ('[từ thông] theo\nmột đường đi xuyên', 11.29, 13.05), ('qua cả [cuộn dây]\nbên kia.', 13.05, 15.49), ('Đến đây\ncuộn thứ hai', 15.49, 16.75), ('đã có được\nthứ nó cần.', 16.75, 18.833333333333332)], 3: [('Mỗi vòng dây có', 0, 1.01), ('[từ thông] biến\nthiên xuyên qua', 1.01, 2.51), ('sẽ xuất hiện\n[suất điện động] cảm ứng.', 2.51, 5.07), ('Quấn nhiều vòng\ncùng chiều,', 5.07, 6.61), ('những đóng góp\nnhỏ đó cộng lại.', 6.61, 9.23), ('Khi nối\nvới [bóng đèn] tạo', 9.23, 10.67), ('thành đường kín,\ncuộn thứ hai', 10.67, 12.45), ('có thể cấp dòng điện\nqua đèn.', 12.45, 14.883333333333333)], 4: [('Electron trong\ndây bên nguồn', 0, 1.51), ('vẫn ở mạch\nbên nguồn.', 1.51, 3.09), ('Bây giờ bạn\ncó thể dùng', 3.09, 4.65), ('bút vạch [hai đường kín]\nriêng biệt', 4.65, 6.31), ('trên hình mà\nkhông bao giờ phải nhảy', 6.31, 8.91), ('từ đường nọ\nsang đường kia.', 8.91, 10.916666666666666)], 5: [('Ta thử một phép đo\ntrước khi mắc bóng.', 0, 2.39), ('Cuộn thứ nhất\ncó hai trăm vòng,', 2.39, 4.07), ('được cấp điện áp', 4.07, 4.83), ('xoay chiều hiệu\ndụng sáu volt.', 4.83, 7.75), ('Cuộn thứ hai chỉ\ncó một trăm vòng.', 7.75, 10.31), ('Nếu phần\n[từ thông] xuyên', 10.31, 11.55), ('qua mỗi vòng gần\nnhư nhau', 11.55, 12.81), ('và tổn hao nhỏ,\nđồng hồ phía', 12.81, 14.79), ('ra sẽ báo khoảng\n[ba volt].', 14.79, 16.45), ('Đổi sang\nbốn trăm vòng,', 16.45, 17.99), ('kết quả xấp\nxỉ [mười hai].', 17.99, 20.216666666666665)], 6: [('Có phải cứ thêm\nvòng dây là', 0, 1.53), ('ta tạo được\n[năng lượng miễn phí]?', 1.53, 3.63), ('Khi mắc tải,\ndòng điện bên thứ hai', 3.63, 6.05), ('cũng tạo ra\ntừ trường.', 6.05, 7.89), ('Nguồn bên\nthứ nhất phải', 7.89, 9.09), ('cung cấp thêm\nnăng lượng.', 9.09, 11.19), ('Với máy lí tưởng,', 11.19, 12.43), ('nếu tăng điện áp\nlên gấp đôi', 12.43, 14.39), ('thì để truyền\ncùng công suất', 14.39, 16.11), ('cho tải thuần trở,\ncường độ', 16.11, 17.75), ('dòng điện tương\nứng giảm [một nửa].', 17.75, 20.2)], 7: [('Cuối cùng\nhãy xem mô phỏng', 0, 1.31), ('khi dòng điện\ncuộn đầu được', 1.31, 2.83), ('giữ ổn định\ntheo [một chiều].', 2.83, 4.89), ('Trong lúc thay\nđổi ban đầu', 4.89, 6.21), ('có thể xuất hiện\ntín hiệu ngắn', 6.21, 7.91), ('ở đầu ra.', 7.91, 8.73), ('Sau đó\n[từ thông] đứng yên', 8.73, 10.83), ('và tín hiệu\nbiến mất.', 10.83, 12.65), ('Hóa ra hai\n[cuộn dây]', 12.65, 14.13), ('chỉ cần cùng tham gia\nvào một', 14.13, 15.83), ('từ trường\nđang thay đổi', 15.83, 17.13), ('để chuyển năng lượng\nqua chỗ', 17.13, 19.09), ('mà điện tích\nchẳng hề đi xuyên qua.', 19.09, 21.65)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 5, 't_hh': 16.45, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang 400 vòng', 'lech_dinh': 0}, {'khung': 7, 't_hh': 12.65, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Từ thông biến thiên', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang', 7: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
