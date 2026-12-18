from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
TEN = 'Kim la bàn chỉ về đâu khi bật công tắc?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Kim vừa quay đi', khung1, 16.633333333333333, False, False),
    (2, 'Thủ phạm phía trên', khung2, 16.733333333333334, 0.18, False),
    (3, 'Đổi chiều dòng điện', khung3, 14.1, 0.18, False),
    (4, 'Loại trừ rung tay', khung4, 16.916666666666668, 0.18, False),
    (5, 'Vòng la bàn quanh dây', khung5, 18.25, 0.18, False),
    (6, 'Quy tắc nắm tay phải', khung6, 19.483333333333334, 0.18, False),
    (7, 'Tổng hai từ trường', khung7, 18.683333333333334, 0.18, True),
]
CHIA_CUM = {1: [('Đặt một chiếc [la bàn]\nlên bàn gỗ', 0, 1.57), ('và xoay tờ\ngiấy bên dưới', 1.57, 3.31), ('cho chữ Bắc trùng\nvới [đầu kim].', 3.31, 5.53), ('Từ giờ đến cuối thí nghiệm,\ncả bàn,', 5.53, 7.93), ('tờ giấy lẫn chiếc\n[la bàn] đều đứng yên.', 7.93, 10.69), ('Mình chỉ cần bấm\nmột [công tắc]', 10.69, 12.43), ('ở đầu bàn bên kia.', 12.43, 13.91), ('Bạn nhìn thấy [đầu kim]\nvừa quay đi chứ?', 13.91, 16.633333333333333)], 2: [('Thủ phạm là đoạn\ndây đồng căng phía', 0, 1.79), ('trên [la bàn],\nchạy dọc', 1.79, 3.29), ('theo hướng ban đầu\ncủa kim.', 3.29, 5.37), ('Lúc [công tắc] mở,\nsợi dây', 5.37, 7.49), ('đã có mặt ở đó mà', 7.49, 8.65), ('chẳng gây\nra thay đổi rõ rệt.', 8.65, 10.77), ('Khi đóng mạch,\ntrong dây có [dòng điện].', 10.77, 13.37), ('Một [từ trường]\nxuất hiện', 13.37, 14.97), ('trong không\ngian quanh dây.', 14.97, 16.733333333333334)], 3: [('Thử đoán xem\nnếu đổi hai đầu nối', 0, 1.67), ('của nguồn điện\nmột chiều,', 1.67, 2.83), ('kim sẽ quay tiếp', 2.83, 4.21), ('theo hướng cũ\nhay quay ngược lại?', 4.21, 6.61), ('Mình ngắt điện,\nđợi kim trở về,', 6.61, 8.91), ('rồi mới đổi\n[chiều dòng điện].', 8.91, 11.27), ('Lần này đầu kim lệch\nsang phía [đối diện].', 11.27, 14.1)], 4: [('Như vậy ngay cả hướng\ncủa tác động', 0, 1.75), ('cũng phụ thuộc\nvào [chiều dòng điện].', 1.75, 4.33), ('Để loại trừ khả\nnăng tay bấm làm', 4.33, 6.23), ('rung bàn, mình\nthử lại một lần', 6.23, 8.25), ('với [công tắc]\nđã tách khỏi nguồn.', 8.25, 10.36), ('Tiếng tách vẫn vang\nlên rất rõ.', 10.36, 12.53), ('Còn [đầu kim] thì', 12.53, 14.19), ('vẫn nằm sát vạch mực\ntrên giấy như cũ.', 14.19, 16.916666666666668)], 5: [('Ta dựng đứng đoạn dây,\ncho nó xuyên', 0, 2.31), ('qua tâm một tấm\nbìa nằm ngang.', 2.31, 4.45), ('Trên bìa\ncó một vòng', 4.45, 5.79), ('những [la bàn]\ntí hon.', 5.79, 7.63), ('Nếu [từ trường]\ndo dây đủ mạnh so', 7.63, 9.85), ('với [từ trường] nền,\ncác kim gần', 9.85, 11.59), ('như nối đuôi\nnhau quanh dây.', 11.59, 13.33), ('Di chuyển một chiếc\nra xa hơn,', 13.33, 15.55), ('ảnh hưởng\ncủa [Trái Đất] dần lộ rõ.', 15.55, 18.25)], 6: [('Để nhớ chiều\ncủa vòng đó,', 0, 1.29), ('hãy tưởng tượng\n[tay phải] đang nắm dây.', 1.29, 4.47), ('Ngón cái duỗi', 4.47, 5.37), ('theo [chiều dòng điện]\nquy ước.', 5.37, 7.33), ('Các ngón\ncòn lại khum', 7.33, 8.63), ('theo chiều\n[đường sức từ].', 8.63, 10.87), ('Thử áp dụng ngay\ncho hai chiếc [la bàn]', 10.87, 12.99), ('ở hai phía [đối diện]\ncủa dây.', 12.99, 15.41), ('Cùng một [dòng điện]\nnhưng hướng trường', 15.41, 17.53), ('tại hai chỗ\nlại [ngược nhau].', 17.53, 19.483333333333334)], 7: [('Vậy tại sao\nở đầu video,', 0, 1.29), ('kim chỉ lệch một góc\nrồi dừng,', 1.29, 3.05), ('thay vì quay hẳn\nmột góc vuông?', 3.05, 5.61), ('[Trái Đất]\nvẫn ở đó.', 5.61, 7.11), ('Kim [la bàn] lựa\ntheo tổng tác dụng', 7.11, 9.25), ('của các [từ trường]\ntại chỗ.', 9.25, 11.35), ('Nếu bạn muốn biết\nriêng sợi dây đóng', 11.35, 13.21), ('góp bao nhiêu,\nchính [góc lệch] so', 13.21, 15.05), ('với vạch Bắc lúc đầu\nlại trở', 15.05, 16.79), ('thành một số\nđo hữu ích.', 16.79, 18.683333333333334)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 10.69, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Bấm công tắc', 'lech_dinh': 0}, {'khung': 2, 't_hh': 10.77, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Dòng điện tạo từ trường', 'lech_dinh': 0}, {'khung': 3, 't_hh': 6.61, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Đổi chiều dòng điện', 'lech_dinh': 0}, {'khung': 4, 't_hh': 4.33, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Loại trừ rung tay', 'lech_dinh': 0}, {'khung': 5, 't_hh': 13.33, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Ra xa dây', 'lech_dinh': 0}, {'khung': 6, 't_hh': 10.87, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Hai phía của dây', 'lech_dinh': 0}, {'khung': 7, 't_hh': 5.61, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Tổng hai từ trường', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang', 7: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
