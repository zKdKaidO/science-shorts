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
TEN='Tiếng vỗ tay trên tàu vũ trụ về tới Trái Đất bằng đường nào?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Nghe thấy chưa', khung1, length(1), False, False),
    (2, 'Ra tới cửa', khung2, length(2), False, False),
    (3, 'Đi nhờ một nhịp khác', khung3, length(3), False, False),
    (4, 'Không cần không khí', khung4, length(4), False, False),
    (5, 'Hai mũi tên', khung5, length(5), False, False),
    (6, 'Cái gì đi xa', khung6, length(6), False, False),
    (7, 'Cách nhau bao xa', khung7, length(7), False, False),
    (8, 'Tiếng vỗ tay thứ hai', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['sóng điện từ', 'điện trường', 'từ trường', 'âm thanh', 'chân không', 'không khí', 'tàu vũ trụ', 'Trái Đất', 'tiếng vỗ tay'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[['tiếng vỗ tay', 'tàu vũ trụ', 'Nghe thấy chưa'], ['tiếng vỗ tay', 'không khí'], [], ['sóng điện từ', 'điện trường'], ['điện trường', 'từ trường'], ['Phải chạy rồi đấy'], ['chân không'], ['tiếng vỗ tay', 'điện trường']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 1, 't_hh': 6.13, 'am': 'mau:vo_tay.wav', 'muc': -28, 'ly_do': 'Hai găng chạm nhau'}, {'khung': 2, 't_hh': 0.57, 'am': 'mau:vo_tay.wav', 'muc': -28, 'ly_do': 'Nghe từ trong khoang'}, {'khung': 8, 't_hh': 6.6, 'am': 'click', 'muc': -33, 'ly_do': 'Ngắt đầu ra máy thu'}, {'khung': 8, 't_hh': 10.55, 'am': 'click', 'muc': -33, 'ly_do': 'Mở lại đầu ra'}, {'khung': 8, 't_hh': 14.83, 'am': 'mau:vo_tay.wav', 'muc': -28, 'ly_do': 'Loa tái tạo âm'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
