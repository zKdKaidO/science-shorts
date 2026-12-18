from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8
TEN = 'Vì sao lốp xe vừa chạy xa lại báo áp suất cao hơn?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Bốn lốp đều tăng', khung1, 16.25, False, False),
    (2, 'Một bình cứng', khung2, 16.983333333333334, 0.18, False),
    (3, 'Phân tử va vào thành', khung3, 19.85, 0.18, False),
    (4, 'Dự báo một con số', khung4, 12.05, 0.18, False),
    (5, 'Mười phần trăm', khung5, 12.466666666666667, 0.18, False),
    (6, 'Cái bẫy trên màn hình', khung6, 18.016666666666666, 0.18, False),
    (7, 'Phép nhân sai', khung7, 10.683333333333334, 0.18, False),
    (8, 'Vạch số không', khung8, 11.916666666666666, 0.18, True),
]
CHIA_CUM = {1: [('Buổi sáng,\nmàn hình xe báo', 0, 1.39), ('[áp suất] bốn\nlốp khá đều nhau.', 1.39, 3.51), ('Sau một chặng\nđường dài,', 3.51, 5.17), ('cả bốn con\nsố đều tăng.', 5.17, 6.91), ('Chẳng có chiếc\n[máy bơm] nào chạy', 6.91, 8.81), ('theo xe cả.', 8.81, 9.93), ('Vậy bằng cách\nnào đám khí cũ', 9.93, 11.89), ('lại có thể đẩy lên', 11.89, 12.89), ('thành lốp mạnh\nhơn lúc xe', 12.89, 14.55), ('còn nằm\ntrong [gara]?', 14.55, 16.25)], 2: [('Ta thay lốp xe\nbằng một [bình cứng]', 0, 1.59), ('có [thể tích]\ncố định', 1.59, 2.83), ('và giữ kín cùng một lượng\nkhông khí.', 2.83, 5.19), ('Một đầu dò ghi\n[nhiệt độ],', 5.19, 6.59), ('một cảm biến\nghi [áp suất].', 6.59, 9.15), ('Trong mô phỏng,\nmình cho bình đi', 9.15, 10.73), ('qua các bể\nnước ấm dần.', 10.73, 12.27), ('Mỗi lần đợi đủ lâu,', 12.27, 13.67), ('ta có một\ncặp số mới', 13.67, 15.29), ('để đưa\nlên [đồ thị].', 15.29, 16.983333333333334)], 3: [('Hãy theo dõi\nmột phân tử khí', 0, 1.57), ('đang bay qua bình.', 1.57, 3.23), ('Khi [va] vào thành\nrồi bật ngược lại,', 3.23, 5.27), ('nó truyền cho\nthành một [xung lượng].', 5.27, 7.27), ('Khí nóng hơn,\ncác phân tử', 7.27, 9.21), ('chuyển động\n[nhanh hơn] về trung bình.', 9.21, 11.71), ('Chúng vừa\ncó thể [va]', 11.71, 12.83), ('vào thành\nthường xuyên hơn', 12.83, 14.13), ('vừa truyền nhiều\n[xung lượng] hơn', 14.13, 15.79), ('trong mỗi lần\n[va] chạm.', 15.79, 17.63), ('[Áp suất]\nvì thế tăng lên.', 17.63, 19.85)], 4: [('Bây giờ thử dự\nbáo một con số.', 0, 1.73), ('Buổi sáng\n[nhiệt độ] khí', 1.73, 3.13), ('là hai mươi bảy\nđộ C,', 3.13, 4.67), ('tương ứng khoảng\n[ba trăm kelvin].', 4.67, 6.65), ('Sau đó tăng\nlên năm mươi bảy độ C,', 6.65, 9.19), ('tức khoảng\n[ba trăm ba mươi kelvin].', 9.19, 12.05)], 5: [('Trong mô hình\n[đẳng tích],', 0, 0.93), ('nhiệt độ tuyệt đối\ntăng [mười phần trăm]', 0.93, 2.75), ('thì áp suất\n[tuyệt đối]', 2.75, 4.05), ('cũng tăng\n[mười phần trăm].', 4.05, 5.97), ('Thử che số cuối\ntrên [áp kế]', 5.97, 7.93), ('và dùng riêng tỉ số\nhai [nhiệt độ] này', 7.93, 10.29), ('để điền\nvào chỗ trống.', 10.29, 12.466666666666667)], 6: [('Có một [cái bẫy] ngay\ntrên màn hình xe.', 0, 1.77), ('Giả sử áp kế\nbáo [hai bar] so', 1.77, 3.87), ('với không khí\nngoài trời,', 3.87, 5.13), ('còn [áp suất] khí\nquyển xấp xỉ một bar.', 5.13, 8.57), ('Bên trong lốp\nkhi đó', 8.57, 9.91), ('là ba bar\n[tuyệt đối].', 9.91, 11.47), ('Tăng [mười\nphần trăm]', 11.47, 12.59), ('ta được\n[ba phẩy ba].', 12.59, 13.89), ('Trừ đi [một bar]\nbên ngoài,', 13.89, 15.52), ('màn hình\ncó thể hiện [hai phẩy ba].', 15.52, 18.016666666666666)], 7: [('Nếu lấy ngay\n[hai bar] ban đầu nhân', 0, 1.61), ('với một phẩy một thì\nmình đã đoán [sai].', 1.61, 4.07), ('Lốp thật\ncòn [biến dạng] khi lăn,', 4.07, 6.13), ('và chính quá trình\n[biến dạng] lặp', 6.13, 8.19), ('đi lặp lại\ncũng làm nó [ấm lên].', 8.19, 10.683333333333334)], 8: [('Những con số\ntrên đây', 0, 1.23), ('chỉ minh họa\ncho một bình gần', 1.23, 3.37), ('như giữ nguyên\n[thể tích].', 3.37, 4.65), ('Khi so hai lần đo,', 4.65, 6.25), ('bạn hãy\nđể ý cả [nhiệt độ]', 6.25, 8.25), ('của khí\nvà [vạch số không]', 8.25, 9.71), ('mà chiếc đồng hồ\nđã chọn.', 9.71, 11.916666666666666)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 3.51, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Sau chặng dài', 'lech_dinh': 0}, {'khung': 2, 't_hh': 9.15, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Qua các bể ấm dần', 'lech_dinh': 0}, {'khung': 3, 't_hh': 7.27, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Nhanh hơn, va mạnh hơn', 'lech_dinh': 0}, {'khung': 5, 't_hh': 5.97, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Che số cuối', 'lech_dinh': 0}, {'khung': 6, 't_hh': 8.57, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Áp suất tuyệt đối', 'lech_dinh': 0}, {'khung': 7, 't_hh': 4.07, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Lốp biến dạng khi lăn', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'kham_pha', 7: 'nhe_nhang', 8: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
