from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8

TEN = 'Cá hang mù tìm đúng chỗ có con mồi bằng cách nào?'
NAMES = ['Tắt đèn bể và làm rung đầu que', 'Dùng hai ô cá hang và cá mặt nước', 'Lần lượt đánh dấu lượt tiếp cận đầu rung', 'Lướt qua hàng điểm dọc đầu và thân', 'Cận khối thạch chụp lên các bó lông', 'Xoay núm tốc độ rung, giữ nguyên vị trí', 'Đặt cạnh hai kết quả khi đường bên hoạt động và bị giảm', 'Trả camera về đầu que, đổi thành con mồi vẫy']
FUNCS = (khung1,khung2,khung3,khung4,khung5,khung6,khung7,khung8)
from .stage import ROOT as GOC, story, shots, cue, art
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
    keep = [x for x in TERMS + ["Mặt Trăng","Trái Đất","Mặt Trời","sao Kim","sao Hỏa","chân ống","đường bên","sao biển","hồng hạc","chim cánh cụt","sợi mì"] if re.search(r"(?<!\w)"+x+r"(?!\w)",text,re.I)]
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

CUE_AM = [dict(khung=1,t_hh=cue[1],am='pop',muc=-32,ly_do='Tắt đèn bể và làm rung đầu que')] if cue[1] is not None else []
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B",loc_click=True),
                xuat_stem=True, nhac=None, ambience=None,
                sfx=dict(cue=getattr(art,"SFX",CUE_AM),chuyen_khung=None,duck_db=-3),
                master=dict(lufs=-14.,tran_db=-2.6),khep_cuoi_s=.6)
