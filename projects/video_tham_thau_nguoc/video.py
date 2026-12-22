from pathlib import Path
from core.dan_chu_canh import short
from .captions import BEATS
from .scenes.scene_02 import scene

TEN = 'Muốn lấy nước ngọt từ biển, vì sao phải đẩy ngược dòng?'
CORE_MIN = (1,0,1)
KIEM_HINH = True
GRAIN = .002
TU_DONG_AM = False
CUES = {}
THEME = ["77F5F7","07142A"]
KHUNG = [short(k,Path(__file__).parent,b,THEME,scene) for k,b in BEATS.items()]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True, khoang_lang={4: (0, 0.32, 'ae35da9ff207b9c724d6975e4cc59c3ae52b49504c1aeb520e92436e4b7dd162'), 9: (0, 0.26, '5e9c0f535ddbb4035ace0e03c89f897051071d61703f313b595787b3c1bc4f5a')},muc_lufs=-14.), xuat_stem=False,
    nhac=dict(mood="nhe_nhang",duck_db=-15),
    ambience=dict(loai="phong",muc_lufs=-40,duck_db=-6),
    sfx=dict(cue=[
        dict(khung=7,t_hh=5.94,am="swish",muc=-39,can="dau",ly_do="Hạ tấm ép"),
    ],duck_db=-4),
    master=dict(lufs=-13.3,tran_db=-2.4),khep_cuoi_s=.43)
