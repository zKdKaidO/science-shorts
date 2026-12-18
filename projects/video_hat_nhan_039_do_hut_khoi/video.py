from .captions import prepare
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Hạt nhân helium có đủ 4 hạt, vì sao cân lại nhẹ hơn?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Hai bàn cân', khung1, 21.516666666666666, False, False),
    (2, 'Tách hạt', khung2, 19.183333333333334, 0.14, False),
    (3, 'Viên bi và hõm', khung3, 20.116666666666667, 0.14, False),
    (4, 'Khoanh phần được cân', khung4, 16.716666666666665, 0.14, False),
    (5, 'Độ hụt khối', khung5, 23.616666666666667, 0.14, False),
    (6, 'Đọc tiêu đề cột', khung6, 20.333333333333332, 0.14, True),
]
CUES = {}
KHUNG, CHIA_CUM, NHIP, TRANG_THAI = prepare(CANH)
CUE_AM = [{'khung': 1, 't_hh': 7.66, 'am': 'pop', 'muc': -37, 'lech_dinh': 0, 'ly_do': 'Khi bốn hạt liên kết'}, {'khung': 3, 't_hh': 2.48, 'am': 'tick', 'muc': -36, 'lech_dinh': 0, 'ly_do': 'Đưa lên cao'}, {'khung': 5, 't_hh': 4.44, 'am': 'glass_ping', 'muc': -40, 'lech_dinh': 0, 'ly_do': 'Độ hụt khối'}]
AM_THANH = dict(phien_ban=2, giong='ban_B', xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
