from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8

TEN = 'Sao bút bấm nhớ được lần trước ngòi đang thò hay thụt?'
NAMES = ['Ấn ruột qua thân bút trong suốt', 'Lồng lò xo vào đầu ruột', 'Đặt cổ xoay có vấu vàng sau ruột', 'Cắt bậc cụt bên cạnh rãnh dài', 'Kê hai mặt răng xiên của nút và vòng', 'Theo vấu vừa qua khỏi vách dẫn', 'Bấm lần hai, theo vấu vào rãnh sâu', 'Đóng thân trong và viết rồi cài lên áo']
FUNCS = (khung1,khung2,khung3,khung4,khung5,khung6,khung7,khung8)
from .stage import ROOT as GOC, story, shots, cue, art, at
from tools import loi_doc
from tools.production_captions import make_rows, regroup, TERMS
from core.chu_dong import _times, layout, bind
import wave, math, re

KIEM_HINH = True
CORE_MIN = (1,0,1)
CHU_DE = NEN = None
TU_DONG_AM = False
CUES = {}
CHIA_CUM = {}
CANH, KHUNG = [], []
cards, GIU_CUM, DAN_CHU, CUM = {}, {}, {}, {}
marks = loi_doc.nhip_chu(GOC / "voice")
for k, text in story.items():
    with wave.open(str(GOC / f"voice/khung_{k:02}.wav"),"rb") as f:
        D = math.ceil((f.getnframes()/f.getframerate()+.35)*60 - 1e-9)/60
    words = marks[f"{k:02}"]
    keep = [x for x in TERMS + ["ruột bút","lò xo","vấu vàng","rãnh dài","bậc ngắn","mặt răng","ngón cái","áo trắng","cái vòng","mặt dốc"] if re.search(r"(?<!\w)"+x+r"(?!\w)",text,re.I)]
    emph = getattr(art,"ACCENTS",{}).get(k,[])
    anchors = ["tc" if k in (1,3,5,8) else "tl"]
    opts = dict(keep=keep, accents=emph, anchors=anchors)
    labels = make_rows(text, keep, emph, anchors, getattr(art,"INK","FFCC75"), onsets=_times(text,D,words))
    try:
        cards[k] = layout(text,labels,D,words,keep=keep)
    except ValueError:
        labels = regroup(text,dict(opts,typography=labels),words,D)
        cards[k] = layout(text,labels,D,words,keep=keep)
    GIU_CUM[k], DAN_CHU[k] = keep, labels
    CUM[k] = [(c.text,c.start,c.end) for c in cards[k]]
    CANH.append((k,NAMES[k-1],FUNCS[k-1],D,False,False))
    KHUNG.append((k,NAMES[k-1],bind(FUNCS[k-1],cards[k]),D,False,False))

def _sfx(k, phrase, am, muc, why, dt=0.):
    t = at(k, phrase)
    return [dict(khung=k, t_hh=round(t + dt, 2), am=am, muc=muc, ly_do=why)] if t is not None else []

CUE_AM = (_sfx(2, 'Bấm xuống, ruột đi tới', 'click', -27, 'Nút bấm chạm đáy')
          + _sfx(6, 'Tách', 'click', -24, 'Vấu thoát đầu vách')
          + _sfx(7, 'Vấu rời bậc', 'click', -26, 'Vấu qua đầu vách lần hai', .9))
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True),
                xuat_stem=True, nhac=None, ambience=None,
                sfx=dict(cue=CUE_AM,chuyen_khung=None,duck_db=-3),
                master=dict(lufs=-14.,tran_db=-2.6),khep_cuoi_s=.6)
