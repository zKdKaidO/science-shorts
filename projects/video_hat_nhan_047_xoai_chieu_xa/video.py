from .captions import prepare
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Xoài chiếu xạ có trở thành nguồn phóng xạ không?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Thùng xoài', khung1, 20.05, False, False),
    (2, 'Đường đi', khung2, 21.383333333333333, 0.14, False),
    (3, 'Ion hóa', khung3, 19.083333333333332, 0.14, False),
    (4, 'Vỏ và nhân', khung4, 19.383333333333333, 0.14, False),
    (5, 'So với X-quang', khung5, 20.483333333333334, 0.14, False),
    (6, 'Sau xử lí', khung6, 21.183333333333334, 0.14, True),
]
CUES = {}
KHUNG, CHIA_CUM, NHIP, TRANG_THAI = prepare(CANH)
CUE_AM = [{'khung': 1, 't_hh': 3.42, 'am': 'pop', 'muc': -37, 'lech_dinh': 0, 'ly_do': 'Xoài có mang theo tia?'}, {'khung': 2, 't_hh': 4.24, 'am': 'tick', 'muc': -36, 'lech_dinh': 0, 'ly_do': 'Hai vị trí tách biệt'}, {'khung': 5, 't_hh': 7.14, 'am': 'glass_ping', 'muc': -40, 'lech_dinh': 0, 'ly_do': 'Chùm tia dừng theo'}]
AM_THANH = dict(phien_ban=2, giong='ban_B', xuat_stem=True, nhac=dict(mood={1: 'nhe_nhang', 2: 'nhe_nhang', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-4.5), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
