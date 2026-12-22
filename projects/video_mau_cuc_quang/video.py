from pathlib import Path
from core.dan_chu_canh import short
from .captions import BEATS
from .scenes.scene_02 import scene

TEN = 'Vì sao cùng một dải cực quang lại có nhiều màu?'
CORE_MIN = (1,0,1)
KIEM_HINH = True
GRAIN = .002
TU_DONG_AM = False
CUES = {}
THEME = ["79FFC8","07142A"]
KHUNG = [short(k,Path(__file__).parent,b,THEME,scene) for k,b in BEATS.items()]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True,muc_lufs=-14.), xuat_stem=False,
    nhac=dict(mood="khong_gian",duck_db=-15),
    ambience=dict(loai="khong_gian",muc_lufs=-40,duck_db=-6),
    sfx=dict(cue=[
        dict(khung=3,t_hh=BEATS[3][2],am="swoop",muc=-41,can="dau",ly_do="Chuyển góc nhìn cùng hạt"),
        dict(khung=5,t_hh=4,am="shimmer",muc=-41,can="dau",ly_do="Photon rời nguyên tử"),
    ],duck_db=-4),
    master=dict(lufs=-13.3,tran_db=-2.4),khep_cuoi_s=.43)
