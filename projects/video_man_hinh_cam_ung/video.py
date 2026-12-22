from pathlib import Path
from core.dan_chu_canh import short
from .captions import BEATS
from .scenes.scene_02 import scene

TEN = 'Gõ bằng móng tay, sao điện thoại có lúc chẳng phản ứng?'
CORE_MIN = (1,0,1)
KIEM_HINH = True
GRAIN = .002
TU_DONG_AM = False
CUES = {}
THEME = ["FFDC74","07142A"]
KHUNG = [short(k,Path(__file__).parent,b,THEME,scene) for k,b in BEATS.items()]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True,muc_lufs=-14.), xuat_stem=False,
    nhac=dict(mood="nhe_nhang",duck_db=-15),
    ambience=dict(loai="phong",muc_lufs=-40,duck_db=-6),
    sfx=dict(cue=[
        dict(khung=1,t_hh=0.89,am="thud",muc=-30,can="dau",ly_do="Gõ bằng móng trong ví dụ"),
        dict(khung=3,t_hh=BEATS[3][2],am="swish",muc=-37,can="dau",ly_do="Nâng kính để lộ lớp điện cực"),
        dict(khung=9,t_hh=3.11,am="swoop",muc=-41,can="dau",ly_do="Tách hai điểm"),
        dict(khung=11,t_hh=8.05,am="thud",muc=-32,can="dau",ly_do="Lặp cú gõ lên kính trong mô hình"),
    ],duck_db=-4),
    master=dict(lufs=-13.3,tran_db=-2.4),khep_cuoi_s=.43)
