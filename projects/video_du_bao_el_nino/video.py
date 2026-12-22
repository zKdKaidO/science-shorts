from pathlib import Path
from core.dan_chu_canh import short
from .captions import BEATS
from .scenes.scene_02 import scene

TEN = 'Vì sao dự báo El Niño khó hơn khi đi qua mùa xuân?'
CORE_MIN = (1,0,1)
KIEM_HINH = True
GRAIN = .002
TU_DONG_AM = False
CUES = {}
THEME = ["71EEDC","07142A"]
KHUNG = [short(k,Path(__file__).parent,b,THEME,scene) for k,b in BEATS.items()]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True, khoang_lang={10: (7.32, 8.76, '3f7f2883f9ab970ec63bb6f55f058139a6b159854249f6c465c77ad356095a72')},muc_lufs=-14.), xuat_stem=False,
    nhac=None,
    ambience=None,
    sfx=dict(cue=[
        dict(khung=7,t_hh=0.1,am="mau:nhac.wav",muc=-29,can="dau",ly_do="Giai điệu nhỏ dần"),
        dict(khung=7,t_hh=0.1,am="mau:nen.wav",muc=-37,can="dau",ly_do="Nền âm minh họa giữ mức cố định"),
    ],duck_db=0),
    master=dict(lufs=-13.3,tran_db=-2.4),khep_cuoi_s=.43)
