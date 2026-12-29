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
TEN='Quả bóng vừa lọt qua cái vòng, ai bơm nó căng lại?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Vừa khít', khung1, length(1), False, False),
    (2, 'Mất hơi rồi à', khung2, length(2), False, False),
    (3, 'Chẳng ai bơm cả', khung3, length(3), False, False),
    (4, 'Thay lớp cao su', khung4, length(4), False, False),
    (5, 'Ai đẩy vào', khung5, length(5), False, False),
    (6, 'Đi gấp đôi chứ', khung6, length(6), False, False),
    (7, 'Thiếu mất đoạn đầu', khung7, length(7), False, False),
    (8, 'Trả lại cái vòng', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['thể tích', 'áp suất', 'nhiệt độ', 'quả bóng', 'cái vòng', 'không khí', 'ngăn lạnh', 'phân tử', 'định luật Charles', 'vỏ cao su', 'trong phòng', 'đẩy nhau', 'ô hai mươi', 'bảy phần trăm', 'không tuyệt đối', 'hai mươi độ C', 'bốn mươi độ', 'sợi dây', 'cái nút', 'tủ lạnh', 'làm lạnh', 'ngăn mát', 'pít tông', 'không độ C', 'hai trăm chín mươi ba', 'ba trăm mười ba'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[['quả bóng', 'cái vòng'], ['quả bóng', 'cái vòng', 'Lọt rồi đấy'], [], ['không khí'], ['không khí', 'phân tử'], [], ['thể tích', 'nhiệt độ'], ['thể tích', 'quả bóng']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 1, 't_hh': 2.33, 'am': 'pop', 'muc': -37, 'ly_do': 'Bóng chạm vành'}, {'khung': 2, 't_hh': 5.88, 'am': 'swish', 'muc': -36, 'ly_do': 'Bóng lọt vòng'}, {'khung': 3, 't_hh': 1.27, 'am': 'pop', 'muc': -37, 'ly_do': 'Bóng lại vướng'}, {'khung': 4, 't_hh': 14.96, 'am': 'tick', 'muc': -37, 'ly_do': 'Sợi dây đỏ cố định'}, {'khung': 8, 't_hh': 15.13, 'am': 'swish', 'muc': -38, 'ly_do': 'Vành trượt rộng ra'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
