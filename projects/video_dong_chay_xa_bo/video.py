"""Temporal layout and sound for Dải nước trông êm giữa hai hàng sóng có gì nguy hiểm?"""
from pathlib import Path
from core.dan_chu_canh import short
from .captions import BEATS
from .scenes.scene_02 import scene

TEN = "Dải nước trông êm giữa hai hàng sóng có gì nguy hiểm?"
CORE_MIN = (1,0,1)
GRAIN = .002
TU_DONG_AM = False
CUES = {}
THEME = ["FFCA65","072136"]
KHUNG = [short(k,Path(__file__).parent,v,THEME,scene) for k,v in BEATS.items()]
AM_THANH = dict(phien_ban=2, giong=dict(preset='ban_B',loc_click=True,muc_lufs=-14.), xuat_stem=False,
    nhac=dict(mood='nhe_nhang',duck_db=-15,lang=[dict(tu=dict(khung=1,t=0.),den=dict(ranh_gioi=2),db=-100)]),
    ambience=dict(loai='song_bien',muc_lufs=-34.5,duck_db=-6,fade_vao=.14),
    sfx=dict(cue=[
        dict(khung=3,t_hh=BEATS[3][2]+.02,am='swish',muc=-35,can='dau',ly_do="Lát cắt qua cồn cát"),
        dict(khung=8,t_hh=BEATS[8][2]+.02,am='swish',muc=-35,can='dau',ly_do="Qua cửa rãnh"),
        dict(khung=11,t_hh=BEATS[11][2]+.02,am='shimmer',muc=-35,can='dau',ly_do="Hỏi cứu hộ trước khi bơi")],duck_db=-3),
    master=dict(lufs=-13.3,tran_db=-2.4),khep_cuoi_s=.46)
