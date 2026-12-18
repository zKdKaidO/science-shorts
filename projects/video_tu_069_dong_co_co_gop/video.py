from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
TEN = 'Động cơ điện vượt qua nửa vòng khó nhất ra sao?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Quay rồi dừng', khung1, 20.083333333333332, False, False),
    (2, 'Nhìn dọc trục', khung2, 19.483333333333334, 0.18, False),
    (3, 'Như xoay vô lăng', khung3, 12.816666666666666, 0.18, False),
    (4, 'Vị trí chết', khung4, 12.816666666666666, 0.18, False),
    (5, 'Vượt qua rồi bị kéo về', khung5, 19.516666666666666, 0.18, False),
    (6, 'Cổ góp', khung6, 20.383333333333333, 0.18, False),
    (7, 'Nhiều cuộn lệch góc', khung7, 19.85, 0.18, True),
]
CHIA_CUM = {1: [('Một đoạn dây\ncó dòng điện đặt trong', 0, 1.75), ('[từ trường]\ncó thể bị đẩy sang bên.', 1.75, 4.27), ('Gấp dây\nthành một cái [khung],', 4.27, 5.81), ('ta còn\ncó thể khiến nó [quay].', 5.81, 7.59), ('Nhưng hãy thử lắp\nmột động cơ đơn giản', 7.59, 10.31), ('tới đúng bước ấy\nrồi bật điện.', 10.31, 12.51), ('[Khung] quay\nđược một đoạn,', 12.51, 13.97), ('lắc lư vài cái\nvà dừng.', 13.97, 16.31), ('Vì sao nó\nchẳng chịu [quay] mãi', 16.31, 18.25), ('như cánh quạt\ntrên bàn?', 18.25, 20.083333333333332)], 2: [('Hãy nhìn\ntừ phía đầu [trục].', 0, 1.45), ('Hai cạnh đối diện\ncủa [khung] nằm', 1.45, 3.71), ('trong [từ trường]\ngiữa hai cực nam châm.', 3.71, 6.03), ('Dòng điện chạy\ndọc cạnh bên trái', 6.03, 7.95), ('theo một chiều\nrồi trở về', 7.95, 9.45), ('ở cạnh bên phải\ntheo chiều ngược lại.', 9.45, 12.41), ('Vì vậy hai cạnh\nchịu hai [lực] ngược', 12.41, 14.93), ('hướng nhau,\nmột bên bị đẩy lên,', 14.93, 17.15), ('bên còn\nlại bị đẩy xuống.', 17.15, 19.483333333333334)], 3: [('Hai [lực] tác dụng\nở hai chỗ khác nhau,', 0, 1.91), ('giống như hai tay', 1.91, 2.95), ('bạn đang xoay\n[vô lăng].', 2.95, 4.61), ('[Khung] bắt\nđầu quay.', 4.61, 6.51), ('Nhưng khi xoay đi,', 6.51, 7.79), ('khoảng cách\nvuông góc', 7.79, 9.05), ('từ [trục]\nđến đường tác dụng', 9.05, 10.77), ('của mỗi [lực]\ncũng thay đổi.', 10.77, 12.816666666666666)], 4: [('Có một vị trí', 0, 0.77), ('mà cả hai đường lực đi\nqua [trục].', 0.77, 2.79), ('Lúc ấy tác dụng làm quay\n[bằng không].', 2.79, 5.81), ('Nhìn từ đầu [trục],', 5.81, 6.87), ('bạn có thể\ntự kiểm tra', 6.87, 8.21), ('bằng cách kéo dài\nhai mũi tên [lực]', 8.21, 10.19), ('cho tới khi chúng\nchạm tâm [quay].', 10.19, 12.816666666666666)], 5: [('Nhờ [quán tính],\nkhung đang có tốc độ', 0, 1.87), ('có thể vượt\nqua vị trí đó.', 1.87, 4.11), ('Rắc rối xuất\nhiện ngay', 4.11, 5.59), ('sau khi vượt qua.', 5.59, 7.31), ('Nếu dòng điện\ntrong [khung]', 7.31, 8.73), ('vẫn giữ chiều cũ,\nhai [lực] giờ', 8.73, 10.57), ('lại có xu hướng kéo\n[khung] quay trở về.', 10.57, 13.23), ('Ta cần một cách\n[đổi chiều]', 13.23, 14.91), ('dòng đúng lúc\nmà người đứng ngoài', 14.91, 16.65), ('chẳng phải liên tục\nđảo hai cực pin.', 16.65, 19.516666666666666)], 6: [('Nhìn xuống [trục],', 0, 0.59), ('có một vòng kim\nloại bị chia', 0.59, 2.29), ('thành hai nửa cách\nđiện với nhau.', 2.29, 4.05), ('Mỗi nửa nối\nvới một đầu dây', 4.05, 5.87), ('và cùng quay\ntheo [khung].', 5.87, 8.07), ('Hai [chổi] tiếp xúc', 8.07, 9.29), ('với nguồn\nthì đứng yên.', 9.29, 12.15), ('Sau mỗi nửa vòng,', 12.15, 13.17), ('hai nửa kim loại\nđổi [chổi] tiếp xúc,', 13.17, 15.33), ('thế là dòng\ntrong [khung] đảo chiều,', 15.33, 17.29), ('còn chiều [quay] mong\nmuốn được duy trì.', 17.29, 20.383333333333333)], 7: [('Nếu [khung] đơn\nđứng yên ngay', 0, 1.31), ('đúng điểm khó khởi động\nthì sao?', 1.31, 3.57), ('Nhiều động cơ\nthực tế dùng', 3.57, 5.53), ('nhiều cuộn đặt\nlệch góc để', 5.53, 7.29), ('khi cuộn này\nít tạo [mômen],', 7.29, 9.05), ('cuộn khác vẫn\ncó thể góp sức.', 9.05, 11.91), ('Bộ phận nhỏ\ntrên trục tên là [cổ góp]', 11.91, 14.15), ('đã biến nguồn điện\nmột chiều bên ngoài', 14.15, 16.33), ('thành những\nlần [đổi chiều]', 16.33, 17.79), ('vừa đúng nhịp\nở bên trong.', 17.79, 19.85)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 7.59, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Quay rồi dừng', 'lech_dinh': 0}, {'khung': 2, 't_hh': 12.41, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Hai lực ngược hướng', 'lech_dinh': 0}, {'khung': 3, 't_hh': 4.61, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Cánh tay đòn', 'lech_dinh': 0}, {'khung': 4, 't_hh': 5.81, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Kéo dài đường lực', 'lech_dinh': 0}, {'khung': 6, 't_hh': 12.15, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Đảo dòng sau nửa vòng', 'lech_dinh': 0}, {'khung': 7, 't_hh': 3.57, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Nhiều cuộn lệch góc', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang', 7: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
