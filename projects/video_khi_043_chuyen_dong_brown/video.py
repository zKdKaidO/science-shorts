from .captions import prepare
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6

TEN = 'Những chấm sáng nhảy múa dưới kính có phải phân tử khí?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
CANH = [
    (1, 'Chấm sáng trong buồng kính', khung1, 17.0866, False, False),
    (2, 'Vì sao hạt sáng?', khung2, 19.693, 0.16, False),
    (3, 'Theo dấu một hạt', khung3, 18.245, 0.16, False),
    (4, 'Có phải do gió?', khung4, 19.4034, 0.16, False),
    (5, 'Phóng to va chạm', khung5, 21.7202, 0.16, False),
    (6, 'Chuyển động Brown', khung6, 24.9059, 0.16, True),
]
CUES = {}
KHUNG, CHIA_CUM, NHIP, TRANG_THAI = prepare(CANH)

CUE_AM = [
    dict(khung=1, t_hh=NHIP[1][1][0], am='pop', muc=-38, lech_dinh=0, ly_do="Chuyển sang " + NHIP[1][1][2]),
    dict(khung=3, t_hh=NHIP[3][1][0], am='tick', muc=-37, lech_dinh=0, ly_do="Chuyển sang " + NHIP[3][1][2]),
    dict(khung=5, t_hh=NHIP[5][1][0], am='glass_ping', muc=-41, lech_dinh=0, ly_do="Chuyển sang " + NHIP[5][1][2]),
]
AM_THANH = dict(phien_ban=2, giong="ban_B", xuat_stem=True, nhac=dict(mood={1: 'bi_an', 2: 'bi_an', 3: 'kham_pha', 4: 'kham_pha', 5: 'kham_pha', 6: 'nhe_nhang'},duck_db=-13,muc_db=-2.5), ambience=None, master=dict(lufs=-14.,tran_db=-2.7), khep_cuoi_s=.65, sfx=dict(cue=CUE_AM,duck_db=-4))
