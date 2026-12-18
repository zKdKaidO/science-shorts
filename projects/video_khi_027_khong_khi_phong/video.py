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
TEN = 'Một căn phòng trống chứa bao nhiêu kilôgam không khí?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Cân không khí trong phòng', khung1, 18.65, False, False),
    (2, 'Sáu mươi mét khối', khung2, 16.866666666666667, 0.18, False),
    (3, 'Cùng thể tích, khác lượng khí', khung3, 9.483333333333333, 0.18, False),
    (4, 'Phương trình trạng thái', khung4, 15.4, 0.18, False),
    (5, 'Tính số mol', khung5, 17.216666666666665, 0.18, False),
    (6, 'Gần bảy mươi kilôgam', khung6, 21.566666666666666, 0.18, False),
    (7, 'Sao không thấy nặng', khung7, 11.7, 0.18, False),
    (8, 'Một mét khối', khung8, 14.616666666666667, 0.18, True),
]
CHIA_CUM = {1: [('Hãy nhìn căn\n[phòng trống] này', 0, 1.27), ('và đoán xem,', 1.27, 2.21), ('nếu có thể gom toàn bộ\nkhông khí', 2.21, 4.39), ('trong phòng lại\nlên một [chiếc cân],', 4.39, 6.23), ('bạn sẽ đọc\nđược vài gam,', 6.23, 8.45), ('vài kilôgam,\nhay [khối lượng] gần', 8.45, 10.85), ('bằng một\n[người trưởng thành]?', 10.85, 12.71), ('Câu trả lời\nsẽ khá [khó tin]', 12.71, 14.61), ('nếu bạn vừa đưa\ntay quơ một vòng', 14.61, 16.67), ('mà chẳng cảm\nthấy vướng gì.', 16.67, 18.65)], 2: [('Căn phòng rộng\n[bốn mét],', 0, 1.05), ('dài [năm mét],\ntrần cao ba mét.', 1.05, 3.27), ('Mình tạm bỏ\nqua bàn ghế', 3.27, 4.99), ('và coi\n[không khí khô],', 4.99, 6.27), ('có [nhiệt độ] khoảng\nhai mươi bảy độ C,', 6.27, 8.85), ('[áp suất] tuyệt đối\nmột trăm kilopascal.', 8.85, 12.01), ('Nhân ba kích\nthước lại,', 12.01, 13.49), ('ta đang tìm\n[khối lượng]', 13.49, 14.81), ('của [sáu mươi\nmét khối] khí.', 14.81, 16.866666666666667)], 3: [('Khó ở chỗ,\ncùng một thể tích ấy,', 0, 2.09), ('có thể nhốt\nvào nhiều', 2.09, 3.35), ('hay ít\n[phân tử] tùy', 3.35, 4.97), ('theo áp suất\nvà [nhiệt độ].', 4.97, 6.41), ('Ta cần [phương trình]\ntrạng thái khí lí tưởng.', 6.41, 9.483333333333333)], 4: [('Trên màn hình,\nvế trái', 0, 1.27), ('là [áp suất] nhân\nvới thể tích.', 1.27, 3.15), ('Vế phải\ncho biết tích ấy liên', 3.15, 4.87), ('quan thế nào\nđến [số mol] khí', 4.87, 6.49), ('và [nhiệt độ]\ntuyệt đối.', 6.49, 8.41), ('Ta đang dùng [số mol]\nvì phép nhân', 8.41, 10.95), ('với [khối lượng]\ncủa một mol sẽ', 10.95, 12.81), ('cho ra trực tiếp\n[khối lượng] cần cân.', 12.81, 15.4)], 5: [('Đầu tiên đổi\n[áp suất]', 0, 1.03), ('thành [một trăm\nnghìn] pascal.', 1.03, 2.77), ('Nhân với sáu mươi,\nđược [sáu triệu].', 2.77, 5.75), ('Lấy con số này chia', 5.75, 7.21), ('cho [hằng số khí]\nkhoảng tám phẩy ba mốt', 7.21, 9.01), ('và chia tiếp', 9.01, 10.27), ('cho [nhiệt độ]\nba trăm kelvin.', 10.27, 12.45), ('Sau khi làm tròn,\ntrong phòng', 12.45, 14.77), ('có khoảng [hai nghìn\nbốn trăm] mol khí.', 14.77, 17.216666666666665)], 6: [('Một mol\nlà cách đếm một nhóm', 0, 1.63), ('cực nhiều [phân tử]\ncùng lúc, giống', 1.63, 3.59), ('như ta dùng đơn vị [tá]\nđể đếm trứng.', 3.59, 7.19), ('Không khí chủ yếu\nchứa [nitrogen]', 7.19, 8.91), ('và [oxygen],\ncùng một ít khí khác.', 8.91, 11.79), ('Nếu tính theo\nthành phần thường gặp,', 11.79, 13.57), ('trung bình mỗi mol\n[không khí khô] có', 13.57, 15.91), ('khối lượng khoảng\n[hai mươi chín gam].', 15.91, 18.21), ('Giờ nhân lên,', 18.21, 19.17), ('ta được gần\n[bảy mươi] kilôgam.', 19.17, 21.566666666666666)], 7: [('Vậy tại sao bước\nvào phòng', 0, 1.59), ('bạn không\ncảm thấy mình', 1.59, 3.01), ('đang đẩy cả\nmột người lớn', 3.01, 4.37), ('ra khỏi đường đi?', 4.37, 5.73), ('Cơ thể chỉ chiếm\nchỗ một phần nhỏ', 5.73, 7.93), ('của căn phòng\nvà không khí', 7.93, 9.63), ('có thể [len quanh]\nngười bạn.', 9.63, 11.7)], 8: [('Hãy thu vùng màu\ntrên màn hình', 0, 1.31), ('xuống đúng\n[một mét khối].', 1.31, 3.33), ('Phần ấy chỉ nặng hơn\n[một kilôgam] một chút.', 3.33, 6.33), ('Chính sáu mươi\nphần nhỏ', 6.33, 8.13), ('như thế đã cộng lại', 8.13, 9.55), ('thành một\n[khối lượng] lớn ngay', 9.55, 11.01), ('trước mắt mà ta', 11.01, 12.17), ('vẫn quen gọi\nlà [phòng trống].', 12.17, 14.616666666666667)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 12.71, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Gam, kilôgam hay hơn?', 'lech_dinh': 0}, {'khung': 2, 't_hh': 12.01, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang 60 m³ khí', 'lech_dinh': 0}, {'khung': 3, 't_hh': 6.41, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Phương trình trạng thái', 'lech_dinh': 0}, {'khung': 4, 't_hh': 8.41, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Từ số mol ra khối lượng', 'lech_dinh': 0}, {'khung': 5, 't_hh': 12.45, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Khoảng 2400 mol', 'lech_dinh': 0}, {'khung': 6, 't_hh': 7.19, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Thành phần không khí', 'lech_dinh': 0}, {'khung': 8, 't_hh': 6.33, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Sáu mươi phần cộng lại', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'kham_pha', 7: 'nhe_nhang', 8: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
