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
TEN='Đảo một công tắc thì hai dây đẩy nhau. Đảo cả hai thì sao?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Hai người cùng chơi', khung1, length(1), False, False),
    (2, 'Một lần gạt', khung2, length(2), False, False),
    (3, 'Bỏ bớt một dây', khung3, length(3), False, False),
    (4, 'Vị trí bên phải', khung4, length(4), False, False),
    (5, 'Tìm chiều lực', khung5, length(5), False, False),
    (6, 'Gạt từng cái', khung6, length(6), False, False),
    (7, 'Hai lần đổi chiều', khung7, length(7), False, False),
    (8, 'Còn một cách', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['công tắc', 'dòng điện', 'lực từ', 'từ trường', 'song song', 'hai dây', 'cùng chiều', 'ngược chiều', 'hút nhau', 'đẩy nhau'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[['dòng điện', 'công tắc', 'Nó đang hẹp lại'], ['hút nhau', 'đẩy nhau'], ['dòng điện', 'từ trường'], ['dòng điện', 'từ trường'], ['dòng điện'], ['dòng điện'], ['dòng điện', 'công tắc'], ['dòng điện', 'từ trường']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 1, 't_hh': 7.89, 'am': 'click', 'muc': -33, 'ly_do': 'Công tắc xanh'}, {'khung': 1, 't_hh': 11.02, 'am': 'click', 'muc': -33, 'ly_do': 'Công tắc đỏ'}, {'khung': 2, 't_hh': 0.57, 'am': 'click', 'muc': -33, 'ly_do': 'Đảo nút đỏ'}, {'khung': 3, 't_hh': 0.91, 'am': 'click', 'muc': -33, 'ly_do': 'Ngắt dòng dây phải'}, {'khung': 4, 't_hh': 11.61, 'am': 'click', 'muc': -33, 'ly_do': 'Bật dòng dây phải'}, {'khung': 6, 't_hh': 2.6, 'am': 'click', 'muc': -33, 'ly_do': 'Đảo dòng thứ nhất'}, {'khung': 6, 't_hh': 13.28, 'am': 'click', 'muc': -33, 'ly_do': 'Đảo dòng thứ hai'}, {'khung': 7, 't_hh': 12.08, 'am': 'click', 'muc': -33, 'ly_do': 'Đảo hai dòng cùng lúc'}, {'khung': 8, 't_hh': 15.82, 'am': 'click', 'muc': -33, 'ly_do': 'Đo lực sau khi thu khoảng cách'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
