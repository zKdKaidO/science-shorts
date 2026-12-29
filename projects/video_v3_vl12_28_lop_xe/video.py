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
TEN='Xe vừa chạy một vòng, ai bơm thêm hơi vào cả bốn lốp?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Tấm ảnh trước lúc đi', khung1, length(1), False, False),
    (2, 'Dấu phấn trắng', khung2, length(2), False, False),
    (3, 'Đi đâu mất một phần', khung3, length(3), False, False),
    (4, 'Hai cú đẩy', khung4, length(4), False, False),
    (5, 'Thêm một lần nữa', khung5, length(5), False, False),
    (6, 'Một vạch bị thiếu', khung6, length(6), False, False),
    (7, 'Cái cân đã trừ bì', khung7, length(7), False, False),
    (8, 'Ghép lại hai bức ảnh', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['áp suất', 'nhiệt độ', 'không khí', 'lốp xe', 'thể tích', 'phân tử', 'mặt đường', 'chạy xe', 'đồng hồ', 'lên cân', 'áp suất tuyệt đối', 'mười phần trăm', 'hai phẩy ba', 'hai phẩy hai', 'ba phẩy ba', 'một bar', 'hai bar', 'ba bar', 'cục tẩy', 'vòng tròn', 'vận tốc', 'tấm ảnh', 'ba trăm ba mươi', 'hơi nóng'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[['áp suất'], ['mặt đường'], ['không khí', 'lốp xe'], ['phân tử'], ['áp suất'], ['thể tích', 'áp suất', 'Hai phẩy ba cơ'], ['không khí'], ['nhiệt độ', 'thể tích']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 1, 't_hh': 0.6, 'am': 'click', 'muc': -33, 'ly_do': 'Chụp bảng số áp suất ban đầu'}, {'khung': 1, 't_hh': 9.87, 'am': 'click', 'muc': -33, 'ly_do': 'Chụp khi vừa dừng xe'}, {'khung': 2, 't_hh': 1.06, 'am': 'scribble', 'muc': -35, 'ly_do': 'Vẽ dấu phấn'}, {'khung': 7, 't_hh': 3.53, 'am': 'click', 'muc': -34, 'ly_do': 'Nhấn nút trừ bì'}, {'khung': 8, 't_hh': 14.21, 'am': 'click', 'muc': -34, 'ly_do': 'Chụp áp suất sau khi để nguội'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
