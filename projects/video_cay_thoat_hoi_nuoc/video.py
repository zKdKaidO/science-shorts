from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
TEN = 'Nước đọng trong chiếc túi trùm cành cây từ đâu tới?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Một túi nhựa khô', khung1, 18.6, False, False),
    (2, 'Thử thêm túi rỗng', khung2, 20.416666666666668, 0.18, False),
    (3, 'Phóng lớn mặt lá', khung3, 26.85, 0.18, False),
    (4, 'Nước lỏng thành hơi', khung4, 17.333333333333332, 0.18, False),
    (5, 'Thành túi đủ mát', khung5, 18.75, 0.18, False),
    (6, 'Chiếc túi thay đổi điều gì?', khung6, 21.916666666666668, 0.18, True),
]
CHIA_CUM = {1: [('Một chiếc túi nhựa trong\nhoàn toàn khô', 0.0, 2.02), ('được trùm quanh [cành cây]\nvẫn còn gắn với thân.', 2.02, 5.22), ('Chỉ một lúc sau,', 5.22, 6.34), ('trên thành túi xuất hiện\nnhững hạt nước li ti.', 6.34, 8.96), ('Chúng lớn dần,', 8.96, 10.0), ('nhập vào nhau\nrồi chảy xuống đáy.', 10.0, 12.62), ('Trời chẳng mưa,', 12.62, 13.72), ('cũng không có ai\ncầm bình tưới.', 13.72, 15.98), ('Nước đã đi vào túi\ntừ ngả nào?', 15.98, 18.6)], 2: [('Có người đoán [hơi ẩm]\ntrong không khí', 0.0, 1.52), ('vốn đã bị nhốt sẵn\ntừ lúc buộc túi.', 1.52, 4.2), ('Để kiểm tra,', 4.2, 5.18), ('mình treo bên cạnh\nmột túi giống hệt,', 5.18, 7.36), ('chứa không khí\nmà không có cành lá.', 7.36, 10.22), ('Hai túi ở cùng\nchỗ sáng dịu,', 10.22, 12.14), ('lá khô từ đầu,', 12.14, 13.44), ('miệng túi cách xa đất ướt.', 13.44, 15.56), ('Chờ đủ lâu\ntrong điều kiện thích hợp,', 15.56, 17.48), ('túi có lá thường đọng\nnhiều nước hơn hẳn.', 17.48, 20.416666666666668)], 3: [('Chuyển sang góc nhìn\ntừ dưới một chiếc lá.', 0.0, 2.6), ('Xen giữa các [tế bào]\nbề mặt là những khe nhỏ', 2.6, 5.94), ('có thể mở và khép,\ngọi là [khí khổng].', 5.94, 8.7), ('Khi các khe mở,', 8.7, 9.94), ('khí [carbon dioxide]\ntừ ngoài có đường đi', 9.94, 12.5), ('vào bên trong lá,\nnơi cây cần nó', 12.5, 14.44), ('để tạo chất hữu cơ\nnhờ ánh sáng.', 14.44, 17.0), ('Hãy để ý hai [tế bào] có hình', 17.0, 18.96), ('hơi giống hạt đậu\nbao quanh khe.', 18.96, 21.04), ('Chúng thay đổi hình dạng,', 21.04, 22.64), ('điều chỉnh độ rộng\ncủa lối đi chung', 22.64, 24.62), ('giữa bên trong lá\nvà khí trời.', 24.62, 26.85)], 4: [('Cũng qua những khe ấy,', 0.0, 1.36), ('[hơi nước] có đường\nthoát ra ngoài.', 1.36, 3.58), ('Nước ở các bề mặt ẩm', 3.58, 5.08), ('bên trong lá [bay hơi] vào\nnhững khoảng chứa khí.', 5.08, 8.02), ('Khi bên ngoài khô hơn,\nhơi nước [khuếch tán] ra.', 8.02, 11.7), ('Bình thường gió\nđưa lượng hơi này đi mất', 11.7, 13.94), ('nên bạn có đứng sát tán cây\ncũng khó nhìn thấy.', 13.94, 17.333333333333332)], 5: [('Trong túi thì khác.', 0.0, 0.96), ('Hơi tích lại,\n[độ ẩm] tăng lên.', 0.96, 3.4), ('Ở chỗ thành túi đủ mát,\nmột phần hơi [ngưng tụ]', 3.4, 6.58), ('thành những giọt\nmà bạn nhìn thấy lúc đầu.', 6.58, 9.0), ('Nước lỏng bạn thấy\ntrên nhựa đã trải qua', 9.0, 11.48), ('một đoạn đường\ndưới dạng hơi vô hình.', 11.48, 13.96), ('Trước đó, phần lớn nước\nđược rễ lấy từ đất', 13.96, 16.74), ('và đưa lên qua [mạch gỗ].', 16.74, 18.75)], 6: [('Đừng lấy lượng nước\nhứng được trong vài phút', 0.0, 2.16), ('rồi nhân thẳng lên', 2.16, 3.56), ('để đoán cả ngày\ncây mất bao nhiêu.', 3.56, 6.12), ('Chính chiếc túi\nđã làm thay đổi', 6.12, 8.04), ('[độ ẩm], nhiệt độ\nvà luồng gió quanh lá.', 8.04, 11.18), ('Mình tháo túi ra\nkhi quan sát xong.', 11.18, 13.28), ('Chỉ cần nhìn vài giọt nhỏ', 13.28, 14.92), ('cũng đủ thấy\ngiữa luống đất dưới chân', 14.92, 17.32), ('và đám mây trên đầu\ncó một con đường', 17.32, 19.78), ('chạy xuyên qua\ncả thân cây.', 19.78, 21.916666666666668)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 8.96, 'am': 'pop', 'muc': -39, 'ly_do': 'Nhấn khi chuyển sang Nước từ đâu vào túi?', 'lech_dinh': 0}, {'khung': 3, 't_hh': 14.44, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Khí khổng mở ra', 'lech_dinh': 0}, {'khung': 5, 't_hh': 9.0, 'am': 'glass_ping', 'muc': -47, 'ly_do': 'Nhấn khi chuyển sang Theo dòng nước từ rễ', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'nhe_nhang', 4: 'nhe_nhang', 5: 'nhe_nhang', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))