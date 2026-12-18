from .captions import prepare
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Vì sao vài hạt bật ngược từ lá vàng lại làm lộ hạt nhân?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Bi bật ngược', khung1, 17.7, False, False),
    (2, 'Đếm chớp', khung2, 22.3, 0.14, False),
    (3, 'Dự đoán', khung3, 18.1, 0.14, False),
    (4, 'Tua chậm', khung4, 19.333333333333332, 0.14, False),
    (5, 'Lệch tâm', khung5, 18.716666666666665, 0.14, False),
    (6, 'Phần hiếm', khung6, 22.55, 0.14, True),
]
CUES = {}
KHUNG, CHIA_CUM, NHIP, TRANG_THAI = prepare(CANH)
CUE_AM = [{'khung': 1, 't_hh': 6.0, 'am': 'pop', 'muc': -37, 'lech_dinh': 0, 'ly_do': 'Vì sao lại quay đầu?'}, {'khung': 3, 't_hh': 7.02, 'am': 'tick', 'muc': -36, 'lech_dinh': 0, 'ly_do': 'Nhìn từ trên xuống'}, {'khung': 5, 't_hh': 2.16, 'am': 'glass_ping', 'muc': -40, 'lech_dinh': 0, 'ly_do': 'Xa tâm, lệch ít hơn'}]
AM_THANH = dict(phien_ban=2, giong='ban_B', xuat_stem=True, nhac=dict(mood={1: 'lich_su', 2: 'lich_su', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
