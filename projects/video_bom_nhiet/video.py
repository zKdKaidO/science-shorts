from pathlib import Path
from core.dan_chu_canh import short
from .captions import BEATS
from .scenes.scene_02 import scene

TEN = 'Một phần điện, ba phần nhiệt. Hai phần kia từ đâu ra?'
CORE_MIN = (1,0,1)
KIEM_HINH = True
GRAIN = .002
TU_DONG_AM = False
CUES = {}
THEME = ["FFC655","07142A"]
KHUNG = [short(k,Path(__file__).parent,b,THEME,scene) for k,b in BEATS.items()]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True,muc_lufs=-14., khoang_lang={3:(2.475,2.718,'9cdab6cea8b89d0219588a6efc60be175d84cc9f3a77d653c2dceac1f0d61d1a')}), xuat_stem=False,
    nhac=dict(mood="nhe_nhang",duck_db=-15),
    ambience=dict(loai="phong",muc_lufs=-40,duck_db=-6),
    sfx=dict(cue=[
        dict(khung=7,t_hh=BEATS[7][2],am="swoop",muc=-36,can="dau",ly_do="Nén làm nóng hơi"),
        dict(khung=9,t_hh=BEATS[9][2],am="swish",muc=-41,can="dau",ly_do="Qua van tiết lưu"),
    ],duck_db=-4),
    master=dict(lufs=-13.3,tran_db=-2.4),khep_cuoi_s=.43)
