from .captions import prepare
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Vì sao Mặt Trời sáng hàng tỉ năm mà không cần oxygen để cháy?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Cốc úp lên nến', khung1, 18.966666666666665, False, False),
    (2, 'Từ nến vào lõi', khung2, 19.0, 0.14, False),
    (3, 'Rào đẩy điện', khung3, 34.95, 0.14, False),
    (4, 'Nhiều chặng', khung4, 18.9, 0.14, False),
    (5, 'Sổ năng lượng', khung5, 17.1, 0.14, False),
    (6, 'Quang cầu', khung6, 18.483333333333334, 0.14, True),
]
CUES = {}
KHUNG, CHIA_CUM, NHIP, TRANG_THAI = prepare(CANH)
CUE_AM = [{'khung': 1, 't_hh': 7.08, 'am': 'glass_ping', 'muc': -40, 'lech_dinh': 0, 'ly_do': 'Điều gì duy trì ánh sáng?'}, {'khung': 4, 't_hh': 1.76, 'am': 'pop', 'muc': -39, 'lech_dinh': 0, 'ly_do': 'Tổng cộng dùng 4 proton'}]
AM_THANH = dict(phien_ban=2, giong='ban_B', xuat_stem=True, nhac=dict(mood={1: 'khong_gian', 2: 'khong_gian', 3: 'khong_gian', 4: 'khong_gian', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
