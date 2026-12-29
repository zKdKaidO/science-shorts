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
TEN='Giữa hai tiếng gõ, áp suất trong hộp có biến mất?'
KIEM_HINH=True
CORE_MIN=(1,0,1)
CHU_DE=NEN=None
TU_DONG_AM=False
GOC=Path(__file__).parent
def length(k):
    with wave.open(str(GOC/"voice"/f"khung_{k:02d}.wav")) as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60)/60.
CANH = [
    (1, 'Lọc bớt tiếng ồn', khung1, length(1), False, False),
    (2, 'Chọn lát cắt', khung2, length(2), False, False),
    (3, 'Đường về', khung3, length(3), False, False),
    (4, 'Gõ nhanh gấp đôi', khung4, length(4), False, False),
    (5, 'Đỡ bóng', khung5, length(5), False, False),
    (6, 'Hai cái gấp đôi', khung6, length(6), False, False),
    (7, 'Bẻ hướng', khung7, length(7), False, False),
    (8, 'Cất kéo', khung8, length(8), False, False),
]
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
DAN_CHU={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    keep=[s for s in ['áp suất', 'phân tử', 'thành hộp', 'trung bình', 'va chạm', 'lực tác dụng', 'tiếng gõ', 'áp suất trung bình', 'vách bên phải', 'vách bên trái', 'xung lượng', 'lòng bàn tay', 'màu vàng', 'một tiếng', 'quả bóng', 'hai mét', 'một mét', 'mười giây', 'nửa giây', 'gấp bốn', 'hai mươi tiếng', 'cú đẩy', 'diện tích', 'chiều ngược', 'tốc độ', 'phương dọc', 'đoạn ghi âm', 'chuyển động ngang'] if s in words.lower()]
    GIU_CUM[k]=keep
    DAN_CHU[k]=rows(words,marks[f"{k:02d}"],keep,[['thành hộp'], ['áp suất', 'Rồi sao nữa'], [], ['trung bình'], [], ['trung bình', 'áp suất'], [], ['trung bình', 'tiếng gõ']][k-1],['tc', 'bc', 'tc', 'tc', 'bc', 'tc', 'bc', 'tc'][k-1])
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]
CUE_AM=[{'khung': 1, 't_hh': 3.44, 'am': 'crackle', 'muc': -31, 'ly_do': 'Quy ước loa phát liền nhiều tiếng va'}, {'khung': 2, 't_hh': 0.08, 'am': 'pop', 'muc': -28, 'ly_do': 'Lần đầu chạm vách phải'}, {'khung': 2, 't_hh': 5.41, 'am': 'pop', 'muc': -28, 'ly_do': 'Trở lại vách phải sau một vòng'}, {'khung': 3, 't_hh': 2.5, 'am': 'tick', 'muc': -33, 'ly_do': 'Va chạm cách một giây, lượt 1'}, {'khung': 3, 't_hh': 3.5, 'am': 'tick', 'muc': -33, 'ly_do': 'Va chạm cách một giây, lượt 2'}, {'khung': 3, 't_hh': 4.5, 'am': 'tick', 'muc': -33, 'ly_do': 'Va chạm cách một giây, lượt 3'}, {'khung': 3, 't_hh': 5.5, 'am': 'tick', 'muc': -33, 'ly_do': 'Va chạm cách một giây, lượt 4'}, {'khung': 3, 't_hh': 6.5, 'am': 'tick', 'muc': -33, 'ly_do': 'Va chạm cách một giây, lượt 5'}, {'khung': 3, 't_hh': 7.5, 'am': 'tick', 'muc': -33, 'ly_do': 'Va chạm cách một giây, lượt 6'}, {'khung': 3, 't_hh': 8.5, 'am': 'tick', 'muc': -33, 'ly_do': 'Va chạm cách một giây, lượt 7'}, {'khung': 3, 't_hh': 9.5, 'am': 'tick', 'muc': -33, 'ly_do': 'Va chạm cách một giây, lượt 8'}, {'khung': 3, 't_hh': 10.5, 'am': 'tick', 'muc': -33, 'ly_do': 'Va chạm cách một giây, lượt 9'}, {'khung': 3, 't_hh': 11.5, 'am': 'tick', 'muc': -33, 'ly_do': 'Va chạm cách một giây, lượt 10'}, {'khung': 4, 't_hh': 2, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 1'}, {'khung': 4, 't_hh': 2.5, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 2'}, {'khung': 4, 't_hh': 3, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 3'}, {'khung': 4, 't_hh': 3.5, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 4'}, {'khung': 4, 't_hh': 4, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 5'}, {'khung': 4, 't_hh': 4.5, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 6'}, {'khung': 4, 't_hh': 5, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 7'}, {'khung': 4, 't_hh': 5.5, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 8'}, {'khung': 4, 't_hh': 6, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 9'}, {'khung': 4, 't_hh': 6.5, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 10'}, {'khung': 4, 't_hh': 7, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 11'}, {'khung': 4, 't_hh': 7.5, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 12'}, {'khung': 4, 't_hh': 8, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 13'}, {'khung': 4, 't_hh': 8.5, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 14'}, {'khung': 4, 't_hh': 9, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 15'}, {'khung': 4, 't_hh': 9.5, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 16'}, {'khung': 4, 't_hh': 10, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 17'}, {'khung': 4, 't_hh': 10.5, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 18'}, {'khung': 4, 't_hh': 11, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 19'}, {'khung': 4, 't_hh': 11.5, 'am': 'tick', 'muc': -31, 'ly_do': 'Va chạm cách nửa giây, lượt 20'}, {'khung': 5, 't_hh': 1.136, 'am': 'pop', 'muc': -34, 'ly_do': 'Bóng chạm lòng bàn tay'}, {'khung': 8, 't_hh': 8.37, 'am': 'crackle', 'muc': -31, 'ly_do': 'Nhiều va chạm nối nhau sau khi thêm hạt'}]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
