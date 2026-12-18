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
TEN = 'Ép nửa ống khí, áp suất tăng mấy lần?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Ép nửa ống khí', khung1, 8.516666666666667, False, False),
    (2, 'Hai dự đoán', khung2, 9.933333333333334, 0.18, False),
    (3, 'Xem quay chậm', khung3, 17.25, 0.18, False),
    (4, 'Nén nhanh, khí nóng lên', khung4, 18.6, 0.18, False),
    (5, 'Bộ số liệu lí tưởng', khung5, 19.233333333333334, 0.18, False),
    (6, 'Định luật Boyle', khung6, 19.25, 0.18, False),
    (7, 'Đoán điểm bị che', khung7, 12.866666666666667, 0.18, False),
    (8, 'Khí trốn trong ống nối', khung8, 20.783333333333335, 0.18, True),
]
CHIA_CUM = {1: [('Trong chiếc\n[xilanh] này', 0, 0.97), ('có [bốn mươi mililít]\nkhông khí.', 0.97, 2.71), ('Mình nối đầu ống\nvới một [cảm biến],', 2.71, 5.27), ('rồi đẩy [piston]', 5.27, 6.49), ('vào đúng [nửa]\nquãng đường.', 6.49, 8.516666666666667)], 2: [('Một bạn đoán [áp suất]\ntăng gấp đôi.', 0, 1.91), ('Bạn khác\nnhìn màn hình', 1.91, 3.27), ('và bảo, khoan đã,', 3.27, 4.47), ('con số vừa nhảy cao\nhơn [gấp đôi] cơ mà.', 4.47, 7.23), ('Hai bạn có thể cùng\nquan sát đúng không?', 7.23, 9.933333333333334)], 3: [('Hãy xem\nlại đoạn [quay chậm].', 0, 2.09), ('Ngay sau cú\nđẩy nhanh,', 2.09, 3.43), ('[cảm biến] vọt\nlên, sau đó cứ', 3.43, 5.85), ('từ từ hạ\nxuống dù tay', 5.85, 7.51), ('vẫn giữ [piston]\nở nguyên vị trí.', 7.51, 9.71), ('Chiếc ống\ncó thể [bị hở].', 9.71, 11.07), ('Nhưng trước\nkhi kết luận,', 11.07, 12.71), ('ta còn một đại lượng cần\ntheo dõi.', 12.71, 14.63), ('Đó là [nhiệt độ]\ncủa khí trong ống.', 14.63, 17.25)], 4: [('Khi [nén nhanh],', 0, 0.59), ('ta thực hiện [công]\nlên khối khí.', 0.59, 3.43), ('Trong thời gian\nrất ngắn ấy,', 3.43, 5.13), ('khí chưa kịp truyền\nnhiều năng lượng', 5.13, 7.07), ('ra ngoài\nnên [nóng lên].', 7.07, 8.75), ('Giữ nguyên\n[thể tích],', 8.75, 10.05), ('chờ khí nguội về\n[nhiệt độ] phòng,', 10.05, 12.05), ('số đo [áp suất]\nmới ổn định.', 12.05, 14.29), ('Bây giờ ta mới', 14.29, 15.33), ('có thể so sánh\nhai trạng thái', 15.33, 17.03), ('ở [cùng nhiệt độ].', 17.03, 18.6)], 5: [('Đây là một bộ\nsố liệu lí tưởng', 0, 1.43), ('để bạn tính nhẩm.', 1.43, 2.55), ('Lúc đầu,\n[bốn mươi mililít] khí có', 2.55, 5.09), ('[áp suất] tuyệt đối\nmột trăm kilopascal.', 5.09, 7.89), ('Khi thể tích\ncòn [hai mươi mililít],', 7.89, 9.97), ('áp suất\nlà [hai trăm].', 9.97, 11.93), ('Nếu chỉ ép', 11.93, 12.87), ('xuống [ba mươi mililít]\nthì sao?', 12.87, 14.77), ('Lấy bốn nghìn chia\ncho ba mươi,', 14.77, 16.67), ('ta được khoảng\n[một trăm ba mươi ba].', 16.67, 19.233333333333334)], 6: [('Hãy nhân từng cặp số\ntrên bảng.', 0, 1.67), ('Tích của [áp suất]', 1.67, 3.05), ('và [thể tích] gần\nnhư giữ nguyên.', 3.05, 5.37), ('Đó là\n[định luật Boyle]', 5.37, 6.71), ('với một lượng\nkhí xác định', 6.71, 8.53), ('ở nhiệt độ\n[không đổi].', 8.53, 10.35), ('Vẽ áp suất\ntheo [thể tích],', 10.35, 12.03), ('bạn được\n[đường cong].', 12.03, 13.75), ('Thay trục ngang\nbằng [nghịch đảo]', 13.75, 15.37), ('của [thể tích],\ncác điểm', 15.37, 16.99), ('lại xếp\nthành một [đường thẳng].', 16.99, 19.25)], 7: [('Bạn còn có thể', 0, 0.61), ('thử giấu đi\nmột [điểm đo].', 0.61, 2.87), ('Nối các điểm còn', 2.87, 3.77), ('lại trên\n[đồ thị] thứ hai', 3.77, 5.263), ('rồi đọc giá\ntrị bị che.', 5.263, 6.97), ('Nếu [dự đoán] trúng,\nmối quan hệ này', 6.97, 9.15), ('đã giúp\nmình làm được nhiều', 9.15, 10.43), ('hơn việc mô tả\nmột lần nén.', 10.43, 12.866666666666667)], 8: [('Giờ nhìn\nxuống đầu [xilanh].', 0, 1.65), ('Giữa vạch số không\nvà [cảm biến]', 1.65, 3.63), ('còn một đoạn [ống nối]\ncũng chứa khí.', 3.63, 6.09), ('Nếu bỏ quên phần\n[thể tích] này,', 6.09, 8.15), ('bạn có thể nén\nđúng [nửa] số ghi', 8.15, 10.15), ('trên vạch mà', 10.15, 11.03), ('vẫn chưa giảm một\nnửa [thể tích] thật.', 11.03, 13.45), ('Một [đường cong]\ntưởng đơn giản hóa', 13.45, 15.51), ('ra còn giúp\nmình tìm', 15.51, 16.93), ('ra cả\nnhững chỗ chứa khí', 16.93, 18.49), ('mà mắt thường\ndễ bỏ qua.', 18.49, 20.783333333333335)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 2.71, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Đẩy vào nửa quãng', 'lech_dinh': 0}, {'khung': 3, 't_hh': 9.71, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Ống bị hở?', 'lech_dinh': 0}, {'khung': 4, 't_hh': 8.75, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Chờ khí nguội', 'lech_dinh': 0}, {'khung': 5, 't_hh': 11.93, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Ép còn 30 mL', 'lech_dinh': 0}, {'khung': 6, 't_hh': 10.35, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang p theo V', 'lech_dinh': 0}, {'khung': 7, 't_hh': 6.97, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Dự đoán trúng', 'lech_dinh': 0}, {'khung': 8, 't_hh': 6.09, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Thể tích thật', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'kham_pha', 7: 'nhe_nhang', 8: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
