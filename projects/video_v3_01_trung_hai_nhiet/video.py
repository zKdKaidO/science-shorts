"""Sự truyền nhiệt trong quả trứng luân phiên giữa hai bể nước."""
from pathlib import Path
from math import ceil
import wave
from tools import loi_doc
from core.chu_dong import bind, layout
from .captions import phu_de_theo_khung
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8

TEN = "Vì sao luộc một quả trứng mà cứ hai phút lại vớt ra?"
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
CHU_DE = None
NEN = None
TU_DONG_AM = False
GOC = Path(__file__).parent

def _length(k):
    with wave.open(str(GOC / "voice" / f"khung_{k:02d}.wav")) as inp:
        return ceil((inp.getnframes()/inp.getframerate()+.35)*60)/60.

CANH = [
    (1, "Hai nồi cho một quả trứng", khung1, _length(1), False, False),
    (2, "Bổ đôi trước đã", khung2, _length(2), False, False),
    (3, "Đun lâu hay đun nhẹ", khung3, _length(3), False, False),
    (4, "Nóng từ ngoài vào", khung4, _length(4), False, False),
    (5, "Đổi nồi trước khi tâm đổi theo", khung5, _length(5), False, False),
    (6, "Hai nơi, hai nhịp", khung6, _length(6), False, False),
    (7, "Tâm quả trứng", khung7, _length(7), False, False),
    (8, "Pha chung thì sao", khung8, _length(8), False, False),
]

def rows(band, color, lines):
    return [[band,"word",color,line]+([[511,396]] if band=="tc" else [[511,390]] if band=="tl" else []) for line in lines.splitlines() if line]

