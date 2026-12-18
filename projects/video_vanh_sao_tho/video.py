from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
TEN = 'Vì sao có lúc vành đai Sao Thổ gần như biến mất?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Qua kính Hubble', khung1, 16.666666666666668, False, False),
    (2, 'Nhìn từ phía trên', khung2, 18.966666666666665, 0.18, False),
    (3, 'Vô số mảnh băng', khung3, 16.666666666666668, 0.18, False),
    (4, 'Ai xoay chiếc đĩa?', khung4, 35.06666666666667, 0.18, False),
    (5, 'Đường ngắm đổi phía', khung5, 18.233333333333334, 0.18, False),
    (6, 'Hai điểm sáng', khung6, 19.75, 0.18, True),
]
CHIA_CUM = {1: [('Hai tấm ảnh này đều do\nkính thiên văn [Hubble] chụp,', 0.0, 2.584), ('chỉ cách nhau\nchưa đầy sáu tháng.', 2.584, 5.1), ('Trong tấm đầu,\nbạn nhận ra ngay [Sao Thổ].', 5.1, 8.36), ('Còn ở tấm sau,', 8.36, 9.5), ('phần vành rộng hai bên\ngần như biến mất.', 9.5, 11.76), ('Kính vẫn hoạt động tốt.', 11.76, 13.76), ('Vậy cả một [vành đai]\nkhổng lồ vừa đi đâu?', 13.76, 16.666666666666668)], 2: [('Mình đặt một chiếc đĩa tròn\ntrước ống kính.', 0.0, 2.52), ('Nhìn thẳng từ trên xuống,\nnó che gần hết màn hình.', 2.52, 5.64), ('Nghiêng dần, hình tròn\nbiến thành một hình bầu dục.', 5.64, 9.34), ('Đến lúc mép đĩa\nnằm ngang tầm mắt,', 9.34, 11.5), ('thứ duy nhất còn hiện ra\nlà một vạch cực mảnh.', 11.5, 15.08), ('Chiếc đĩa vẫn ở đó\nvà kích thước', 15.08, 17.34), ('chẳng thay đổi chút nào.', 17.34, 18.966666666666665)], 3: [('Vành [Sao Thổ] cũng gặp trò\nđánh lừa thị giác tương tự.', 0.0, 3.02), ('Nó gồm vô số\nmảnh vật chất,', 3.02, 5.04), ('chủ yếu là [băng nước],', 5.04, 6.44), ('bay quanh hành tinh\ntheo những [quỹ đạo] riêng.', 6.44, 9.4), ('Cả đám trải ra rất rộng\ntheo chiều ngang', 9.4, 11.84), ('nhưng phần vành chính\nlại mỏng đến khó tin', 11.84, 14.32), ('nếu so với bề rộng ấy.', 14.32, 16.666666666666668)], 4: [('Vấn đề là trong phòng,\nmình vừa xoay chiếc đĩa.', 0.0, 2.62), ('Ngoài vũ trụ,\nai xoay [vành đai]?', 2.62, 4.92), ('Hãy nhìn từ xa.', 4.92, 6.7), ('[Mặt phẳng vành] nghiêng', 6.7, 7.88), ('so với mặt phẳng\n[quỹ đạo] Sao Thổ.', 7.88, 10.14), ('Khi hành tinh\nđi quanh [Mặt Trời],', 10.14, 12.64), ('có lúc từ [Trái Đất]\nta thấy một mặt vành,', 12.64, 15.06), ('về sau lại nhìn thấy\nmặt bên kia.', 15.06, 17.82), ('Sao Thổ mất\ngần ba mươi năm [Trái Đất]', 17.82, 19.8), ('để đi hết một vòng\nquanh [Mặt Trời].', 19.8, 22.2), ('Cứ khoảng [mười lăm năm],', 22.2, 23.48), ('ta lại có dịp\nnhìn vành từ cạnh.', 23.48, 25.66), ('Bởi thế, để thu được', 25.66, 27.2), ('cả bộ ảnh\ncho thấy vành mở rộng', 27.2, 29.58), ('rồi khép lại,\nngười quan sát', 29.58, 31.68), ('có khi phải đợi\ntừ lúc đi học', 31.68, 33.28), ('tới khi đã đi làm.', 33.28, 35.06666666666667)], 5: [('Ở giữa hai lần ấy,\nđường ngắm của ta', 0.0, 2.3), ('đi ngang qua\n[mặt phẳng vành].', 2.3, 3.88), ('Diện tích hứng\nvào khung hình', 3.88, 6.02), ('co lại đến mức\nánh sáng từ vành', 6.02, 8.54), ('dễ chìm trong ánh sáng\ncủa hành tinh.', 8.54, 11.24), ('[Trái Đất] cũng\nđang di chuyển,', 11.24, 13.0), ('nên trong một đợt như thế\ncó thể có nhiều lần', 13.0, 16.04), ('đường ngắm cắt\nqua mặt phẳng này.', 16.04, 18.233333333333334)], 6: [('Thử nhìn kỹ tấm ảnh cuối.', 0.0, 1.64), ('Khi dải băng\nsáng lóa mờ đi,', 1.64, 3.66), ('vài chấm nhỏ sát hành tinh\nbỗng dễ nhận ra hơn.', 3.66, 7.0), ('Hai chấm sáng ấy', 7.0, 8.24), ('chính là hai [mặt trăng]\nbăng giá của Sao Thổ.', 8.24, 11.12), ('Với người săn ảnh,', 11.12, 12.4), ('cảnh [Sao Thổ] thiếu vành\ncó vẻ hơi hụt hẫng.', 12.4, 15.04), ('Với người đang tìm\nmột [mặt trăng] tí hon,', 15.04, 17.24), ('chính lúc ấy\nlại là cơ hội.', 17.24, 19.75)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 8.36, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Vành đai đâu rồi?', 'lech_dinh': 0}, {'khung': 3, 't_hh': 9.4, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Rộng nhưng rất mỏng', 'lech_dinh': 0}, {'khung': 5, 't_hh': 8.54, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Trái Đất cũng di chuyển', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'khong_gian', 2: 'khong_gian', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))