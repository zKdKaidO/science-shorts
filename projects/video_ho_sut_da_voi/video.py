from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
TEN = 'Hố sụt mở ra sau một đêm đã hình thành bao lâu?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Bãi cỏ hôm qua', khung1, 19.983333333333334, False, False),
    (2, 'Nước mưa thấm qua đất', khung2, 26.633333333333333, 0.18, False),
    (3, 'Nước theo khe nứt', khung3, 18.983333333333334, 0.18, False),
    (4, 'Đất còn bắc thành vòm', khung4, 17.5, 0.18, False),
    (5, 'Mái vòm mỏng dần', khung5, 19.166666666666668, 0.18, False),
    (6, 'Nếu lớp phủ là cát?', khung6, 19.833333333333332, 0.18, True),
]
CHIA_CUM = {1: [('Hãy hình dung\nchiều hôm qua,', 0.0, 1.28), ('[bãi cỏ] này phẳng\nđến mức bạn có thể', 1.28, 3.62), ('đặt một chiếc bàn\nở bất cứ đâu.', 3.62, 5.32), ('Sáng nay, giữa [bãi cỏ]\nxuất hiện một hố', 5.32, 8.62), ('sâu gần tròn,\nthành dựng đứng.', 8.62, 10.82), ('Nếu chỉ xem hai bức ảnh,\nbạn sẽ tưởng cả khối đất', 10.82, 13.82), ('vừa bị ai mang đi trong đêm.', 13.82, 16.18), ('Thật ra phần đầu\ncủa câu chuyện', 16.18, 17.94), ('có thể dài hơn đời người.', 17.94, 19.983333333333334)], 2: [('Hãy cắt dọc [bãi cỏ]\nvà lùi thời gian.', 0.0, 2.48), ('Bên dưới lớp đất là [đá vôi],', 2.48, 4.3), ('trong đá có sẵn\nnhững [khe nứt] nhỏ.', 4.3, 6.82), ('[Nước mưa] đi qua không khí', 6.82, 8.52), ('rồi thấm vào đất, nơi rễ cây', 8.52, 10.46), ('và sinh vật trong đất\ngiải phóng [carbon dioxide].', 10.46, 13.54), ('Một phần khí\n[hòa tan] trong nước,', 13.54, 15.6), ('tạo thành [dung dịch]\ncó tính acid yếu.', 15.6, 18.21), ('Đặt thêm một ống kính\ntí hon ngay ở đáy lớp đất,', 18.21, 21.74), ('bạn sẽ thấy mỗi lần mưa\nlại có những giọt nước mới', 21.74, 24.64), ('đi qua đúng lối cũ.', 24.64, 26.633333333333333)], 3: [('Dòng nước ấy\nlen vào khe đá.', 0.0, 2.36), ('Mỗi lần đi qua,', 2.36, 3.56), ('nó có thể mang theo\nmột lượng rất nhỏ', 3.56, 5.7), ('vật chất [hòa tan] từ đá vôi.', 5.7, 8.16), ('Điều đáng chú ý\nlà nước lại thích', 8.16, 10.12), ('đi theo những đường đã dễ đi.', 10.12, 11.72), ('Khe rộng thêm\ncho phép nước chảy', 11.72, 13.6), ('qua nhiều hơn,\nvà qua thời gian', 13.6, 15.6), ('một mạng lỗ rỗng', 15.6, 16.6), ('có thể phát triển\ndưới chân ta.', 16.6, 18.983333333333334)], 4: [('Nhưng nếu bên dưới\nđã có [khoảng trống],', 0.0, 1.74), ('vì sao [bãi cỏ] cứ nằm yên?', 1.74, 4.22), ('Hãy nhìn [lớp đất phủ].', 4.22, 5.78), ('Ở nơi đất có độ kết dính,', 5.78, 7.38), ('nó có thể tạm bắc thành', 7.38, 8.7), ('một cái vòm.', 8.7, 9.9), ('Các hạt đất ở mặt dưới\ndần rơi xuống lỗ trong đá', 9.9, 13.22), ('và bị nước mang đi,', 13.22, 14.5), ('khiến khoảng rỗng\nbò ngược lên phía mặt đất.', 14.5, 17.5)], 5: [('Có lúc [mái vòm]\ncòn lại quá mỏng', 0.0, 2.5), ('để chịu tải phía trên.', 2.5, 4.15), ('Một đợt mưa làm thay đổi\nlượng nước trong đất', 4.15, 6.96), ('hoặc sự thay đổi\ncủa mực [nước ngầm]', 6.96, 8.94), ('có thể góp phần\nđẩy hệ qua giới hạn.', 8.94, 12.04), ('Phần đất còn treo\nphía trên đổ xuống.', 12.04, 14.3), ('Đến đây người đứng\nngoài vườn mới', 14.3, 16.72), ('thấy mặt đất\nđột ngột [sụp xuống].', 16.72, 19.166666666666668)], 6: [('Đổi [lớp đất phủ]\nthành cát tơi,', 0.0, 1.76), ('vật liệu có thể', 1.76, 2.76), ('lọt xuống từ từ\nkhiến mặt đất võng dần', 2.76, 5.31), ('thay vì đột ngột\nthủng một lỗ lớn.', 5.31, 7.52), ('Và một hố\ntrên phố còn có thể', 7.52, 9.68), ('do đường ống hỏng\ncuốn trôi đất.', 9.68, 11.92), ('Hai bức ảnh đầu chỉ cho biết\nlúc bề mặt thay đổi.', 11.92, 15.7), ('Muốn truy nguyên nhân,', 15.7, 16.82), ('phải nhìn vào\ncả những lớp nằm', 16.82, 18.62), ('sâu bên dưới.', 18.62, 19.833333333333332)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 5.36, 'am': 'pop', 'muc': -41, 'ly_do': 'Nhấn khi chuyển sang Một đêm sau', 'lech_dinh': 0}, {'khung': 3, 't_hh': 8.16, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Đá vôi tan dần', 'lech_dinh': 0}, {'khung': 5, 't_hh': 14.7, 'am': 'glass_ping', 'muc': -45, 'ly_do': 'Nhấn khi chuyển sang ảnh tư liệu Winter Park', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))