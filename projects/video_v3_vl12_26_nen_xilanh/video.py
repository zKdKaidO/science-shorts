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
TEN='Ép từ vạch 40 xuống 20, sao áp suất vẫn chưa gấp đôi?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Chốt đỏ', khung1, length(1), False, False),
    (2, 'Kim vượt vạch', khung2, length(2), False, False),
    (3, 'Cuộc rượt đuổi', khung3, length(3), False, False),
    (4, 'Đèn sáng', khung4, length(4), False, False),
    (5, 'Đếm va chạm', khung5, length(5), False, False),
    (6, 'Nối dài', khung6, length(6), False, False),
    (7, 'Bên kia số không', khung7, length(7), False, False),
    (8, 'Đổi chốt', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['thể tích', 'áp suất', 'nhiệt độ', 'bốn mươi', 'hai mươi', 'gấp đôi', 'xilanh', 'pít tông', 'chốt đỏ', 'ống phụ', 'đồng hồ', 'cạnh bên', 'định luật Boyle', 'vạch xanh', 'nhiệt độ phòng', 'bốn mươi mililít', 'hai mươi hai mililít', 'nối thêm', 'áp kế', 'hai mililít', 'mười tám', 'mười bảy', 'bốn mililít', 'số không', 'bốn mươi bốn', 'hai mươi tư', 'một trăm tám mươi ba', 'nhiệt kế', 'hai trăm'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[['bốn mươi', 'hai mươi', 'Sẵn sàng chưa'], ['pít tông', 'Kim áp kế thì sao'], ['pít tông'], ['nhiệt độ', 'pít tông', 'Sáng rồi'], ['nhiệt độ', 'áp suất'], ['bốn mươi', 'hai mươi'], ['bốn mươi', 'hai mươi'], ['hai mươi']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 1, 't_hh': 1.79, 'am': 'click', 'muc': -32, 'ly_do': 'Chốt đỏ khớp với vạch trên thân ống'}, {'khung': 1, 't_hh': 19.37, 'am': 'thud', 'muc': -33, 'ly_do': 'Cần chạm chốt'}, {'khung': 2, 't_hh': 0.17, 'am': 'click', 'muc': -31, 'ly_do': 'Chốt giữ pít tông'}, {'khung': 3, 't_hh': 3.9, 'am': 'pop', 'muc': -34, 'ly_do': 'Bóng bật lại từ vợt'}, {'khung': 6, 't_hh': 3.93, 'am': 'click', 'muc': -33, 'ly_do': 'Ống nối vào áp kế'}, {'khung': 8, 't_hh': 7.54, 'am': 'click', 'muc': -32, 'ly_do': 'Gài chốt ở mốc mới'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
