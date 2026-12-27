"""Les contacts du caoutchouc, du verre et de la peau. Nhật Nam · Science Shorts V3."""
import wave
import hashlib
from math import ceil
from pathlib import Path
from tools import loi_doc as ld
from core.chu_dong import layout, bind
from .frames import DAN_CHU, GIU_CUM
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8

TEN = "Vì sao đôi giày và đầu ngón tay cùng kêu két?"
GOC = Path(__file__).parent
KIEM_HINH = True
CORE_MIN=(1,0,1)
CHU_DE=None
NEN=None
TU_DONG_AM=False
CUES={}
TITLES=["Cùng một tiếng két","Cùng có ma sát","Nhìn dưới đế giày","Một nếp nhăn chạy qua","Hai cách đếm","Nhịp thành tiếng","Bí mật trên mặt cao su","Đổi đầu ngón tay thành lòng bàn tay"]
FN=[khung1,khung2,khung3,khung4,khung5,khung6,khung7,khung8]
voices=ld.doc_kich_ban(GOC/"script.txt")
dictionary=ld.tu_dien(GOC.parents[1]/"pronunciation.txt",GOC/"pronunciation.txt")
marks=ld.nhip_chu(GOC/"voice")
# Mốc vào lời sau khoảng nghỉ, đối chiếu theo từng WAV khi nghe lại.
# Chỉ dịch nhịp hiện chữ tại chỗ đã xét, giữ nguyên nhóm yếu và mốc gốc.
onsets={
    "01":{6:2.40,9:3.34,24:7.43,28:8.52,37:10.62,48:13.82},
    "02":{0:.42,7:2.41,9:3.32,18:5.75,28:8.40,35:10.29,41:12.03,49:13.92},
    "03":{0:.28,2:.98,12:3.80,18:5.38,22:6.58,37:10.58},
    "04":{0:.26,6:1.76,17:4.68,22:6.06,29:7.95,32:8.72,39:10.49,51:13.37,57:14.95},
    "05":{11:2.84,19:5.16,26:6.80,30:8.16,32:9.07,41:11.64,54:14.86},
    "06":{19:5.51,22:6.69,34:10.75,45:13.80,54:16.31,59:17.74},
    "07":{12:3.23,20:5.86,26:7.74,32:9.28,38:10.77,47:12.68,53:14.58,61:16.80,68:18.76},
    "08":{6:2.24,13:4.34,22:6.72,29:8.90,37:11.35,44:13.19,48:14.41},
}
source_wavs={'01': '0c84db2ce01027774e71b1eec8c2a762d95d6b8a1419befb874c17a32e073d1b', '02': 'ca438360aeb204ea7014d1b16ad9d18fb2393ad623a50a6cbcd7465c1baafa99', '03': '97a5f9f3e47a0f182d08b4bce3ca4cd5dcdd784049d389c3ffc33151f71190cf', '04': '9ce60bb2c8f3efadf29b185282c4bd13efee8b198a6d19fc1459fe66536dbac6', '05': 'ac90690001de1c0826b1cc9a02a0c701cf7c786331cf1af8b34cee9cc6a68a55', '06': '5edced47fe7333b82abc76881df2ceb926122b906eca0f791c73da201233af58', '07': '5ff2b4e8376caa89566b3ecaa5791d409c87210768dfd6b7801dfbf575a053e2', '08': 'e2c7aefdb26dbb4c7644005c9af5218ed9635f6408e1d942db6579bb8b38ba13'}
for index,changes in onsets.items():
    if hashlib.sha256((GOC/'voice'/('khung_'+index+'.wav')).read_bytes()).hexdigest()!=source_wavs[index]:
        continue
    for slot,point in changes.items():
        marks[index][slot][1]=point
cards={}
KHUNG=[]
for k,fn in enumerate(FN,1):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav"),"rb") as f:
        duration=ceil(60*(f.getnframes()/f.getframerate()+.35)-1e-9)/60
    display=ld.tach(voices[k],dictionary)["hien_thi"]
    cards[k]=layout(display,DAN_CHU[k],duration,marks[f"{k:02d}"],keep=GIU_CUM[k])
    KHUNG.append((k,TITLES[k-1],bind(fn,cards[k]),duration,False,False))

def cue(k,t,name,gain,note):
    return dict(khung=k,t_hh=t,am="mau:"+name+".wav",muc=gain,can="dau",ly_do=note)
CUE_AM=[
    cue(1,1.65,"san",-24,"Dừng trên gỗ ở vạch trắng sau câu mời nhắm mắt."),
    cue(1,10.43,"ngon",-26,"Đệm ngón tay miết ngang kính."),
    cue(2,8.03,"co",-26,"Mẫu xanh ngọc có tiếng cọ."),
    cue(2,10.02,"rit",-26,"Mẫu cam có tiếng rít."),
    cue(6,15.87,"rit",-29,"Thu các nhịp tách lại thành một tiếng."),
    cue(7,2.75,"co",-27,"Lặp tiếng cọ của mẫu trơn."),
    cue(7,16.37,"rit",-27,"Mẫu có gân tạo nhịp cao."),
    cue(8,1.79,"ngon",-27,"Ngón tay là gân mềm."),
    cue(8,14.23,"co",-28,"Lòng bàn tay tiếp xúc rộng và không đều."),
]
AM_THANH=dict(phien_ban=2,giong="ban_B",nhac=None,ambience=None,xuat_stem=True,
    sfx=dict(cue=CUE_AM,chuyen_khung=None,duck_db=-3),
    master=dict(lufs=-14.,tran_db=-2.),khep_cuoi_s=.6)
