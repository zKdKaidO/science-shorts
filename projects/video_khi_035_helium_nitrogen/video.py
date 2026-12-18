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
TEN = 'Helium hay nitrogen có hạt chạy nhanh hơn ở cùng nhiệt độ?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Cuộc đua hai quả bóng', khung1, 18.116666666666667, False, False),
    (2, 'Một cặp ngẫu nhiên', khung2, 18.983333333333334, 0.18, False),
    (3, 'Đo cả đám đông', khung3, 19.333333333333332, 0.18, False),
    (4, 'Nhiệt độ cho biết gì', khung4, 10.983333333333333, 0.18, False),
    (5, 'Nhẹ thì phải nhanh', khung5, 15.65, 0.18, False),
    (6, 'Căn của bảy', khung6, 20.983333333333334, 0.18, False),
    (7, 'Nhiệt kế vẫn như nhau', khung7, 13.783333333333333, 0.18, False),
    (8, 'Đội thắng, hạt bất ngờ', khung8, 8.883333333333333, 0.18, True),
]
CHIA_CUM = {1: [('Trong một quả bóng\nlà [helium].', 0, 1.35), ('Quả còn\nlại chứa [nitrogen].', 1.35, 3.87), ('Cả hai nằm cạnh\nnhau suốt buổi', 3.87, 5.81), ('và nhiệt kế báo\ncùng [nhiệt độ].', 5.81, 7.61), ('Nếu có thể mở\nmột [cuộc đua]', 7.61, 9.27), ('giữa các hạt khí\ntrong hai quả bóng,', 9.27, 11.39), ('đội nào\nsẽ [nhanh hơn]?', 11.39, 13.53), ('Cẩn thận nhé,', 13.53, 14.47), ('câu trả lời\ncòn phụ thuộc', 14.47, 16.11), ('vào cách\nbạn chọn người thi.', 16.11, 18.116666666666667)], 2: [('Mình rút ngẫu\nnhiên một nguyên', 0, 1.49), ('tử helium\nvà một phân tử [nitrogen].', 1.49, 4.45), ('Nhấn nút chạy chậm,', 4.45, 5.73), ('hạt nhẹ hơn\nđang bay vèo', 5.73, 7.39), ('qua màn hình\nthì [bất ngờ] đổi hướng', 7.39, 9.57), ('sau một cú\n[va chạm].', 9.57, 10.95), ('Hạt nặng hơn vừa\nnhận thêm năng lượng,', 10.95, 13.13), ('có lúc\nlại [vượt lên].', 13.13, 15.09), ('Từ duy nhất\nmột cặp,', 15.09, 16.41), ('ta khó lòng trao cúp\ncho [cả đội].', 16.41, 18.983333333333334)], 3: [('Thay vì\ntheo hai hạt,', 0, 1.01), ('hãy đo độ\nlớn vận tốc', 1.01, 2.61), ('của [rất nhiều hạt]', 2.61, 3.57), ('tại cùng một\nthời điểm.', 3.57, 5.55), ('Mỗi hạt được xếp', 5.55, 6.83), ('vào một ô\ntheo khoảng [tốc độ].', 6.83, 9.05), ('Khi các cột\nhiện ra,', 9.05, 10.43), ('bạn thấy hai\ndải rộng chồng', 10.43, 12.27), ('lên nhau một phần.', 12.27, 13.85), ('Ngay bên\ntrong một bình khí', 13.85, 15.37), ('đang cân bằng nhiệt,\ncác hạt', 15.37, 17.15), ('cũng không hề chạy\ncùng [tốc độ].', 17.15, 19.333333333333332)], 4: [('Mấu chốt nằm ở thứ', 0, 1.09), ('mà [nhiệt độ]\ncho ta biết.', 1.09, 2.83), ('Trong mô hình\nkhí lí tưởng,', 2.83, 4.55), ('ở cùng [nhiệt độ]\ntuyệt đối,', 4.55, 6.41), ('[động năng] tịnh\ntiến trung bình', 6.41, 8.15), ('của một hạt là\nnhư nhau cho hai đội.', 8.15, 10.983333333333333)], 5: [('Nhưng [động năng]\ntịnh tiến', 0, 1.05), ('lại phụ\nthuộc cả khối', 1.05, 2.57), ('lượng lẫn\n[bình phương] tốc độ.', 2.57, 4.65), ('Hạt nhẹ cần chuyển\nđộng [nhanh hơn] về', 4.65, 6.73), ('mặt [thống kê]\nđể đạt cùng giá trị ấy.', 6.73, 9.97), ('Nếu khối lượng chỉ\ncòn [một phần tư]', 9.97, 12.03), ('thì tốc độ đặc trưng\ncần tăng [gấp đôi]', 12.03, 14.35), ('để bù lại.', 14.35, 15.65)], 6: [('Ta dùng một\ncách tính gọn.', 0, 1.23), ('[Bình phương]\ntốc độ từng hạt,', 1.23, 2.89), ('lấy trung bình\nrồi [khai căn].', 2.89, 5.29), ('Phân tử [nitrogen]\nnặng khoảng', 5.29, 7.19), ('[gấp bảy] lần\nnguyên tử helium.', 7.19, 9.37), ('Vì thế [tốc độ] tính\ntheo cách vừa', 9.37, 11.39), ('rồi của helium lớn\ngấp [căn bậc hai]', 11.39, 13.83), ('của bảy, tức khoảng\n[hai phẩy sáu] lần.', 13.83, 16.61), ('Trên biểu đồ, đường', 16.61, 18.07), ('của helium vươn xa\nhơn về [bên phải].', 18.07, 20.983333333333334)], 7: [('Nếu bây giờ đặt\nthêm một [nhiệt kế]', 0, 1.73), ('vào bình\n[helium], bạn', 1.73, 3.35), ('vẫn nhận đúng số đo\nnhư bình [nitrogen].', 3.35, 6.23), ('Chuyển động quay\ncủa phân tử [nitrogen]', 6.23, 8.21), ('còn có thể góp\nvào nội năng,', 8.21, 10.35), ('nên ta đã cẩn thận', 10.35, 11.87), ('chỉ so phần\n[tịnh tiến].', 11.87, 13.783333333333333)], 8: [('[Cuộc đua]\ncó đội thắng rõ', 0, 1.21), ('khi xét cả\n[đám đông], còn', 1.21, 2.99), ('với hai hạt chọn\nngẫu nhiên lúc đầu,', 2.99, 5.07), ('một cú vượt\n[bất ngờ]', 5.07, 6.55), ('vẫn hoàn toàn\ncó thể xảy ra.', 6.55, 8.883333333333333)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 7.61, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Cuộc đua', 'lech_dinh': 0}, {'khung': 2, 't_hh': 15.09, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Một cặp chưa đủ', 'lech_dinh': 0}, {'khung': 3, 't_hh': 9.05, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Hai phân bố tốc độ', 'lech_dinh': 0}, {'khung': 5, 't_hh': 9.97, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Một phần tư khối lượng', 'lech_dinh': 0}, {'khung': 6, 't_hh': 5.29, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Căn bậc hai của 7', 'lech_dinh': 0}, {'khung': 7, 't_hh': 6.23, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Chỉ so phần tịnh tiến', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'kham_pha', 7: 'nhe_nhang', 8: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