DAN_CHU = {
1:rows("tc","FFD881","""
Mình có|*hai nồi nước,
một nồi đang sôi,
một nồi chỉ|*ba mươi độ.
Muốn luộc quả trứng này,|bạn chọn nồi nào?
Có một nhóm|nghiên cứu ở Ý
chọn|*cả hai.
Cứ hai phút,|họ lại vớt quả trứng
ở nồi này,|chuyển sang nồi kia.
Làm thế để|được cái gì?
"""),
2:rows("bc","FFE4A0","""
Bạn thử nhìn hai nửa|quả trứng trên đĩa nhé.
Mình muốn phần|*lòng trắng
đông lại, đủ chắc|để cắt được thành miếng.
Còn lòng đỏ ở giữa|thì vẫn mềm,
*mịn như kem.
Khó ở chỗ, hai phần ấy|nằm sát nhau,
mà nhiệt độ|hợp với phần này
lại chưa chắc|đã hợp với phần kia.
"""),
3:rows("tl","FFD069","""
Cứ để trong|*nước sôi
thật lâu thì|lòng trắng chắc rồi.
Nhưng lòng đỏ|cũng sẽ cứng theo.
Thế thì mình hạ|nhiệt độ nước xuống,
giữ ở|*sáu mươi lăm độ
suốt một tiếng xem sao.
Lần này lòng đỏ|mềm như ý,
nhưng đến lượt|lòng trắng lại mềm quá.
Giờ bạn thử|*nghĩ ngược lại.
"""),
4:rows("bc","FFD373","""
Tại sao trứng lòng đào|lại có thể chín bên ngoài
mà bên trong|vẫn còn lỏng?
Vì nhiệt cần|*thời gian
để truyền vào trong.
Bạn nhìn ngay chỗ|*sát vỏ này.
Nước sôi làm lớp|lòng trắng ở đây
*nóng lên trước.
Rồi lớp ấy lại truyền nhiệt|cho lớp kế bên,
cứ thế vào tới giữa.
"""),
5:rows("tc","97E9FF","""
Vậy, ngay khi|lớp ngoài đã nóng
mà ở giữa còn chưa kịp|nóng lên bao nhiêu,
mình chuyển trứng|sang nồi nước
*ba mươi độ.
Lớp sát vỏ|*bắt đầu nguội.
Nhưng bạn để ý nhé,
nếu phần lòng trắng|sát lòng đỏ
vẫn nóng hơn lòng đỏ,
nhiệt vẫn tiếp tục|*truyền vào trong.
Mình đang làm nguội|bên ngoài,
mà ở giữa vẫn|*có thể nóng lên.
"""),
6:rows("bc","FFD079","""
Hai phút sau, lại chuyển|về nước sôi.
Cứ hai phút nóng,|hai phút nguội,
lặp lại|*tám vòng,
tổng cộng|*ba mươi hai phút.
Nếu theo dõi nhiệt độ|ở hai chỗ,
bạn sẽ thấy|một chuyện rất hay.
Sát vỏ, nhiệt độ|*lên xuống liên tục.
Càng đi sâu,
những đợt lên xuống ấy|càng nhỏ dần.
"""),
7:rows("tc","94E7FF","""
Theo tính toán|của nhóm nghiên cứu,
sau khi nóng dần lên,
nhiệt độ ở|*tâm lòng đỏ
gần như đứng yên quanh|*sáu mươi bảy độ.
Trong khi đó,|lớp lòng trắng bên ngoài
vẫn có những khoảng|thời gian rất nóng
để đông lại.
Đến đây, bạn sẽ hỏi,
thế sao không pha|hai nồi nước ấy
với nhau cho nhanh?
"""),
8:rows("bc","FFD66A","""
Pha đều hai phần nước|bằng nhau,
mình lại về khoảng|*sáu mươi lăm độ.
Lúc ấy, lòng trắng|mất luôn những lần
được ngâm|trong nước sôi.
Khi thử với trứng thật,|nhóm nghiên cứu thấy
lòng trắng gần giống|lòng trắng trứng luộc chín,
còn lòng đỏ lại giống|lòng đỏ trứng nấu
ở sáu mươi lăm độ.
Một quả trứng,|mà cứ như mình đã
*nấu riêng từng phần.
"""),
}
CHIA_CUM={}
CUM=phu_de_theo_khung(GOC,CANH,CHIA_CUM)
GIU_CUM={}
cards={}
marks=loi_doc.nhip_chu(GOC/"voice")
for k, _, _, D,*_ in CANH:
    words=" ".join(text for text,_,_ in CUM[k])
    GIU_CUM[k]=[s for s in ("lòng trắng","lòng đỏ","nhiệt độ","sáu mươi lăm độ","sáu mươi bảy độ","hai phút","có thể","ba mươi độ","ba mươi hai phút") if s in words.lower()]
    cards[k]=layout(words,DAN_CHU[k],D,marks[f"{k:02d}"],keep=GIU_CUM[k])
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
CUES={}
KHUNG=[(k,ten,bind(fn,cards[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]

CUE_AM=[
    dict(khung=1,t_hh=7.86,am="bubble",muc=-31,ly_do="Muỗng hạ trứng vào nồi đang sôi"),
    dict(khung=2,t_hh=.48,am="swish",muc=-34,ly_do="Hai nửa trứng tách trên đĩa"),
    dict(khung=4,t_hh=9.45,am="bubble",muc=-33,ly_do="Hơi nước lướt qua lớp sát vỏ"),
    dict(khung=5,t_hh=5.78,am="swish",muc=-34,ly_do="Chuyển trứng từ nồi nóng sang nồi ấm"),
    dict(khung=8,t_hh=7.76,am="swish",muc=-37,ly_do="Chuyển từ nồi trộn về ba mẫu trứng")
]
AM_THANH={"phien_ban":2,"giong":dict(preset="ban_B",loc_click=True),"nhac":None,"ambience":None,
          "sfx":dict(cue=CUE_AM,duck_db=-3),"master":dict(lufs=-14.,tran_db=-2.),"khep_cuoi_s":.6}
