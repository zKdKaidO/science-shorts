from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
TEN = 'Vì sao dao cắt vào củ hành mà mắt bạn lại cay?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Dao ở thớt, mắt lại cay', khung1, 16.816666666666666, False, False),
    (2, 'Bên trong lát hành', khung2, 19.166666666666668, 0.18, False),
    (3, 'Vết cắt phá màng', khung3, 15.75, 0.18, False),
    (4, 'Một enzyme khác', khung4, 25.233333333333334, 0.18, False),
    (5, 'Tín hiệu từ bề mặt mắt', khung5, 22.05, 0.18, False),
    (6, 'Hai hướng gió', khung6, 22.366666666666667, 0.18, True),
]
CHIA_CUM = {1: [('Bạn đứng cách thớt\ncả một cánh tay,', 0.0, 1.88), ('con dao rõ ràng\nchỉ chạm vào [củ hành].', 1.88, 4.76), ('Vậy mà nơi\nphản ứng dữ dội nhất', 4.76, 6.64), ('lại là đôi mắt.', 6.64, 8.18), ('Nếu cầm nguyên [củ hành]', 8.18, 9.54), ('chưa bóc và đưa\nđi ngang qua bếp,', 9.54, 11.46), ('thường chẳng có chuyện gì.', 11.46, 13.2), ('[Nhát cắt] đầu tiên', 13.2, 14.42), ('đã thay đổi thứ gì\nnhanh đến vậy?', 14.42, 16.816666666666666)], 2: [('Hãy phóng lớn một lát hành', 0.0, 1.38), ('cho tới khi\nnhững ô trong suốt', 1.38, 3.08), ('xếp cạnh nhau hiện ra.', 3.08, 5.0), ('Mỗi ô là một [tế bào].', 5.0, 7.26), ('Bên trong mô hành\ncó những [hợp chất]', 7.26, 9.34), ('chứa [lưu huỳnh]\nvà các enzyme', 9.34, 11.08), ('có thể biến đổi chúng.', 11.08, 12.78), ('Khi cấu trúc\n[tế bào] còn nguyên,', 12.78, 14.82), ('một phần các thành phần ấy', 14.82, 16.56), ('được giữ ở những\nkhu vực tách biệt.', 16.56, 19.166666666666668)], 3: [('Mỗi nhát dao xé rách\nvách và màng', 0.0, 1.927), ('của hàng loạt\n[tế bào] cùng lúc.', 1.927, 4.0), ('Dịch bên trong tràn ra,\nnhững chất trước đó', 4.0, 6.56), ('ít gặp nhau\ngiờ được trộn lại.', 6.56, 9.3), ('Một enzyme bắt đầu\nbiến đổi các [hợp chất]', 9.3, 11.7), ('chứa [lưu huỳnh], tạo ra\nnhững chất trung gian', 11.7, 14.1), ('tồn tại rất ngắn.', 14.1, 15.75)], 4: [('Từ đây có nhiều\ncon đường phản ứng.', 0.0, 2.0), ('Trên nhánh mà ta\nđang theo dõi,', 2.0, 3.96), ('một [enzyme] khác giúp tạo ra\nmột chất dễ bay hơi', 3.96, 7.48), ('có khả năng\nkích thích mắt.', 7.48, 9.36), ('Các [phân tử]\nrời khỏi mặt cắt ướt,', 9.36, 11.44), ('đi cùng luồng\nkhông khí trong bếp.', 11.44, 13.72), ('Vì vậy bạn đâu cần\nchạm tay dính hành', 13.72, 16.52), ('vào mắt mới thấy cay.', 16.52, 18.24), ('Vị trí mắt\ncòn cách [củ hành] khá xa,', 18.24, 20.7), ('nhưng khoảng trống\ngiữa hai nơi lại liên tục có', 20.7, 23.6), ('không khí chuyển động.', 23.6, 25.233333333333334)], 5: [('Ở mặt trước\ncủa mắt có những', 0.0, 1.26), ('đầu dây thần kinh\ncảm giác nhạy', 1.26, 3.073), ('với chất kích thích.', 3.073, 4.78), ('Khi tín hiệu được truyền đi,', 4.78, 6.4), ('một phản xạ khiến [tuyến lệ]\ntiết thêm nước mắt.', 6.4, 9.78), ('Lớp nước ấy\ngiúp pha loãng và cuốn bớt', 9.78, 12.28), ('chất gây kích thích\ntrên bề mặt.', 12.28, 14.22), ('Cảm giác đang buồn\nđến phát khóc', 14.22, 16.2), ('và chuyện vừa xảy ra\ntrên thớt đi tới', 16.2, 18.56), ('cùng một kết quả bằng\nnhững con đường khác nhau.', 18.56, 22.05)], 6: [('Thử theo dõi\nnhững mũi tên không khí', 0.0, 1.62), ('trong hai căn bếp.', 1.62, 3.12), ('Ở một bên,', 3.12, 4.133), ('[luồng khí] mang hơi hành\nđi khỏi chỗ người đứng.', 4.133, 7.18), ('Ở bên kia,', 7.18, 8.18), ('nó lại đưa hơi ấy\nthẳng lên mặt.', 8.18, 10.76), ('Cùng một [củ hành],\nhai người đứng hai bên bàn', 10.76, 13.8), ('có thể trải nghiệm\nrất khác nhau.', 13.8, 15.88), ('Thứ nối nhát dao trên thớt\nvới giọt [nước mắt] của bạn', 15.88, 18.9), ('chính là [luồng khí]\nmang những phân tử', 18.9, 21.18), ('vô hình ấy.', 21.18, 22.366666666666667)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 8.18, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Điều gì vừa thay đổi?', 'lech_dinh': 0}, {'khung': 3, 't_hh': 9.3, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Phản ứng đầu tiên', 'lech_dinh': 0}, {'khung': 5, 't_hh': 9.78, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Tuyến lệ tiết nước mắt', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))