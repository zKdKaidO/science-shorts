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
TEN = 'Quả bóng co trong ngăn lạnh có bị mất khí?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Quả bóng nhăn lại', khung1, 17.116666666666667, False, False),
    (2, 'Xilanh nằm ngang', khung2, 19.966666666666665, 0.18, False),
    (3, 'Đợi piston đứng yên', khung3, 17.4, 0.18, False),
    (4, 'Câu hỏi bẫy', khung4, 12.7, 0.18, False),
    (5, 'Mốc của thang đo', khung5, 12.483333333333333, 0.18, False),
    (6, 'Đổi sang kelvin', khung6, 19.833333333333332, 0.18, False),
    (7, 'Định luật Charles', khung7, 11.583333333333334, 0.18, False),
    (8, 'Quay lại quả bóng', khung8, 12.383333333333333, 0.18, True),
]
CHIA_CUM = {1: [('Một [quả bóng]\nđược buộc chặt', 0, 1.19), ('trông [căng] tròn lúc\nở trong phòng.', 1.19, 3.43), ('Đem nó vào chỗ [lạnh],\nbề mặt bỗng nhăn', 3.43, 5.93), ('lại như vừa\nbị xì hơi.', 5.93, 7.75), ('Điều lạ là\nkhi đặt lại', 7.75, 9.49), ('trên bàn một lúc,\nnó tự [căng]', 9.49, 11.43), ('lên dù chẳng ai bơm\nthêm chút khí nào.', 11.43, 14.07), ('Có cách nào dự đoán\nnó co bao nhiêu không?', 14.07, 17.116666666666667)], 2: [('Vỏ bóng cao\nsu lúc [căng],', 0, 1.43), ('lúc chùng,\nnên [áp suất] bên', 1.43, 3.19), ('trong cũng\ncó thể thay đổi.', 3.19, 5.15), ('Muốn nhìn rõ\nriêng tác dụng', 5.15, 6.81), ('của [nhiệt độ],\nmình chuyển sang', 6.81, 8.63), ('một dụng cụ dễ\nkiểm soát hơn.', 8.63, 10.37), ('Đây là một [xilanh]\nkín đặt ngang,', 10.37, 12.91), ('với [piston] rất nhẹ\ncó thể trượt gần', 12.91, 15.57), ('như không [ma sát].', 15.57, 16.65), ('Mặt ngoài piston chịu\náp suất [khí quyển].', 16.65, 19.966666666666665)], 3: [('Đặt phần chứa khí\nvào một [bể nước]', 0, 1.45), ('và chờ [nhiệt độ]\ncân bằng.', 1.45, 3.25), ('Ta ghi\nlại vị trí [piston].', 3.25, 5.35), ('Khi nước ấm dần,\n[piston] dịch ra ngoài.', 5.35, 7.75), ('Đừng đọc vội ngay lúc nó\nđang chạy.', 7.75, 10.39), ('Ở mỗi mức\n[nhiệt độ],', 10.39, 11.57), ('mình đều đợi\npiston [đứng yên]', 11.57, 13.61), ('để [áp suất] khí bên\ntrong gần', 13.61, 15.45), ('bằng [áp suất] ngoài\nnhư lần đầu.', 15.45, 17.4)], 4: [('Giờ là câu hỏi\ndễ mắc bẫy nhất.', 0, 1.87), ('Từ hai mươi độ C\nlên bốn mươi độ C,', 1.87, 4.19), ('số chỉ nhiệt kế\ntăng [gấp đôi].', 4.19, 6.75), ('[Thể tích] khí\ncó tăng gấp đôi không?', 6.75, 8.91), ('Nhìn vạch chia\ntrên ống,', 8.91, 10.29), ('nó chỉ tăng chưa\nđến [một phần mười].', 10.29, 12.7)], 5: [('Bí quyết nằm ở chỗ', 0, 1.25), ('ta chọn điểm bắt đầu\nđể đếm [nhiệt độ].', 1.25, 3.85), ('Thử nghĩ xem,\nchỉ cần đổi cách đặt [mốc]', 3.85, 6.35), ('trên nhiệt kế,\nta đã có thể làm [tỉ số]', 6.35, 8.87), ('của hai số\nđo thay đổi', 8.87, 10.39), ('dù chiếc [xilanh]\nvẫn vậy.', 10.39, 12.483333333333333)], 6: [('Hai mươi độ\nC tương ứng', 0, 1.29), ('khoảng hai trăm chín\nmươi ba [kelvin].', 1.29, 3.43), ('Bốn mươi độ C', 3.43, 5.13), ('là khoảng\nba trăm mười ba [kelvin].', 5.13, 7.33), ('Với lượng\nkhí cố định', 7.33, 8.91), ('ở [áp suất]\nkhông đổi,', 8.91, 10.09), ('thể tích tỉ lệ\nvới nhiệt độ [tuyệt đối].', 10.09, 12.79), ('Thử lấy\nba trăm mười ba chia', 12.79, 14.89), ('cho hai trăm chín mươi ba,\nkết quả chỉ', 14.89, 17.49), ('nhỉnh hơn một khoảng\n[bảy phần trăm].', 17.49, 19.833333333333332)], 7: [('Đó là\n[định luật Charles].', 0, 1.81), ('Nếu vẽ thể tích\ntheo [nhiệt độ] Celsius,', 1.81, 4.33), ('đường thẳng\nsẽ cắt trục đứng', 4.33, 6.11), ('ở phía\ntrên số không.', 6.11, 7.53), ('Đổi sang [kelvin],', 7.53, 8.79), ('đường kéo dài mới\nhướng về [gốc tọa độ].', 8.79, 11.583333333333334)], 8: [('Còn [quả bóng]\nban đầu?', 0, 1.07), ('[Vỏ] của nó\nkhiến việc', 1.07, 2.83), ('tính chính xác\nphức tạp hơn,', 2.83, 4.49), ('nhưng chỉ riêng\nviệc hạ [nhiệt độ]', 4.49, 6.33), ('đã đủ khiến khí\nchiếm ít chỗ hơn,', 6.33, 8.71), ('ngay cả khi', 8.71, 9.63), ('vẫn giữ nguyên từng\n[phân tử] bên trong.', 9.63, 12.383333333333333)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 3.43, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Vào chỗ lạnh', 'lech_dinh': 0}, {'khung': 2, 't_hh': 10.37, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Xilanh đặt ngang', 'lech_dinh': 0}, {'khung': 3, 't_hh': 5.35, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Piston dịch ra', 'lech_dinh': 0}, {'khung': 4, 't_hh': 8.91, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Chưa tới một phần mười', 'lech_dinh': 0}, {'khung': 6, 't_hh': 7.33, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Thể tích theo T', 'lech_dinh': 0}, {'khung': 7, 't_hh': 7.53, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Thể tích theo K', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'kham_pha', 7: 'nhe_nhang', 8: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
