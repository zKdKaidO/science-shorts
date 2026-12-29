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
TEN='Dọn hết đồ, căn phòng vẫn còn gần 70 ký gì thế?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Chuyến cuối', khung1, length(1), False, False),
    (2, 'Đóng thùng', khung2, length(2), False, False),
    (3, 'Ba tầng không khí', khung3, length(3), False, False),
    (4, 'Lấy một ô thôi', khung4, length(4), False, False),
    (5, 'Đếm theo gói', khung5, length(5), False, False),
    (6, 'Một ô nặng bao nhiêu', khung6, length(6), False, False),
    (7, 'Ai thắng rồi', khung7, length(7), False, False),
    (8, 'Thấp đi một mét', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['thể tích', 'khối lượng', 'áp suất', 'không khí', 'phân tử', 'căn phòng', 'bảy mươi', 'mét khối', 'sáu mươi', 'bốn mươi', 'sáu mươi lăm ký', 'hai mươi chín gam', 'một trăm nghìn pascal', 'cửa sổ', 'ba trăm kelvin', 'cái ghế', 'ba lớp', 'cả phòng', 'một mét', 'ba mét', 'năm mét', 'bốn mét', 'một ô', 'một ký', 'bảy mươi ký', 'một mol', 'không khí khô', 'ô trống'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[['không khí', 'Tin được không'], ['căn phòng'], ['không khí'], ['áp suất', 'phân tử'], ['áp suất', 'phân tử'], ['không khí'], ['không khí', 'bảy mươi', 'Gần bảy mươi ký'], ['áp suất']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 1, 't_hh': 1.76, 'am': 'swish', 'muc': -37, 'ly_do': 'Khiêng ghế khỏi phòng'}, {'khung': 1, 't_hh': 8.01, 'am': 'tick', 'muc': -36, 'ly_do': 'Cân chốt số'}, {'khung': 2, 't_hh': 9.54, 'am': 'paper', 'muc': -37, 'ly_do': 'Gỡ các mặt thùng bìa'}, {'khung': 8, 't_hh': 8.05, 'am': 'swish', 'muc': -36, 'ly_do': 'Dỡ tầng khung trên cùng'}, {'khung': 8, 't_hh': 14.81, 'am': 'thud', 'muc': -36, 'ly_do': 'Đặt ghế xuống nền phòng'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
