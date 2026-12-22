from pathlib import Path
from core.dan_chu_canh import short
from .captions import BEATS
from .scenes.scene_02 import scene

TEN = 'Từ con trai bám đá đến keo dán tủ bằng đậu nành'
CORE_MIN = (1,0,1)
KIEM_HINH = True
GRAIN = .002
TU_DONG_AM = False
CUES = {}
THEME = ["FFDB89","07142A"]
KHUNG = [short(k,Path(__file__).parent,b,THEME,scene) for k,b in BEATS.items()]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True, khoang_lang={4: (0, 0.174, '9e88f9d2508245263d7fca4fdea266d7c9aedb1471ea511e6fd8519a7696f950'), 5: (0, 0.32, '29b4cbf6958ab78834e6acbe80ec6f9556a660dbae6843916538dc7d9dc29475'), 8: (0, 0.54, '4fad1d5bbb039e6737265148eed3c732f0279cc95612fac49556c7bbbee8c647'), 10: (0, 0.31, '5be8fd9e97bb3b9e233edfa9eb4e76ef43f15cd2a478ebc9408e9d668b7dea83')},muc_lufs=-14.), xuat_stem=False,
    nhac=dict(mood="nhe_nhang",duck_db=-15),
    ambience=dict(loai="phong",muc_lufs=-40,duck_db=-6),
    sfx=dict(cue=[
        dict(khung=2,t_hh=2.2,am="swish",muc=-38,can="dau",ly_do="Tách lớp ván"),
        dict(khung=10,t_hh=BEATS[10][2],am="swoop",muc=-40,can="dau",ly_do="Mở mẫu sau thử ẩm"),
    ],duck_db=-4),
    master=dict(lufs=-13.3,tran_db=-2.4),khep_cuoi_s=.43)
