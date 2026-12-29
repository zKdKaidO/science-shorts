from pathlib import Path
from math import ceil
import wave
from tools import loi_doc
from core.chu_dong import bind,layout
from .captions import phu_de_theo_khung
from .nhac_chu import rows
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8
TEN='Quạt chỉ quay được một đoạn, hai nửa vòng đồng cứu nó thế nào?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Mẩu giấy không bay', khung1, length(1), False, False),
    (2, 'Hai bên vô lăng', khung2, length(2), False, False),
    (3, 'Kẹt ở đâu', khung3, length(3), False, False),
    (4, 'Vừa qua đỉnh', khung4, length(4), False, False),
    (5, 'Tới lượt bạn gạt', khung5, length(5), False, False),
    (6, 'Hai nửa ống đồng', khung6, length(6), False, False),
    (7, 'Đúng nhịp rồi', khung7, length(7), False, False),
    (8, 'Lắp lại cánh quạt', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['động cơ', 'cổ góp', 'chổi than', 'quạt điện', 'nam châm', 'dòng điện', 'đổi chiều', 'nửa vòng', 'khung dây'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[[], ['dòng điện', 'khung dây', 'Quay được rồi'], [], [], ['dòng điện', 'nửa vòng'], ['khung dây', 'nửa vòng'], ['dòng điện', 'nửa vòng'], ['động cơ']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 1, 't_hh': 4.32, 'am': 'click', 'muc': -33, 'ly_do': 'Đưa điện vào khung dây'}, {'khung': 5, 't_hh': 4.73, 'am': 'click', 'muc': -33, 'ly_do': 'Đảo tay lần đầu'}, {'khung': 5, 't_hh': 10.89, 'am': 'click', 'muc': -33, 'ly_do': 'Đảo khi cạnh ở dưới'}, {'khung': 5, 't_hh': 12.36, 'am': 'click', 'muc': -33, 'ly_do': 'Đảo khi cạnh lên trên'}, {'khung': 5, 't_hh': 12.86, 'am': 'click', 'muc': -33, 'ly_do': 'Lần cuối bằng tay'}, {'khung': 6, 't_hh': 13.38, 'am': 'click', 'muc': -33, 'ly_do': 'Ép hai chổi đồng vào trục'}, {'khung': 8, 't_hh': 11.46, 'am': 'swish', 'muc': -37, 'ly_do': 'Lắp cánh vào trục quay'}, {'khung': 8, 't_hh': 14.64, 'am': 'paper', 'muc': -37, 'ly_do': 'Gió thổi bay mẩu giấy'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
