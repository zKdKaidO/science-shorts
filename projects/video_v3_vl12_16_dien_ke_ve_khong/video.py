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
TEN='Cùng một tấm ảnh nam châm, sao có tới ba đáp án?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Mẩu giấy che kim', khung1, length(1), False, False),
    (2, 'Quay lần đầu', khung2, length(2), False, False),
    (3, 'Quay lần thứ hai', khung3, length(3), False, False),
    (4, 'Bức thứ ba', khung4, length(4), False, False),
    (5, 'Hai tấm liền nhau', khung5, length(5), False, False),
    (6, 'Bấm giờ', khung6, length(6), False, False),
    (7, 'Nhanh gấp bốn', khung7, length(7), False, False),
    (8, 'Cho mình thêm một ảnh', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['nam châm', 'cuộn dây', 'dòng điện', 'kim điện kế', 'đứng yên', 'từ thông', 'thay đổi', 'tiến lại', 'tấm ảnh', 'đổi chiều'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[['nam châm', 'cuộn dây'], ['nam châm', 'cuộn dây'], ['nam châm', 'cuộn dây'], ['nam châm', 'đứng yên'], ['tiến lại'], ['từ thông', 'thay đổi'], ['nam châm', 'thay đổi', 'Vì sao nhỉ'], ['dòng điện', 'nam châm']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 2, 't_hh': 0.17, 'am': 'paper', 'muc': -37, 'ly_do': 'Nhấc tờ giấy che mặt điện kế'}, {'khung': 2, 't_hh': 14.28, 'am': 'click', 'muc': -33, 'ly_do': 'Lưu lần đi vào'}, {'khung': 3, 't_hh': 6.82, 'am': 'click', 'muc': -33, 'ly_do': 'Lưu lần trở ra'}, {'khung': 4, 't_hh': 8.17, 'am': 'click', 'muc': -33, 'ly_do': 'Lưu khi kim về giữa'}, {'khung': 7, 't_hh': 9.92, 'am': 'click', 'muc': -33, 'ly_do': 'Tách dây trên cọc'}, {'khung': 8, 't_hh': 1.98, 'am': 'click', 'muc': -33, 'ly_do': 'Đóng mạch trở lại'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
