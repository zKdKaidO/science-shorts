from pathlib import Path
from core.dan_chu_canh import short
from .captions import BEATS
from .scenes.scene_02 import scene

TEN = 'Vì sao đá văng ra lại giúp DART đổi quỹ đạo tiểu hành tinh?'
CORE_MIN = (1,0,1)
KIEM_HINH = True
GRAIN = .002
TU_DONG_AM = False
CUES = {}
THEME = ["FFBE64","07142A"]
KHUNG = [short(k,Path(__file__).parent,b,THEME,scene) for k,b in BEATS.items()]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True,muc_lufs=-14.), xuat_stem=False,
    nhac=dict(mood="khong_gian",duck_db=-15),
    ambience=None,
    sfx=dict(cue=[
        dict(khung=8,t_hh=BEATS[8][2],am="swoop",muc=-37,can="dau",ly_do="Túi cát trượt khỏi xe"),
    ],duck_db=-4),
    master=dict(lufs=-13.3,tran_db=-2.4),khep_cuoi_s=.43)
