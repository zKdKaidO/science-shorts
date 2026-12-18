from .captions import prepare
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Thứ gì thực sự quay turbine trong nhà máy điện hạt nhân?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Che nguồn nhiệt', khung1, 19.2, False, False),
    (2, 'Hai dòng nước', khung2, 24.933333333333334, 0.14, False),
    (3, 'Tách hạt nhân', khung3, 19.35, 0.14, False),
    (4, 'Nhiệt từ đâu', khung4, 21.8, 0.14, False),
    (5, 'Cánh quay', khung5, 19.05, 0.14, False),
    (6, 'Mở tấm che', khung6, 23.633333333333333, 0.14, True),
]
CUES = {}
KHUNG, CHIA_CUM, NHIP, TRANG_THAI = prepare(CANH)
CUE_AM = [{'khung': 1, 't_hh': 9.44, 'am': 'pop', 'muc': -37, 'lech_dinh': 0, 'ly_do': 'Cùng một đường hơi'}, {'khung': 3, 't_hh': 3.68, 'am': 'tick', 'muc': -36, 'lech_dinh': 0, 'ly_do': 'Một hạt nhân hấp thụ neutron'}, {'khung': 5, 't_hh': 5.24, 'am': 'glass_ping', 'muc': -40, 'lech_dinh': 0, 'ly_do': 'Từ trục quay đến dòng điện'}]
AM_THANH = dict(phien_ban=2, giong='ban_B', xuat_stem=True, nhac=dict(mood={1: 'kham_pha', 2: 'kham_pha', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
