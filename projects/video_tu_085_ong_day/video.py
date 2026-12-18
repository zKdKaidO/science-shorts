from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
TEN = 'Gấp đôi số vòng dây có chắc nam châm điện mạnh gấp đôi?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Hai trăm vòng, hai kết quả', khung1, 19.583333333333332, False, False),
    (2, 'Ống dây rỗng', khung2, 17.516666666666666, 0.18, False),
    (3, '20 cm và 40 cm', khung3, 13.45, 0.18, False),
    (4, 'Ô cửa một centimét', khung4, 14.366666666666667, 0.18, False),
    (5, 'Vòng xa đóng góp ít', khung5, 20.366666666666667, 0.18, False),
    (6, 'Mười vòng mỗi centimét', khung6, 16.816666666666666, 0.18, False),
    (7, 'Điện trở tăng', khung7, 20.816666666666666, 0.18, True),
]
CHIA_CUM = {1: [('Một nhóm học sinh chế\ntạo nam châm điện.', 0, 2.15), ('Cuộn đầu tiên\ncó [một trăm vòng] dây.', 2.15, 4.55), ('Nhóm quyết\nđịnh quấn thêm', 4.55, 6.31), ('[một trăm vòng] nữa\nvà tin chắc', 6.31, 8.19), ('từ trường\nsẽ mạnh [gấp đôi].', 8.19, 10.29), ('Nhưng sau khi đo,', 10.29, 11.51), ('có nhóm được\ngần [gấp đôi],', 11.51, 13.23), ('có nhóm gần như\nchẳng thay đổi.', 13.23, 15.45), ('Cùng đếm đủ\n[hai trăm vòng],', 15.45, 17.17), ('các bạn đã làm khác nhau\nở đâu?', 17.17, 19.583333333333332)], 2: [('Để gỡ rối,\nmình tạm bỏ [lõi sắt]', 0, 2.31), ('và chỉ giữ một\nống dây dài,', 2.31, 4.02), ('rỗng bên trong.', 4.02, 5.39), ('[Đầu dò] cảm ứng\ntừ nằm đúng', 5.39, 7.31), ('giữa ống,\nhướng dọc theo trục.', 7.31, 9.77), ('Nguồn trong mô phỏng\ncho phép', 9.77, 11.21), ('giữ [cường độ dòng]\nđiện ổn định.', 11.21, 12.91), ('Bây giờ kéo camera\nra xa', 12.91, 14.93), ('để thấy cách\ncác vòng dây phân bố.', 14.93, 17.516666666666666)], 3: [('Ở lần đầu, [một trăm vòng]\nđược quấn đều', 0, 2.35), ('trên chiều dài\nhai mươi centimét.', 2.35, 4.31), ('Mỗi centimét\ncó [năm vòng].', 4.31, 6.19), ('Ta ghi số đo\nở giữa ống.', 6.19, 8.23), ('Lần thứ hai,\nmình quấn [hai trăm vòng]', 8.23, 10.79), ('nhưng trải dọc\ntới bốn mươi centimét.', 10.79, 13.45)], 4: [('Nhìn vào một đoạn\nmột centimét ở giữa,', 0, 2.03), ('vẫn chỉ\ncó [năm vòng] như cũ.', 2.03, 4.17), ('Thử lấy một\nkhung giấy', 4.17, 5.51), ('chỉ hở đúng\nmột centimét', 5.51, 7.15), ('rồi kéo dọc phần\ngiữa hai cuộn.', 7.15, 9.79), ('Nhìn qua ô cửa nhỏ ấy,\nbạn gần như', 9.79, 12.09), ('chẳng phân biệt\nđược hai cách quấn.', 12.09, 14.366666666666667)], 5: [('Với ống dây\nđủ dài so', 0, 1.23), ('với đường kính,\ntừ trường ở phần', 1.23, 3.17), ('giữa phụ thuộc rất\nmạnh vào [số vòng]', 3.17, 5.33), ('trên mỗi đơn\nvị chiều dài', 5.33, 6.81), ('và [cường độ dòng].', 6.81, 8.53), ('Những vòng tăng thêm\nnằm xa [đầu dò] hơn,', 8.53, 11.05), ('tác dụng của chúng\nở giữa nhỏ dần.', 11.05, 13.19), ('Bởi vậy kéo dài\nống đồng thời tăng', 13.19, 15.75), ('[số vòng]\ntheo cùng tỉ lệ có thể', 15.75, 17.75), ('chẳng làm số đo\nthay đổi bao nhiêu.', 17.75, 20.366666666666667)], 6: [('Lần thứ ba,', 0, 0.49), ('mình đưa cả\n[hai trăm vòng] về nằm', 0.49, 2.43), ('trên hai mươi\ncentimét ban đầu.', 2.43, 4.403), ('Mỗi centimét giờ\ncó [mười vòng].', 4.403, 6.39), ('Nếu giữ đúng\ndòng điện cũ', 6.39, 7.91), ('và hình học gần\nvới mô hình lí tưởng,', 7.91, 9.89), ('cảm ứng từ ở', 9.89, 10.97), ('giữa mới tăng\ngần [gấp đôi].', 10.97, 12.87), ('Thử dịch [đầu dò]\nra gần miệng ống,', 12.87, 15.09), ('giá trị lại khác.', 15.09, 16.816666666666666)], 7: [('Còn một nguyên\nnhân dễ gặp', 0, 1.51), ('khi làm thật.', 1.51, 2.17), ('Thêm dây thường làm\ntăng [điện trở].', 2.17, 4.99), ('Nếu vẫn dùng\nmột nguồn điện', 4.99, 6.47), ('áp cố định,\ndòng có thể giảm', 6.47, 8.33), ('và bù mất một phần\nlợi ích vừa có.', 8.33, 10.77), ('Lần sau so hai\nnam châm điện,', 10.77, 12.83), ('ngoài câu hỏi\nquấn mấy vòng,', 12.83, 14.55), ('bạn hãy xin\nthêm cây thước,', 14.55, 16.29), ('số chỉ [ampe kế]\nvà vị trí người', 16.29, 19.01), ('ta đã đặt [đầu dò].', 19.01, 20.816666666666666)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 10.29, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Hai kết quả', 'lech_dinh': 0}, {'khung': 2, 't_hh': 9.77, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Giữ dòng ổn định', 'lech_dinh': 0}, {'khung': 3, 't_hh': 8.23, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang 200 vòng trên 40 cm', 'lech_dinh': 0}, {'khung': 5, 't_hh': 13.19, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Số đo gần như cũ', 'lech_dinh': 0}, {'khung': 6, 't_hh': 12.87, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Gần miệng ống', 'lech_dinh': 0}, {'khung': 7, 't_hh': 10.77, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Hỏi thêm ba điều', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang', 7: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
