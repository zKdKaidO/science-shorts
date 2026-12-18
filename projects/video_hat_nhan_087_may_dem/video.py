from .captions import prepare
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Lùi xa gấp đôi, số đếm bức xạ có giảm đúng 4 lần?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Hai dự đoán', khung1, 19.016666666666666, False, False),
    (2, 'Tách nền', khung2, 17.883333333333333, 0.14, False),
    (3, 'Hai mặt cầu', khung3, 22.75, 0.14, False),
    (4, 'Chia bốn', khung4, 20.466666666666665, 0.14, False),
    (5, 'Thêm lại nền', khung5, 18.3, 0.14, False),
    (6, 'Điều kiện đo', khung6, 21.95, 0.14, True),
]
CUES = {}
KHUNG, CHIA_CUM, NHIP, TRANG_THAI = prepare(CANH)
CUE_AM = [{'khung': 1, 't_hh': 3.58, 'am': 'pop', 'muc': -37, 'lech_dinh': 0, 'ly_do': 'Số đếm trung bình'}, {'khung': 3, 't_hh': 6.96, 'am': 'tick', 'muc': -36, 'lech_dinh': 0, 'ly_do': 'Mặt cầu quanh nguồn'}, {'khung': 5, 't_hh': 4.62, 'am': 'glass_ping', 'muc': -40, 'lech_dinh': 0, 'ly_do': 'Từng phút có thể khác nhau'}]
AM_THANH = dict(phien_ban=2, giong='ban_B', xuat_stem=True, nhac=dict(mood={1: 'kham_pha', 2: 'kham_pha', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
