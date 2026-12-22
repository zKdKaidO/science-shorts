from pathlib import Path
from core.dan_chu_canh import short
from .captions import BEATS
from .scenes.scene_02 import scene

TEN = 'Thấy xe Sao Hỏa sắp đâm vào đá, bấm phanh còn kịp không?'
CORE_MIN = (1,0,1)
KIEM_HINH = True
GRAIN = .002
TU_DONG_AM = False
CUES = {}
THEME = ["FFB878","081328"]
KHUNG = [short(k,Path(__file__).parent,b,THEME,scene) for k,b in BEATS.items()]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True,muc_lufs=-14.), xuat_stem=False,
    nhac=dict(mood="khong_gian",duck_db=-15),
    ambience=dict(loai="khong_gian",muc_lufs=-40,duck_db=-6),
    sfx=dict(cue=[
        dict(khung=3,t_hh=BEATS[3][2],am="swish",muc=-36,can="dau",ly_do="Ảnh rời Sao Hỏa"),
        dict(khung=8,t_hh=BEATS[8][2],am="swoop",muc=-36,can="dau",ly_do="Mở kế hoạch lái"),
        dict(khung=11,t_hh=BEATS[11][2],am="shimmer",muc=-36,can="dau",ly_do="Bản đồ độ cao"),
    ],duck_db=-4),
    master=dict(lufs=-13.3,tran_db=-2.4),khep_cuoi_s=.43)
