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
from .scenes.scene_09 import khung9
TEN="Cùng một lon nước, sao chỗ 24 độ, chỗ 73 độ?"
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, "Tìm lon nước nóng", khung1, length(1), False, False),
    (2, "Vệt sáng bị xé mất một góc", khung2, length(2), False, False),
    (3, "Chênh gần năm chục độ", khung3, length(3), False, False),
    (4, "Mượn một cái hộp", khung4, length(4), False, False),
    (5, "Một bàn tay trong hộp", khung5, length(5), False, False),
    (6, "Gương soi được cả hồng ngoại", khung6, length(6), False, False),
    (7, "Hộp nóng đâu rồi", khung7, length(7), False, False),
    (8, "Xoay đế lại lần nữa", khung8, length(8), False, False),
    (9, "Trả camera", khung9, length(9), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ["camera nhiệt","nước nóng","băng dính","khối Leslie","kim loại","đầu đo","hai mươi tư độ","bảy mươi ba độ","bàn tay","phản xạ","độ phát xạ","hồng ngoại","nhiệt độ","ống kính","mặt bóng","bức tường","miếng dán","vệt nóng","đáp án","sơn đen","sơn trắng","số đo","phía sau"] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[["camera nhiệt","nước nóng","xanh lè","băng dính"],["vệt sáng","xé xéo"],["gần bảy mươi ba độ","hai mươi tư độ","thế thì lạ thật"],["khối Leslie","gần như nhau","một bên xanh"],["gập một ngón","khoan đã"],["cái gương","tia hồng ngoại"],["vẫn có đấy","độ phát xạ thấp"],["sơn trắng","sơn đen","miếng băng dính","rất tốt"],["lon bên phải","biến mất rồi","đổi đáp án"]][k-1],["tc","bc","tc","tc","bc","tc","bc","tc","tc"][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{"khung":1,"t_hh":8,"am":"swish","muc":-35,"ly_do":"Chuyển tâm ngắm qua thân lon"},{"khung":2,"t_hh":5.5,"am":"swish","muc":-32,"ly_do":"Xoay đế hai chấm"},{"khung":4,"t_hh":7.4,"am":"bubble","muc":-31,"ly_do":"Đổ nước nóng vào khối Leslie"},{"khung":6,"t_hh":1.1,"am":"swish","muc":-36,"ly_do":"Đổi từ gương về bề mặt phản xạ"},{"khung":9,"t_hh":3.3,"am":"swish","muc":-31,"ly_do":"Vệt dán khuất ra phía sau"}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
