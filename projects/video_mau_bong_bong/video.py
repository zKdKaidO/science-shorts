from pathlib import Path
from core.dan_chu_canh import short
from .captions import BEATS
from .scenes.scene_02 import scene

TEN = 'Nước xà phòng trong veo, ai tô màu bong bóng?'
CORE_MIN = (1,0,1)
KIEM_HINH = True
GRAIN = .002
TU_DONG_AM = False
CUES = {}
THEME = ["FFA5CB","07142A"]
KHUNG = [short(k,Path(__file__).parent,b,THEME,scene) for k,b in BEATS.items()]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True,muc_lufs=-14.), xuat_stem=False,
    nhac=dict(mood="nhe_nhang",duck_db=-15),
    ambience=None,
    sfx=dict(cue=[
        dict(khung=10,t_hh=BEATS[10][2],am="swoop",muc=-40,can="dau",ly_do="Đổi hướng quan sát"),
    ],duck_db=-4),
    master=dict(lufs=-13.3,tran_db=-2.4),khep_cuoi_s=.43)
