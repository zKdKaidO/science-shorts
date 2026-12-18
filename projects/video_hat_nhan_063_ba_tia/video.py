from .captions import prepare
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Alpha, beta và gamma qua điện trường, tia nào đi thẳng?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Đoán vệt', khung1, 19.316666666666666, False, False),
    (2, 'Đọc dấu', khung2, 19.25, 0.14, False),
    (3, 'Alpha', khung3, 22.733333333333334, 0.14, False),
    (4, 'Beta trừ', khung4, 22.983333333333334, 0.14, False),
    (5, 'Gamma', khung5, 17.1, 0.14, False),
    (6, 'Đảo dấu', khung6, 25.333333333333332, 0.14, True),
]
CUES = {}
KHUNG, CHIA_CUM, NHIP, TRANG_THAI = prepare(CANH)
CUE_AM = [{'khung': 1, 't_hh': 5.1, 'am': 'pop', 'muc': -37, 'lech_dinh': 0, 'ly_do': 'Bật điện trường'}, {'khung': 2, 't_hh': 6.52, 'am': 'tick', 'muc': -36, 'lech_dinh': 0, 'ly_do': 'Hạt dương'}, {'khung': 5, 't_hh': 2.0, 'am': 'glass_ping', 'muc': -40, 'lech_dinh': 0, 'ly_do': 'Từ mức cao xuống mức thấp'}]
AM_THANH = dict(phien_ban=2, giong='ban_B', xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
