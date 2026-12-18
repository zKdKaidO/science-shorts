from pathlib import Path
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
TEN = 'Vì sao phía quay lưng với Mặt Trăng cũng có triều cao?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Nước dâng phía gần', khung1, 16.316666666666666, False, False),
    (2, 'Bỏ đi các lục địa', khung2, 16.35, 0.18, False),
    (3, 'Cùng hướng về Mặt Trăng', khung3, 17.083333333333332, 0.18, False),
    (4, 'Lấy tâm làm mốc', khung4, 34.46666666666667, 0.18, False),
    (5, 'Lực tạo triều', khung5, 16.45, 0.18, False),
    (6, 'Vịnh biển ngoài đời', khung6, 25.0, 0.18, True),
]
CHIA_CUM = {1: [('Nếu [Mặt Trăng] kéo nước biển', 0.0, 1.5), ('về phía nó,\nvùng biển ngay bên dưới', 1.5, 3.48), ('có [triều cao]\nnghe rất hợp lí.', 3.48, 5.58), ('Nhưng trong hình vẽ\nquen thuộc ở trường,', 5.58, 7.68), ('phía bên kia [Trái Đất]\ncũng có một chỗ phình ra.', 7.68, 11.5), ('Chẳng lẽ ở bên ấy,', 11.5, 12.94), ('lực hút của [Mặt Trăng]\nbỗng biến thành lực đẩy?', 12.94, 16.316666666666666)], 2: [('Muốn gỡ nút thắt này,\nhãy tạm bỏ hết các lục địa', 0.0, 2.72), ('và phủ lên Trái Đất\nmột lớp [đại dương] đều.', 2.72, 6.14), ('Đánh dấu ba điểm', 6.14, 7.48), ('nằm trên một đường thẳng\nhướng về [Mặt Trăng].', 7.48, 9.94), ('[Chấm xanh] ở\nmặt biển gần nhất,', 9.94, 12.0), ('[chấm trắng] tại\ntâm Trái Đất', 12.0, 13.7), ('và [chấm cam]\nở mặt biển xa nhất.', 13.7, 16.35)], 3: [('Bây giờ bật ba [mũi tên]', 0.0, 1.26), ('thể hiện gia tốc\ndo [Mặt Trăng] gây ra.', 1.26, 3.86), ('Cả ba đều chỉ về một phía.', 3.86, 5.94), ('Nhưng vì khoảng cách\nkhác nhau, [mũi tên] xanh', 5.94, 8.7), ('dài nhất, [mũi tên] trắng\nngắn hơn một chút,', 8.7, 11.14), ('còn [mũi tên] cam ngắn nhất.', 11.14, 13.4), ('Hãy nhớ thật kĩ chi tiết này\ntrước khi đổi góc máy.', 13.4, 17.083333333333332)], 4: [('Camera của chúng ta sẽ\nđi cùng tâm [Trái Đất].', 0.0, 2.36), ('Để biết mỗi điểm\nchuyển động ra sao', 2.36, 4.48), ('so với camera,\nmình lấy [gia tốc]', 4.48, 6.7), ('ở từng điểm trừ đi gia tốc\nở tâm [Trái Đất].', 6.7, 9.5), ('[Chấm xanh] còn dư', 9.5, 10.74), ('một đoạn hướng\nvề [Mặt Trăng].', 10.74, 12.62), ('Ở tâm, kết quả [bằng không].', 12.62, 15.06), ('[Chấm cam] lại\nthiếu một đoạn.', 15.06, 17.36), ('Trên màn hình,', 17.36, 18.38), ('[mũi tên] còn lại\ncủa nó giờ hướng ra xa.', 18.38, 21.64), ('Nếu thấy khó hình dung,', 21.64, 23.1), ('hãy nhớ cảm giác\nngồi trên xe đang tăng tốc,', 23.1, 25.84), ('nhìn chiếc xe bên cạnh\nlùi dần trong cửa kính.', 25.84, 29.04), ('Cả hai vẫn\nđang chạy về phía trước,', 29.04, 31.38), ('chỉ có chiếc xe của bạn\ntăng tốc nhanh hơn.', 31.38, 34.46666666666667)], 5: [('Đó là tác dụng tạo triều', 0.0, 1.32), ('của sự chênh lệch\n[lực hấp dẫn]', 1.32, 3.2), ('trên một vật thể\nkích thước lớn.', 3.2, 5.78), ('Ở hai bên sườn,\ntác dụng tương đối', 5.78, 8.22), ('còn hướng nước\nvề các vùng phình.', 8.22, 10.36), ('Cả lớp [đại dương]\nlí tưởng có xu hướng', 10.36, 12.9), ('bị kéo dài theo đường nối\nTrái Đất với [Mặt Trăng].', 12.9, 16.45)], 6: [('Ra đến cảng cá thật,', 0.0, 0.96), ('bạn sẽ gặp một\ncâu chuyện phức tạp hơn.', 0.96, 3.36), ('Mặt Trời cũng tạo triều.', 3.36, 5.493), ('Độ sâu, hình dạng vịnh', 5.493, 7.74), ('và chuyển động quay\ncủa [Trái Đất]', 7.74, 9.48), ('đều ảnh hưởng tới\ncách nước dao động.', 9.48, 11.67), ('Có nơi hai lần\nnước lớn rất khác nhau,', 11.67, 14.38), ('có nơi nổi bật\nmột lần trong ngày.', 14.38, 16.88), ('Bức hình hai chỗ phình', 16.88, 18.44), ('giải thích được\nnguồn gốc của lực.', 18.44, 20.54), ('Muốn biết mấy giờ', 20.54, 21.58), ('tàu vào cảng, ta vẫn cần\n[bảng triều] địa phương.', 21.58, 25.0)]}
CUES = {}
CUM = phu_de_theo_khung(Path(__file__).parent,CANH,CHIA_CUM)
KHUNG = [(k,name,co_phu_de(fn,CUM[k]),D,fin,fout) for k,name,fn,D,fin,fout in CANH]
CUE_AM = [{'khung': 1, 't_hh': 5.58, 'am': 'pop', 'muc': -32, 'ly_do': 'Nhấn khi chuyển sang Còn phía bên kia?', 'lech_dinh': 0}, {'khung': 3, 't_hh': 5.94, 'am': 'tick', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Xa hơn, hút yếu hơn', 'lech_dinh': 0}, {'khung': 5, 't_hh': 8.22, 'am': 'glass_ping', 'muc': -34, 'ly_do': 'Nhấn khi chuyển sang Hai vùng nước dâng', 'lech_dinh': 0}]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))