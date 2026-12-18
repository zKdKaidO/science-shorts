from .captions import prepare
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Có thể đổi thẳng từ becquerel sang sievert không?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Một nhãn mẫu', khung1, 19.733333333333334, False, False),
    (2, 'Hoạt độ', khung2, 18.75, 0.14, False),
    (3, 'Năng lượng tới đâu', khung3, 20.416666666666668, 0.14, False),
    (4, 'Liều hấp thụ', khung4, 20.166666666666668, 0.14, False),
    (5, 'Trọng số', khung5, 21.716666666666665, 0.14, False),
    (6, 'Trở về nhãn', khung6, 21.433333333333334, 0.14, True),
]
CUES = {}
KHUNG, CHIA_CUM, NHIP, TRANG_THAI = prepare(CANH)
CUE_AM = [{'khung': 1, 't_hh': 4.1, 'am': 'pop', 'muc': -37, 'lech_dinh': 0, 'ly_do': 'Người bên cạnh nhận bao nhiêu?'}, {'khung': 2, 't_hh': 3.18, 'am': 'tick', 'muc': -36, 'lech_dinh': 0, 'ly_do': 'Một phân rã mỗi giây'}, {'khung': 5, 't_hh': 3.86, 'am': 'glass_ping', 'muc': -40, 'lech_dinh': 0, 'ly_do': 'Cùng liều hấp thụ'}]
AM_THANH = dict(phien_ban=2, giong='ban_B', xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
