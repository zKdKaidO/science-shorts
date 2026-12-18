from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
TEN = 'Nước mát có giặt sạch vết trứng trên áo?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Vết trứng trên áo', khung1, 19.0, False, False),
    (2, 'Bốn miếng vải giống nhau', khung2, 30.116666666666667, 0.18, False),
    (3, 'Giữa những sợi vải', khung3, 16.883333333333333, 0.18, False),
    (4, 'Enzyme cắt ở đâu?', khung4, 19.1, 0.18, False),
    (5, 'Thử thách của nước mát', khung5, 17.7, 0.18, False),
    (6, 'Đun nóng 10 lít nước', khung6, 20.816666666666666, 0.18, True),
]
CHIA_CUM = {1: [('Tưởng tượng bạn làm đổ', 0.0, 1.16), ('[lòng trắng trứng]\nlên hai chiếc áo.', 1.16, 2.88), ('Một chiếc được giặt\nbằng [nước ấm],', 2.88, 4.9), ('chiếc kia dùng [nước mát].', 4.9, 6.7), ('Nếu cả hai đều sạch\ngần như nhau,', 6.7, 9.04), ('bạn có thể kết luận\nrằng đun nước', 9.04, 11.38), ('chỉ tổ tốn điện không?', 11.38, 13.48), ('Khoan đã.', 13.48, 14.28), ('Trong mẻ [nước mát],\nmình đã bí mật thay', 14.28, 17.08), ('một thành phần\ncủa [bột giặt].', 17.08, 19.0)], 2: [('Muốn biết thành phần ấy\ngiúp được bao nhiêu,', 0.0, 2.02), ('hãy lấy bốn miếng vải\ntrắng cùng loại,', 2.02, 4.6), ('nhỏ lên mỗi miếng một lượng', 4.6, 6.36), ('[lòng trắng trứng]\nnhư nhau rồi để khô.', 6.36, 8.99), ('Hai miếng được giặt\nở cùng [nhiệt độ] thấp,', 8.99, 11.86), ('hai miếng ở [nhiệt độ] cao hơn.', 11.86, 14.84), ('Trong mỗi cặp,\ncó một miếng', 14.84, 16.5), ('dùng công thức\nđược bổ sung', 16.5, 17.94), ('một loại enzyme\nchuyên cắt [protein].', 17.94, 20.82), ('Sau khi giặt trong cùng\nkhoảng thời gian,', 20.82, 22.8), ('ta để khô rồi chụp lại\ndưới cùng ánh đèn.', 22.8, 26.1), ('Như vậy màu tối\ndo vải còn ướt', 26.1, 28.02), ('sẽ ít đánh lừa mắt mình hơn.', 28.02, 30.116666666666667)], 3: [('Bây giờ hãy chui\nvào khe giữa hai sợi vải.', 0.0, 2.54), ('Một phần [vết trứng]\nlà những phân tử dài', 2.54, 5.04), ('cuộn lại và bám vào sợi.', 5.04, 7.22), ('Các mắt xích trong chuỗi\nnối với nhau rất chắc.', 7.22, 10.36), ('Nếu chỉ nhúng\nvào [nước mát]', 10.36, 11.9), ('rồi chờ nước tự cắt\ncác liên kết này,', 11.9, 14.3), ('có lẽ bạn sẽ phải đợi rất lâu.', 14.3, 16.883333333333333)], 4: [('[Enzyme] có một vùng nhỏ', 0.0, 1.58), ('giữ được đoạn\n[phân tử] phù hợp', 1.58, 3.48), ('và giúp phản ứng cắt\ndiễn ra nhanh hơn.', 3.48, 6.42), ('Khi chuỗi dài vỡ\nthành những mảnh nhỏ,', 6.42, 8.68), ('nước và các chất giặt rửa', 8.68, 10.34), ('khác có thể cuốn\nchúng đi dễ hơn.', 10.34, 13.04), ('Sau mỗi lượt,', 13.04, 14.1), ('một [phân tử] enzyme\ncòn hoạt động', 14.1, 16.34), ('có thể tiếp tục\nxử lí một đoạn khác.', 16.34, 19.1)], 5: [('Cái khó của người làm', 0.0, 0.82), ('[bột giặt] là tìm được\nenzyme vẫn hoạt động tốt', 0.82, 3.38), ('trong [nước mát],\nchịu được môi trường', 3.38, 5.48), ('của sản phẩm\nvà còn hiệu quả', 5.48, 7.18), ('sau nhiều tháng\nnằm trên kệ.', 7.18, 9.62), ('Chuyển sang một vết dầu ăn,\nloại chuyên cắt [protein] này', 9.62, 12.74), ('có thể chẳng\ngiúp được bao nhiêu.', 12.74, 15.18), ('Dầu có cấu trúc\nhóa học khác hẳn.', 15.18, 17.7)], 6: [('Giờ quay lại chiếc máy giặt.', 0.0, 1.32), ('Muốn tăng [nhiệt độ]', 1.32, 2.6), ('[mười lít nước]\nthêm hai mươi độ,', 2.6, 4.4), ('riêng nước đã cần nhận\nhơn [800 000 J].', 4.4, 7.5), ('Nếu công thức mới\nlàm sạch tốt', 7.5, 9.46), ('ở [nhiệt độ] thấp hơn,', 9.46, 10.72), ('máy có thể bỏ qua\nmột phần công đoạn đun ấy.', 10.72, 14.1), ('Một phân tử nhỏ xíu\ntrong [bột giặt]', 14.1, 16.34), ('hóa ra có thể\nthay đổi cả con số', 16.34, 18.86), ('trên đồng hồ điện nhà mình.', 18.86, 20.816666666666666)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 9.04, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Bí mật nằm trong bột giặt', 'lech_dinh': 0}, {'khung': 3, 't_hh': 7.22, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Chuỗi protein bám chặt', 'lech_dinh': 0}, {'khung': 5, 't_hh': 9.62, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Nếu đổi sang vết dầu?', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))