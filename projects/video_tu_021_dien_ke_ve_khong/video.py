from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
TEN = 'Nam châm nằm giữa cuộn dây, sao kim điện kế lại về không?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Kim về số không', khung1, 17.85, False, False),
    (2, 'Làm lại thật chậm', khung2, 19.333333333333332, 0.18, False),
    (3, 'Màng tưởng tượng', khung3, 15.483333333333333, 0.18, False),
    (4, 'Đó là từ thông', khung4, 11.4, 0.18, False),
    (5, 'Khung cửa đón nắng', khung5, 17.883333333333333, 0.18, False),
    (6, 'Nhanh gấp bốn', khung6, 19.7, 0.18, False),
    (7, 'Định luật Faraday', khung7, 23.0, 0.18, True),
]
CHIA_CUM = {1: [('Đây là một cuộn\ndây đồng nối', 0, 1.47), ('với [điện kế],\nhoàn toàn không có pin.', 1.47, 3.45), ('Mình đưa một thanh\n[nam châm] vào,', 3.45, 5.21), ('kim [điện kế]\nbật sang phải.', 5.21, 7.77), ('Đẩy thanh [nam châm]\nđến tận giữa cuộn', 7.77, 9.89), ('rồi giữ lại,\nkim trở về [số không].', 9.89, 12.47), ('Lạ thật,\nlúc từ trường xuyên', 12.47, 14.53), ('qua cuộn\ndây rất mạnh', 14.53, 15.65), ('thì dòng điện\nlại biến đâu mất?', 15.65, 17.85)], 2: [('Mình làm\nlại thật chậm.', 0, 1.33), ('Đầu tiên đặt [nam châm]\nđứng yên ở xa.', 1.33, 3.83), ('Kim nằm giữa.', 3.83, 5.61), ('Khi cực bắc tiến về phía\ncuộn dây, kim lệch.', 5.61, 8.63), ('Mình dừng tay\ngiữa chừng,', 8.63, 9.93), ('kim lại trở về.', 9.93, 11.29), ('Rút [nam châm] ra', 11.29, 12.33), ('theo đúng\nđường vừa đi,', 12.33, 13.35), ('lần này kim\nlệch sang trái.', 13.35, 15.59), ('Cứ mỗi lần đổi\nchiều [chuyển động],', 15.59, 17.31), ('dòng điện\ncũng [đổi chiều].', 17.31, 19.333333333333332)], 3: [('Để theo dõi thứ\nđang thay đổi,', 0, 1.47), ('ta tô một màng\ntưởng tượng căng bên', 1.47, 3.61), ('trong một vòng dây.', 3.61, 5.19), ('Trên hình, mỗi đường\nmàu xanh tượng trưng', 5.19, 7.87), ('cho một phần từ\ntrường xuyên qua màng.', 7.87, 10.77), ('Khi [nam châm] tới gần,\nsố đường xuyên', 10.77, 13.13), ('qua theo cùng một\nchiều tăng lên.', 13.13, 15.483333333333333)], 4: [('Đại lượng vật lí\nmô tả điều này gọi', 0, 1.83), ('là [từ thông].', 1.83, 3.01), ('Giữ thanh\n[nam châm] đứng yên,', 3.01, 4.75), ('các đường xanh\nvẫn ở đó.', 4.75, 7.03), ('Chỉ có lượng xuyên\nqua màng', 7.03, 8.57), ('trong bức\nhình kế tiếp', 8.57, 9.73), ('là chẳng thay đổi.', 9.73, 11.4)], 5: [('Bạn có thể\nhình dung', 0, 0.83), ('[từ thông] giống\nlượng ánh sáng đi', 0.83, 2.67), ('qua một khung cửa.', 2.67, 4.39), ('Cùng ánh nắng ấy,\nnghiêng khung đi', 4.39, 6.37), ('thì phần đón được\ncũng khác.', 6.37, 8.05), ('Vì vậy ngay cả\nkhi [nam châm] đứng yên,', 8.05, 11.42), ('nếu xoay cuộn\ndây sao cho', 11.42, 12.99), ('[từ thông] thay đổi,\nta vẫn', 12.99, 15.21), ('có thể khiến kim điện\nkế [chuyển động].', 15.21, 17.883333333333333)], 6: [('Giờ mình kẻ hai vạch\ncố định trên bàn.', 0, 2.49), ('Lần đầu di chuyển\n[nam châm] từ vạch nọ', 2.49, 4.77), ('đến vạch kia\ntrong hai giây.', 4.77, 6.81), ('Lần sau\nchỉ mất nửa giây.', 6.81, 9.01), ('Độ thay đổi [từ thông]\ngiữa hai đầu', 9.01, 10.99), ('như nhau, nhưng diễn\nra nhanh [gấp bốn].', 10.99, 14.07), ('Độ lớn\n[suất điện động] cảm', 14.07, 15.65), ('ứng trung bình\ntrong lần sau', 15.65, 17.05), ('vì thế lớn [gấp bốn]\ntrong mô hình này.', 17.05, 19.7)], 7: [('Đó là nội dung\ncủa [định luật Faraday].', 0, 3.01), ('Nếu ngắt\nmột đầu dây,', 3.01, 4.43), ('giữa hai\nđầu cuộn vẫn', 4.43, 6.03), ('có thể xuất hiện\n[điện áp] cảm ứng', 6.03, 7.99), ('nhưng chẳng\ncòn đường kín', 7.99, 9.57), ('cho dòng điện\nchạy liên tục.', 9.57, 11.41), ('Vậy bí mật', 11.41, 12.39), ('của màn biểu\ndiễn đầu tiên nằm', 12.39, 14.47), ('trong đoạn phim\n[chuyển động].', 14.47, 16.15), ('Chỉ chụp một tấm\nảnh [nam châm]', 16.15, 18.11), ('đang ở đâu,\nbạn chưa có đủ dữ kiện', 18.11, 20.37), ('để đoán kim\nsẽ lệch về phía nào.', 20.37, 23.0)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 12.47, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Kim về số không', 'lech_dinh': 0}, {'khung': 4, 't_hh': 3.01, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Hai ảnh liên tiếp', 'lech_dinh': 0}, {'khung': 5, 't_hh': 8.05, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Xoay cuộn dây', 'lech_dinh': 0}, {'khung': 7, 't_hh': 3.01, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Hở mạch', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang', 7: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
