from .captions import prepare
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Máy PET ghép hai chớp sáng thành ảnh bằng cách nào?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Hai đèn lóe sáng', khung1, 19.266666666666666, False, False),
    (2, 'Chất đánh dấu', khung2, 20.166666666666668, 0.14, False),
    (3, 'Hủy cặp', khung3, 19.916666666666668, 0.14, False),
    (4, 'Nhận cặp', khung4, 17.55, 0.14, False),
    (5, 'Từ đường đến vùng', khung5, 28.083333333333332, 0.14, False),
    (6, 'Đọc ảnh', khung6, 16.1, 0.14, True),
]
CUES = {}
KHUNG, CHIA_CUM, NHIP, TRANG_THAI = prepare(CANH)
CUE_AM = [{'khung': 1, 't_hh': 5.86, 'am': 'pop', 'muc': -37, 'lech_dinh': 0, 'ly_do': 'Ở chính giữa?'}, {'khung': 3, 't_hh': 5.9, 'am': 'tick', 'muc': -36, 'lech_dinh': 0, 'ly_do': 'Hai điện tích trái dấu'}, {'khung': 5, 't_hh': 9.82, 'am': 'glass_ping', 'muc': -40, 'lech_dinh': 0, 'ly_do': 'So thời gian đến'}]
AM_THANH = dict(phien_ban=2, giong='ban_B', xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
