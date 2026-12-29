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
TEN='Giọt nước nóng nhất nhà máy điện hạt nhân có đi qua tua bin?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Đặt cược một giọt', khung1, length(1), False, False),
    (2, 'Đường vòng', khung2, length(2), False, False),
    (3, 'Cắt đôi khúc cua', khung3, length(3), False, False),
    (4, 'Bên nóng vẫn lỏng', khung4, length(4), False, False),
    (5, 'Lấy nhiệt ở đâu', khung5, length(5), False, False),
    (6, 'Chuyền tay nhau', khung6, length(6), False, False),
    (7, 'Đón nó về', khung7, length(7), False, False),
    (8, 'Hai nhà máy', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['nhà máy', 'điện hạt nhân', 'tua bin', 'hơi nước', 'nhiệt độ', 'áp suất', 'giọt nước', 'máy phát', 'lò phản ứng', 'vòng kín'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[['điện hạt nhân', 'giọt nước'], ['giọt nước', 'tua bin', 'Nước ở đâu ra thế'], ['giọt nước'], ['áp suất'], [], ['hơi nước', 'máy phát'], ['nhà máy'], ['giọt nước', 'máy phát']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 1, 't_hh': 0.68, 'am': 'click', 'muc': -35, 'ly_do': 'Đánh dấu giọt nước'}, {'khung': 2, 't_hh': 7.18, 'am': 'swish', 'muc': -37, 'ly_do': 'Đổi hướng ở đoạn cong'}, {'khung': 3, 't_hh': 5.74, 'am': 'click', 'muc': -35, 'ly_do': 'Chọn giọt ở vòng thứ hai'}, {'khung': 5, 't_hh': 4.64, 'am': 'click', 'muc': -35, 'ly_do': 'Hạt nhân tách thành hai mảnh'}, {'khung': 7, 't_hh': 13.3, 'am': 'swish', 'muc': -37, 'ly_do': 'Đẩy giấy che nguồn nhiệt'}, {'khung': 8, 't_hh': 8.84, 'am': 'swish', 'muc': -37, 'ly_do': 'Kéo giấy so sánh hai nhà máy'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
