from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
TEN = 'Hydrogen có còn xanh khi dùng điện than?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Hai bình khí giống nhau', khung1, 19.216666666666665, False, False),
    (2, 'Tách nước bằng điện', khung2, 19.966666666666665, 0.18, False),
    (3, 'Nước nhường electron', khung3, 27.65, 0.18, False),
    (4, 'Cùng một máy điện phân', khung4, 19.483333333333334, 0.18, False),
    (5, 'Cùng lượng điện', khung5, 18.95, 0.18, False),
    (6, 'Điện đến vào giờ nào?', khung6, 21.85, 0.18, True),
]
CHIA_CUM = {1: [('Có hai bình [hydrogen]\nđặt cạnh nhau.', 0.0, 2.14), ('Một bình được\ngiới thiệu là xanh,', 2.14, 4.04), ('bình kia thì không.', 4.04, 5.48), ('Bạn mang hai mẫu\nkhí tinh khiết', 5.48, 7.32), ('vào phòng thí nghiệm,', 7.32, 8.44), ('đo khối lượng phân tử\nvà quan sát phổ.', 8.44, 11.38), ('Mọi dấu hiệu cơ bản\nđều giống nhau.', 11.38, 14.12), ('Vậy cái màu xanh', 14.12, 15.36), ('mà người ta sẵn lòng\ntrả thêm tiền để mua', 15.36, 18.04), ('nằm ở đâu?', 18.04, 19.216666666666665)], 2: [('Hãy theo đường ống\nvề chỗ sản xuất.', 0.0, 1.66), ('Ở một [nhà máy điện] phân,\nnước đi vào, dòng điện chạy', 1.66, 5.32), ('qua hệ thống,\nhai dòng khí ra riêng rẽ.', 5.32, 7.82), ('Nếu đếm phân tử\ntheo phản ứng tổng cộng,', 7.82, 10.36), ('cứ hai phân tử nước\nđược tách ra,', 10.36, 12.44), ('ta thu được\nhai phân tử [hydrogen]', 12.44, 14.36), ('và một phân tử [oxygen].', 14.36, 17.36), ('Carbon chẳng xuất hiện\ntrong phép tính này.', 17.36, 19.966666666666665)], 3: [('Nhìn vào loại máy\ncó [màng trao đổi proton].', 0.0, 2.28), ('Ở một phía của màng,', 2.28, 3.76), ('nước nhường [electron]\nvà tạo ra oxygen', 3.76, 6.3), ('cùng các hạt\nmang điện dương.', 6.3, 9.04), ('Những hạt này\nđi qua màng.', 9.04, 10.76), ('[Electron] đi theo\nđường mạch điện bên ngoài.', 10.76, 14.2), ('Khi chúng gặp nhau', 14.2, 15.28), ('ở phía bên kia, các phân tử\n[hydrogen] hình thành.', 15.28, 18.58), ('Màng còn giúp giữ\nhai dòng sản phẩm tách biệt.', 18.58, 21.34), ('Nhờ vậy ta có thể\nthu riêng [hydrogen]', 21.34, 23.52), ('để đưa tới nơi\ncần dùng làm nguyên liệu', 23.52, 26.08), ('hay nhiên liệu.', 26.08, 27.65)], 4: [('Bây giờ ta\nchỉ đổi [nguồn điện].', 0.0, 1.9), ('Ở cảnh thứ nhất,', 1.9, 2.94), ('máy nhận điện\ntừ một trang trại gió.', 2.94, 5.72), ('Ở cảnh thứ hai,', 5.72, 7.02), ('lượng điện đó được cung cấp\nchủ yếu bằng cách đốt than.', 7.02, 10.64), ('Đứng ngay sau máy,', 10.64, 11.78), ('bạn vẫn chỉ thấy những\nbọt khí giống hệt nhau.', 11.78, 14.94), ('Lùi máy quay\nvề phía [nhà máy điện],', 14.94, 16.94), ('bức tranh [phát thải]\nmới bắt đầu khác.', 16.94, 19.483333333333334)], 5: [('Thử một phép tính giả định.', 0.0, 1.2), ('Hai cơ sở dùng', 1.2, 2.42), ('lượng điện bằng nhau\ncho mỗi kilôgam [hydrogen].', 2.42, 5.44), ('Nếu mỗi kilowatt giờ', 5.44, 6.58), ('bên này gắn với\nlượng [khí nhà kính]', 6.58, 9.0), ('cao [gấp năm] lần bên kia,', 9.0, 10.54), ('phần [phát thải] do điện\ncũng cao gấp năm.', 10.54, 13.48), ('Sau đó còn phải tính\nkhâu xử lí nước,', 13.48, 15.66), ('nén khí, lưu trữ\nvà vận chuyển.', 15.66, 18.95)], 6: [('Nếu trong tương lai\nmột khu công nghiệp', 0.0, 2.06), ('muốn thay nguồn\n[hydrogen] đang dùng,', 2.06, 3.98), ('câu hỏi đáng tiền sẽ là\nđiện bổ sung đến từ đâu', 3.98, 7.1), ('vào đúng những\ngiờ máy chạy.', 7.1, 9.58), ('Một hợp đồng\nghi tổng điện [tái tạo]', 9.58, 11.68), ('cả năm chưa kể hết\nchuyện xảy ra từng giờ.', 11.68, 14.88), ('Hai bình khí nhìn giống nhau', 14.88, 16.68), ('đến tận cấp độ phân tử\nvẫn có thể mang theo', 16.68, 19.54), ('hai lịch sử\nsản xuất rất khác.', 19.54, 21.85)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 11.38, 'am': 'pop', 'muc': -44, 'ly_do': 'Nhấn khi chuyển sang Màu xanh ở đâu?', 'lech_dinh': 0}, {'khung': 3, 't_hh': 14.2, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Hai đường đi riêng', 'lech_dinh': 0}, {'khung': 5, 't_hh': 9.0, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Phần phát thải do điện', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))