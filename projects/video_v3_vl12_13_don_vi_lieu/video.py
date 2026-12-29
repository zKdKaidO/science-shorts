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
TEN='Biết vòi phun bao nhiêu giọt, bạn đoán được áo ướt cỡ nào?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Đếm ở phía nào', khung1, length(1), False, False),
    (2, 'Dời cái móc', khung2, length(2), False, False),
    (3, 'Thẻ ở đầu vòi', khung3, length(3), False, False),
    (4, 'Theo một vệt', khung4, length(4), False, False),
    (5, 'Cân thêm một lần', khung5, length(5), False, False),
    (6, 'Chưa tới đích', khung6, length(6), False, False),
    (7, 'Hai câu hỏi thêm', khung7, length(7), False, False),
    (8, 'Về đầu dây', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
# Khung 03. ASR gộp hai câu và nhầm "becquerel". Đã nghe riêng từng tiếng,
# so khoảng lặng 0,60–1,44 s cùng biên độ từng 20 ms trong đúng WAV này.
# Không đổi kết quả ASR thô hoặc độ tin cậy của các mốc điều khiển cảnh.
if loi_doc.bam(GOC/"voice"/"khung_03.wav")=="3ca3b172fdeabb187cbbb14d6acdc4fc52932c6c8aeb720bc751446804962747":
    start=[["Ở",.04,.18],["đầu",.18,.32],["vòi.",.32,.62],["Một",1.44,1.60],
           ["becquerel",1.62,2.40],["nghĩa",2.42,2.66],["là",2.66,2.80],["trung",2.86,3.10],["bình",3.10,3.26]]
    if " ".join(w[0] for w in marks["03"][:5])==" ".join(w[0] for w in start):
        marks["03"]=start+marks["03"][5:]
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['hoạt độ', 'năng lượng', 'hấp thụ', 'khối lượng', 'bức xạ', 'vòi phun', 'liều tương đương', 'liều hấp thụ', 'phân rã'] if s in words.lower()]
    if k==3:keep.append('nghĩa là')
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[[], ['hoạt độ', 'bức xạ'], ['phân rã'], ['năng lượng', 'hấp thụ'], ['liều hấp thụ', 'năng lượng'], ['năng lượng', 'hấp thụ'], ['liều tương đương', 'bức xạ'], []][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 1, 't_hh': 15.58, 'am': 'swish', 'muc': -37, 'ly_do': 'Kéo vật'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
