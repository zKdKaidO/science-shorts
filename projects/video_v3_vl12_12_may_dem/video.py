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
TEN='Máy đếm 420 tiếng, lùi xa gấp đôi sao vẫn còn tới 120?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Nhích thêm một vạch', khung1, length(1), False, False),
    (2, 'Cả hai cùng trượt', khung2, length(2), False, False),
    (3, 'Ai còn gõ', khung3, length(3), False, False),
    (4, 'Bóc phần xám', khung4, length(4), False, False),
    (5, 'Bốn ô vuông', khung5, length(5), False, False),
    (6, 'Ô nào là máy', khung6, length(6), False, False),
    (7, 'Trả lại tiếng tách', khung7, length(7), False, False),
    (8, 'Chấm tắt lần cuối', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['máy đếm', 'khoảng cách', 'gấp đôi', 'gấp bốn', 'số đếm', 'phông nền', 'bốn trăm', 'hai mươi', 'lùi xa'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[['khoảng cách', 'bốn trăm', 'Một nửa à'], ['hai mươi'], ['hai mươi'], ['bốn trăm', 'hai mươi'], ['khoảng cách', 'gấp đôi'], ['bốn trăm', 'Khớp chưa nhỉ'], ['hai mươi'], ['khoảng cách']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 1, 't_hh': 1.31, 'am': 'click', 'muc': -26, 'ly_do': 'Xung của máy đếm khi đèn lóe sáng'}, {'khung': 1, 't_hh': 2.64, 'am': 'swish', 'muc': -37, 'ly_do': 'Đẩy đầu đo ra xa'}, {'khung': 2, 't_hh': 15.97, 'am': 'click', 'muc': -21, 'ly_do': 'Xung của máy đếm khi đèn lóe sáng'}, {'khung': 3, 't_hh': 0.26, 'am': 'click', 'muc': -21, 'ly_do': 'Xung của máy đếm khi đèn lóe sáng'}, {'khung': 3, 't_hh': 1.31, 'am': 'click', 'muc': -21, 'ly_do': 'Xung của máy đếm khi đèn lóe sáng'}, {'khung': 4, 't_hh': 2.88, 'am': 'swish', 'muc': -37, 'ly_do': 'Tách phần phông nền'}, {'khung': 5, 't_hh': 8.36, 'am': 'swish', 'muc': -37, 'ly_do': 'Kéo dài chùm tia'}, {'khung': 7, 't_hh': 9.84, 'am': 'click', 'muc': -35, 'ly_do': 'Ghép phông vào kết quả'}, {'khung': 8, 't_hh': 18.61, 'am': 'click', 'muc': -21, 'ly_do': 'Xung của máy đếm khi đèn lóe sáng'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
