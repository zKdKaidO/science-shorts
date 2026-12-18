from .captions import prepare
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Còn một phần tư carbon-14, mẩu gỗ này bao nhiêu tuổi?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Dưới nền nhà', khung1, 18.283333333333335, False, False),
    (2, 'Carbon đi vào cây', khung2, 18.833333333333332, 0.14, False),
    (3, 'Một vòng gỗ', khung3, 19.05, 0.14, False),
    (4, 'Hai lần chia đôi', khung4, 23.65, 0.14, False),
    (5, 'Hiệu chuẩn', khung5, 22.55, 0.14, False),
    (6, 'Tuổi gỗ và tuổi nhà', khung6, 21.533333333333335, 0.14, True),
]
CUES = {}
KHUNG, CHIA_CUM, NHIP, TRANG_THAI = prepare(CANH)
CUE_AM = [{'khung': 1, 't_hh': 3.8, 'am': 'pop', 'muc': -37, 'lech_dinh': 0, 'ly_do': 'Tỉ lệ carbon-14'}, {'khung': 3, 't_hh': 2.84, 'am': 'tick', 'muc': -36, 'lech_dinh': 0, 'ly_do': 'Ngừng trao đổi'}, {'khung': 5, 't_hh': 8.62, 'am': 'glass_ping', 'muc': -40, 'lech_dinh': 0, 'ly_do': 'Hiệu chuẩn bằng vòng cây'}]
AM_THANH = dict(phien_ban=2, giong='ban_B', xuat_stem=True, nhac=dict(mood={1: 'lich_su', 2: 'lich_su', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
