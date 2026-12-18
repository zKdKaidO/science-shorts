from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
TEN = 'Vì sao nam châm rơi chậm trong ống đồng?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Ống đồng im lặng', khung1, 19.95, False, False),
    (2, 'Nhìn vào trong ống', khung2, 16.283333333333335, 0.18, False),
    (3, 'Vòng phía dưới', khung3, 11.0, 0.18, False),
    (4, 'Cực cùng tên', khung4, 14.733333333333333, 0.18, False),
    (5, 'Vòng phía trên', khung5, 18.683333333333334, 0.18, False),
    (6, 'Năng lượng đi đâu', khung6, 19.7, 0.18, False),
    (7, 'Ống xẻ dọc', khung7, 21.316666666666666, 0.18, True),
]
CHIA_CUM = {1: [('Hai ống dài', 0, 0.61), ('bằng nhau được dựng đứng\ntrên bàn.', 0.61, 2.47), ('Một ống bằng nhựa,\nmột ống bằng đồng.', 2.47, 5.61), ('Cùng lúc,\nmình thả hai nam', 5.61, 7.55), ('châm giống nhau\nvào hai miệng ống.', 7.55, 9.63), ('Bên nhựa\nđã nghe tiếng chạm đáy.', 9.63, 11.73), ('Bên đồng\nvẫn im lặng.', 11.73, 13.59), ('Lạ ở chỗ\nnếu đem nam châm dí', 13.59, 15.75), ('vào thành\n[ống đồng],', 15.75, 16.69), ('bạn lại\nchẳng thấy nó dính', 16.69, 18.35), ('như trên\ncửa tủ lạnh.', 18.35, 19.95)], 2: [('Để xem\ncó phải nam châm mắc kẹt,', 0, 1.85), ('mình xoay góc nhìn\nvào bên trong ống.', 1.85, 4.71), ('Vẫn còn một khe\nhở quanh nó.', 4.71, 7.03), ('Ta thay thành ống\nđặc bằng hình vẽ', 7.03, 9.43), ('rất nhiều vòng dây\nđồng xếp sát nhau.', 9.43, 11.61), ('Bây giờ chỉ tập trung\nvào một vòng', 11.61, 13.69), ('nằm ngay bên dưới\nnam châm đang rơi.', 13.69, 16.283333333333335)], 3: [('Khi nam châm\nđến gần,', 0, 1.03), ('từ thông xuyên\nqua vòng thay đổi.', 1.03, 2.93), ('Vì đồng dẫn điện và\ncó đường vòng kín,', 2.93, 5.73), ('một [dòng điện cảm ứng]\nxuất hiện.', 5.73, 7.71), ('Dòng điện này\nlại tạo', 7.71, 9.39), ('ra [từ\ntrường riêng].', 9.39, 11.0)], 4: [('Ở phía trước nam châm\nđang tiến tới,', 0, 1.63), ('tác dụng\ntừ của vòng', 1.63, 3.25), ('có xu hướng\nđẩy nó ra,', 3.25, 4.83), ('làm chậm quá trình\nđến gần.', 4.83, 6.95), ('Tô đậm mặt vòng\nđang đối diện cực', 6.95, 8.87), ('của nam châm,\nbạn sẽ thấy nó', 8.87, 10.75), ('đang cư xử\nnhư một cực', 10.75, 12.19), ('từ [cùng tên]\nvới cực tiến tới.', 12.19, 14.733333333333333)], 5: [('Đến lúc nam châm\nđã đi qua,', 0, 1.41), ('cùng chiếc vòng\nấy bây giờ nằm', 1.41, 3.43), ('ở phía trên.', 3.43, 4.49), ('Từ thông qua vòng', 4.49, 5.59), ('đang biến đổi\ntheo chiều ngược lại.', 5.59, 7.45), ('Dòng cảm ứng\ncũng đảo chiều,', 7.45, 9.3), ('và vòng\ncó xu hướng kéo nam châm', 9.3, 11.09), ('đang rời\nxa trở lại.', 11.09, 13.09), ('Phía dưới [đẩy lên],\nphía trên kéo lên.', 13.09, 15.71), ('Cả hai cùng cản\nchuyển động rơi.', 15.71, 18.683333333333334)], 6: [('Đây là cách\nđịnh luật', 0, 0.93), ('Lenz xuất hiện ngay\ntrước mắt.', 0.93, 3.17), ('Nhưng phần thế năng', 3.17, 4.29), ('mà nam châm\nmất đi đâu?', 4.29, 6.35), ('Dòng điện chạy', 6.35, 7.33), ('trong đồng gặp điện trở,\nkhiến ống', 7.33, 9.35), ('nhận năng lượng dưới\ndạng [nội năng].', 9.35, 11.75), ('Với một lần\nrơi nhỏ,', 11.75, 13.11), ('độ tăng nhiệt\nđộ thường quá ít', 13.11, 15.05), ('để bạn cảm nhận\nbằng tay.', 15.05, 16.89), ('Chiếc đồng hồ\nlại nhận', 16.89, 18.27), ('ra tác dụng ngay.', 18.27, 19.7)], 7: [('Bây giờ\nhãy xem ống thứ ba.', 0, 1.43), ('Nó cũng bằng đồng,', 1.43, 2.71), ('kích thước gần\nnhư cũ,', 2.71, 4.19), ('chỉ thêm một\n[đường xẻ] chạy dọc', 4.19, 6.17), ('từ trên xuống.', 6.17, 7.27), ('Những đường vòng quanh\nống bị cắt ngang,', 7.27, 9.59), ('dòng điện phải tìm\ncác lối đi khác', 9.59, 11.37), ('và hiệu ứng hãm\ngiảm rõ rệt.', 11.37, 13.97), ('Vậy một vết\nxẻ rất mảnh', 13.97, 15.95), ('đã thay đổi [thời gian rơi]\ncủa vật,', 15.95, 17.93), ('dù gần\nnhư toàn bộ khối đồng', 17.93, 19.87), ('vẫn còn nguyên.', 19.87, 21.316666666666666)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 5.61, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Thả cùng lúc', 'lech_dinh': 0}, {'khung': 2, 't_hh': 7.03, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Chồng vòng dây', 'lech_dinh': 0}, {'khung': 4, 't_hh': 6.95, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Cực cùng tên', 'lech_dinh': 0}, {'khung': 5, 't_hh': 13.09, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Dưới đẩy, trên kéo', 'lech_dinh': 0}, {'khung': 6, 't_hh': 3.17, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Năng lượng đi đâu', 'lech_dinh': 0}, {'khung': 7, 't_hh': 7.27, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Vòng bị cắt', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang', 7: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
