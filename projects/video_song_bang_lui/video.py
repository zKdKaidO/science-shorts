from pathlib import Path
from core.dan_chu_canh import short
from .captions import BEATS
from .scenes.scene_02 import scene

TEN = 'Sông băng chảy xuống núi, sao mép băng lại lùi lên?'
CORE_MIN = (1,0,1)
KIEM_HINH = True
GRAIN = .002
TU_DONG_AM = False
CUES = {}
THEME = ["83EBFF","07142A"]
KHUNG = [short(k,Path(__file__).parent,b,THEME,scene) for k,b in BEATS.items()]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True,muc_lufs=-14.), xuat_stem=False,
    nhac=dict(mood="nhe_nhang",duck_db=-15),
    ambience=dict(loai="gio",muc_lufs=-40,duck_db=-6),
    sfx=dict(cue=[
        dict(khung=4,t_hh=0.56,am="swish",muc=-39,can="dau",ly_do="Trượt dải giấy"),
        dict(khung=8,t_hh=8.1,am="swoop",muc=-39,can="dau",ly_do="Khối băng trôi"),
    ],duck_db=-4),
    master=dict(lufs=-13.3,tran_db=-2.4),khep_cuoi_s=.43)
