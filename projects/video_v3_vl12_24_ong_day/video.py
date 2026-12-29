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
TEN='Quấn thêm cả trăm vòng dây, sao nam châm chẳng mạnh thêm bao nhiêu?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Một trăm vòng nữa', khung1, length(1), False, False),
    (2, 'Quấn nối dài', khung2, length(2), False, False),
    (3, 'Mất công rồi à', khung3, length(3), False, False),
    (4, 'Đếm qua ô cửa', khung4, length(4), False, False),
    (5, 'Xa thì sao', khung5, length(5), False, False),
    (6, 'Tìm chỗ trống', khung6, length(6), False, False),
    (7, 'Được rồi, khoan đã', khung7, length(7), False, False),
    (8, 'Xin thêm cây thước', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['vòng dây', 'nam châm', 'từ trường', 'điện trở', 'dòng điện', 'lõi sắt', 'một trăm', 'tăng gấp đôi', 'mạnh hơn'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[['từ trường', 'dòng điện', 'Mỏi tay chưa'], ['một trăm'], ['dòng điện'], ['vòng dây', 'một trăm'], ['tăng gấp đôi', 'từ trường'], [], ['dòng điện'], ['dòng điện', 'điện trở']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 2, 't_hh': 12.48, 'am': 'click', 'muc': -33, 'ly_do': 'Đo lại sau khi nối dài'}, {'khung': 3, 't_hh': 12.53, 'am': 'paper', 'muc': -37, 'ly_do': 'Đưa bìa đến cuộn dây'}, {'khung': 6, 't_hh': 11.91, 'am': 'paper', 'muc': -37, 'ly_do': 'Đặt bìa ở giữa cuộn'}, {'khung': 6, 't_hh': 16.57, 'am': 'click', 'muc': -33, 'ly_do': 'Đóng nguồn và đo lần nữa'}, {'khung': 7, 't_hh': 2.29, 'am': 'swish', 'muc': -37, 'ly_do': 'Dịch đầu dò từ giữa ra miệng ống'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
