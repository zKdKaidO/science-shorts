from pathlib import Path
from core.dan_chu_canh import short
from .captions import BEATS
from .scenes.scene_02 import scene

TEN = 'Một màng nhĩ, sao ta nghe được cả trống lẫn sáo?'
CORE_MIN = (1,0,1)
KIEM_HINH = True
GRAIN = .002
TU_DONG_AM = False
CUES = {}
THEME = ["FFBC72","070f22"]
KHUNG = [short(k,Path(__file__).parent,b,THEME,scene) for k,b in BEATS.items()]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True, khoang_lang={5: (0, 0.28, 'aa39f16e0366e94d331744f49f38a4d901e574c2b70bd04097f9fac0634173ae')},muc_lufs=-14.), xuat_stem=False,
    nhac=None,
    ambience=None,
    sfx=dict(cue=[
        dict(khung=1,t=1.59,am="mau:bass.wav",muc=-25,can="dau",ly_do="Trống trầm"),
        dict(khung=2,t=1.48,am="mau:c5.wav",muc=-25,can="dau",ly_do="Sáo ngang"),
        dict(khung=3,t=1.96,am="mau:bass.wav",muc=-25,can="dau",ly_do="Trống trầm"),
        dict(khung=3,t=1.96,am="mau:c5.wav",muc=-25,can="dau",ly_do="Sáo ngang"),
        dict(khung=12,t=16,am="mau:bass.wav",muc=-25,can="dau",ly_do="Trống trầm"),
        dict(khung=12,t=16,am="mau:c5.wav",muc=-25,can="dau",ly_do="Sáo ngang"),
        dict(khung=9,t=4.82,am="mau:cao.wav",muc=-32,can="dau",ly_do="Nghe âm đơn và định vị đỉnh rung"),
        dict(khung=9,t=14.54,am="mau:cao.wav",muc=-28,can="dau",ly_do="Nghe âm đơn và định vị đỉnh rung"),
        dict(khung=10,t=1.35,am="mau:tram.wav",muc=-32,can="dau",ly_do="Nghe âm đơn và định vị đỉnh rung"),
        dict(khung=10,t=6.8,am="mau:cao.wav",muc=-34,can="dau",ly_do="Nghe âm đơn và định vị đỉnh rung"),
        dict(khung=10,t=6.8,am="mau:tram.wav",muc=-34,can="dau",ly_do="Nghe âm đơn và định vị đỉnh rung"),
        dict(khung=10,t=13.05,am="mau:tram.wav",muc=-29,can="dau",ly_do="Nghe âm đơn và định vị đỉnh rung"),
        dict(khung=10,t=14.13,am="mau:cao.wav",muc=-30,can="dau",ly_do="Nghe âm đơn và định vị đỉnh rung"),
        dict(khung=10,t=14.13,am="mau:tram.wav",muc=-30,can="dau",ly_do="Nghe âm đơn và định vị đỉnh rung"),
    ],duck_db=0,toi_da_10s=6),
    master=dict(lufs=-13.3,tran_db=-2.4),khep_cuoi_s=.43)
