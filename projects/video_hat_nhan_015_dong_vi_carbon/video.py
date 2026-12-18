from .captions import prepare
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Thêm một neutron, carbon có còn là carbon?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Ba hộp kín', khung1, 16.516666666666666, False, False),
    (2, 'Đếm proton', khung2, 18.85, 0.14, False),
    (3, 'Hai ô cạnh nhau', khung3, 21.55, 0.14, False),
    (4, 'Giải mã hộp ba', khung4, 21.1, 0.14, False),
    (5, 'Bớt một electron', khung5, 18.233333333333334, 0.14, False),
    (6, 'Câu đố mới', khung6, 24.833333333333332, 0.14, True),
]
CUES = {}
KHUNG, CHIA_CUM, NHIP, TRANG_THAI = prepare(CANH)
CUE_AM = [{'khung': 1, 't_hh': 6.34, 'am': 'pop', 'muc': -37, 'lech_dinh': 0, 'ly_do': 'So ba số khối'}, {'khung': 2, 't_hh': 5.06, 'am': 'tick', 'muc': -36, 'lech_dinh': 0, 'ly_do': 'Đếm từng loại hạt'}, {'khung': 5, 't_hh': 4.66, 'am': 'glass_ping', 'muc': -40, 'lech_dinh': 0, 'ly_do': 'Điện tích đổi'}]
AM_THANH = dict(phien_ban=2, giong='ban_B', xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
