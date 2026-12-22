from pathlib import Path
from core.dan_chu_canh import short
from .captions import BEATS
from .scenes.scene_02 import scene

TEN = 'Mực nước vẫn thế, sao con đường lại ngập sâu hơn?'
CORE_MIN = (1,0,1)
KIEM_HINH = True
GRAIN = .002
TU_DONG_AM = False
CUES = {}
THEME = ["FFD879","07142A"]
KHUNG = [short(k,Path(__file__).parent,b,THEME,scene) for k,b in BEATS.items()]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True,muc_lufs=-14.), xuat_stem=False,
    nhac=dict(mood="nhe_nhang",duck_db=-15),
    ambience=dict(loai="phong",muc_lufs=-40,duck_db=-6),
    sfx=dict(cue=[
        dict(khung=4,t_hh=BEATS[4][2],am="swoop",muc=-41,can="dau",ly_do="Bọt trồi lên"),
        dict(khung=8,t_hh=BEATS[8][2],am="swoop",muc=-39,can="dau",ly_do="Nén lớp đất"),
    ],duck_db=-4),
    master=dict(lufs=-13.3,tran_db=-2.4),khep_cuoi_s=.43)
