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
TEN='Nam châm không dính đồng, sao rơi mãi mới ra khỏi ống?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Chờ tiếng thứ hai', khung1, length(1), False, False),
    (2, 'Không hề dính', khung2, length(2), False, False),
    (3, 'Một chiếc nhẫn', khung3, length(3), False, False),
    (4, 'Đẩy từ dưới', khung4, length(4), False, False),
    (5, 'Qua được rồi chứ', khung5, length(5), False, False),
    (6, 'Vẫn lên trên', khung6, length(6), False, False),
    (7, 'Phanh rồi năng lượng đi đâu', khung7, length(7), False, False),
    (8, 'Đường đi bị cắt', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['nam châm', 'ống đồng', 'từ trường', 'vòng đồng', 'dòng điện', 'cảm ứng', 'lực đẩy', 'lực kéo', 'rơi tự do'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[['nam châm', 'ống đồng', 'Mắc kẹt rồi à'], ['nam châm', 'ống đồng'], ['từ trường', 'vòng đồng'], ['từ trường', 'dòng điện'], ['dòng điện', 'nam châm'], ['nam châm'], ['dòng điện'], ['dòng điện', 'ống đồng']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 1, 't_hh': 5.59, 'am': 'lib:nhan_manh/thud_falling_on_01', 'muc': -28, 'ly_do': 'Nam châm qua ống nhựa chạm gỗ'}, {'khung': 1, 't_hh': 9.99, 'am': 'lib:nhan_manh/thud_falling_on_01', 'muc': -28, 'ly_do': 'Nam châm qua ống đồng chạm gỗ'}, {'khung': 8, 't_hh': 14.63, 'am': 'lib:nhan_manh/thud_falling_on_01', 'muc': -28, 'ly_do': 'Tiếng ở cốc dưới ống nhựa'}, {'khung': 8, 't_hh': 15.03, 'am': 'lib:nhan_manh/thud_falling_on_01', 'muc': -28, 'ly_do': 'Tiếng ở cốc dưới ống có khe'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
