from .captions import prepare
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = '120 viên xúc xắc giúp ta hiểu chu kì bán rã thế nào?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Luật chơi', khung1, 18.566666666666666, False, False),
    (2, 'Số bị loại', khung2, 20.066666666666666, 0.14, False),
    (3, 'Bám đường cong', khung3, 22.716666666666665, 0.14, False),
    (4, 'Bán rã', khung4, 17.366666666666667, 0.14, False),
    (5, 'Viên vàng', khung5, 20.5, 0.14, False),
    (6, 'Chơi lại', khung6, 21.216666666666665, 0.14, True),
]
CUES = {}
KHUNG, CHIA_CUM, NHIP, TRANG_THAI = prepare(CANH)
CUE_AM = [{'khung': 1, 't_hh': 10.02, 'am': 'tick', 'muc': -34, 'lech_dinh': 0, 'ly_do': 'Ra mặt 6 là rời khay'}, {'khung': 2, 't_hh': 3.22, 'am': 'pop', 'muc': -37, 'lech_dinh': 0, 'ly_do': 'Chỉ còn khoảng 100 viên'}, {'khung': 5, 't_hh': 5.16, 'am': 'tick', 'muc': -35, 'lech_dinh': 0, 'ly_do': 'Có cần bù lại?'}]
AM_THANH = dict(phien_ban=2, giong='ban_B', xuat_stem=True, nhac=dict(mood={1: 'nhe_nhang', 2: 'nhe_nhang', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
