from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
TEN = 'Hai người đứng cạnh nhau có nhìn cùng một cầu vồng?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Cùng nhìn về phía mưa', khung1, 18.4, False, False),
    (2, 'Theo một tia nắng', khung2, 28.35, 0.18, False),
    (3, 'Vì sao tách màu?', khung3, 19.75, 0.18, False),
    (4, 'Quanh trục đối Mặt Trời', khung4, 18.716666666666665, 0.18, False),
    (5, 'Nếu bước sang bên?', khung5, 21.183333333333334, 0.18, False),
    (6, 'Cung phụ đảo màu', khung6, 21.066666666666666, 0.18, True),
]
CHIA_CUM = {1: [('Bạn và một người bạn\nđứng sát vai nhau,', 0.0, 2.26), ('cùng nhìn lên\nmột chiếc [cầu vồng]', 2.26, 4.093), ('sau cơn mưa.', 4.093, 5.46), ('Cả hai cùng chỉ vào', 5.46, 6.94), ('một dải đỏ\ntrên mái nhà phía xa.', 6.94, 9.64), ('Nếu có thể\nđánh dấu từng [giọt mưa]', 9.64, 11.84), ('đang gửi [ánh sáng] đỏ\nđến mắt mình,', 11.84, 14.0), ('liệu hai người\ncó đánh dấu trúng', 14.0, 16.2), ('cùng một nhóm\n[giọt nước] không?', 16.2, 18.4)], 2: [('Trước hết, hãy quay lưng\nvề phía [Mặt Trời].', 0.0, 2.42), ('Ánh nắng từ sau vai', 2.42, 4.0), ('bạn chiếu vào\nmột [giọt nước] phía trước.', 4.0, 6.62), ('Lúc đi từ\nkhông khí vào nước,', 6.62, 8.52), ('[tia sáng] đổi hướng.', 8.52, 9.88), ('Một phần [ánh sáng]\nphản xạ ở mặt sau giọt,', 9.88, 12.62), ('rồi đổi hướng\nthêm lần nữa khi đi ra ngoài.', 12.62, 15.76), ('[Giọt nước] nhỏ\nvừa làm công việc', 15.76, 17.84), ('của cả gương\nlẫn [lăng kính].', 17.84, 19.66), ('Nếu bạn lần theo\nđường tia trên hình,', 19.66, 21.9), ('bạn sẽ thấy vì sao\nta phải nhìn về phía có mưa,', 21.9, 25.52), ('trong khi [Mặt Trời]\nlại ở sau lưng mình.', 25.52, 28.35)], 3: [('[Ánh sáng] trắng\ngồm nhiều màu,', 0.0, 1.36), ('và nước làm các màu\nđổi hướng hơi khác nhau.', 1.36, 4.74), ('Sau cả hành trình ấy,\ncó những góc', 4.74, 7.2), ('mà rất nhiều [tia sáng]\nđi ra gần nhau.', 7.2, 9.58), ('Với màu đỏ\ncủa [cầu vồng] chính,', 9.58, 11.8), ('hướng nhìn đến [giọt nước]', 11.8, 13.18), ('tạo một góc\nkhoảng [bốn mươi hai độ]', 13.18, 15.44), ('so với đường kéo dài', 15.44, 16.72), ('từ [Mặt Trời] qua đầu bạn\nvề phía trước.', 16.72, 19.75)], 4: [('Mình buộc một sợi dây\ntưởng tượng theo hướng ấy', 0.0, 2.4), ('rồi xoay quanh trục\nđi qua bóng đầu bạn.', 2.4, 5.38), ('Đầu dây vẽ thành vòng tròn.', 5.38, 7.24), ('Mỗi [giọt nước]\nnằm đúng hướng', 7.24, 9.06), ('đều có thể gửi\n[màu đỏ] về mắt.', 9.06, 11.32), ('Những giọt gửi [màu tím]', 11.32, 12.84), ('lại nằm ở góc\nnhỏ hơn một chút.', 12.84, 14.9), ('Vì vậy tím nằm phía trong,\nđỏ nằm phía ngoài.', 14.9, 18.716666666666665)], 5: [('Bây giờ bạn bước sang bên.', 0.0, 1.86), ('Trục của chiếc nón', 1.86, 3.06), ('tưởng tượng cũng\nđi cùng bạn.', 3.06, 5.24), ('Những giọt vừa đúng góc\nlúc nãy có thể', 5.24, 7.48), ('lệch khỏi vị trí cần thiết,\ntrong khi nhóm giọt khác', 7.48, 10.86), ('lại vừa khớp.', 10.86, 12.2), ('Hai người nhìn thấy hai cung', 12.2, 13.92), ('gần như chồng lên nhau\ntrên nền trời,', 13.92, 16.08), ('nhưng mỗi người\nnhận [ánh sáng]', 16.08, 18.36), ('từ một tập hợp giọt\ncó thể khác nhau.', 18.36, 21.183333333333334)], 6: [('Và nếu trên cao\ncòn một cung mờ thứ hai,', 0.0, 1.74), ('hãy nhìn thử thứ tự màu.', 1.74, 3.94), ('Ở đó, [ánh sáng]\nđã phản xạ hai lần', 3.94, 6.62), ('bên trong giọt\ntrước khi thoát ra,', 6.62, 8.34), ('khiến thứ tự bị đảo.', 8.34, 10.16), ('Bây giờ thử\ngiơ điện thoại lên', 10.16, 11.84), ('giữa hai bạn và bấm máy.', 11.84, 14.04), ('[Cầu vồng] trong ảnh\nthuộc về ai?', 14.04, 16.12), ('Nó được tạo ra\nbởi những [giọt nước]', 16.12, 17.98), ('gửi [ánh sáng]\ntới đúng vị trí ống kính.', 17.98, 21.066666666666666)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 9.64, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Có cùng giọt nước?', 'lech_dinh': 0}, {'khung': 3, 't_hh': 9.58, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Góc nhìn tới màu đỏ', 'lech_dinh': 0}, {'khung': 5, 't_hh': 12.2, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Hai vị trí, hai góc nhìn', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'nhe_nhang', 4: 'nhe_nhang', 5: 'nhe_nhang', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))