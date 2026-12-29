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
TEN='Túi thủng một lỗ khổng lồ, sao vẫn nhấc được cả giỏ người?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Lỗ thủng trên đầu', khung1, length(1), False, False),
    (2, 'Miệng để hở', khung2, length(2), False, False),
    (3, 'Thêm lửa, bớt khí', khung3, length(3), False, False),
    (4, 'Hai ô cùng cỡ', khung4, length(4), False, False),
    (5, 'Sáu phần còn năm', khung5, length(5), False, False),
    (6, 'Ai nâng cả chiếc túi', khung6, length(6), False, False),
    (7, 'Quên cái giỏ', khung7, length(7), False, False),
    (8, 'Chưa rời được mặt đất', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['khinh khí cầu', 'không khí', 'khối lượng riêng', 'nhiệt độ', 'lực đẩy', 'thể tích', 'áp suất', 'miệng túi'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[['khinh khí cầu'], ['không khí', 'miệng túi'], ['miệng túi'], ['miệng túi', 'áp suất'], ['áp suất'], ['không khí', 'lực đẩy'], [], ['lực đẩy', 'Có khe sáng rồi']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 2, 't_hh': 2.64, 'am': 'swish', 'muc': -37, 'ly_do': 'Khí thoát khỏi bóng'}, {'khung': 3, 't_hh': 12.38, 'am': 'swish', 'muc': -37, 'ly_do': 'Một phần khí ra miệng túi'}, {'khung': 7, 't_hh': 10.34, 'am': 'click', 'muc': -35, 'ly_do': 'Đánh dấu phần tải của giỏ'}, {'khung': 8, 't_hh': 9.4, 'am': 'swish', 'muc': -37, 'ly_do': 'Hạ va li khỏi giỏ'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
