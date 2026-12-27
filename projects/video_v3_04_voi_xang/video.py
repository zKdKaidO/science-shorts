"""Science Shorts V3 · The lever in a mechanical shut-off nozzle."""
from pathlib import Path
from math import ceil
import wave
from core.chu_dong import bind, layout, _times
from tools import loi_doc as ld
from .captions import phu_de_theo_khung
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8

TEN = "Tay vẫn bóp cò, sao vòi xăng tự ngắt?"
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
CHU_DE = None
NEN = None
TU_DONG_AM = False
GOC = Path(__file__).parent
CUES = {}
CHIA_CUM = {}

def scene_length(k):
    with wave.open(str(GOC / "voice" / f"khung_{k:02d}.wav"),"rb") as f:
        return ceil((f.getnframes()/f.getframerate()+.35)*60-1e-9)/60

CANH = [
    (1, "Tiếng tạch ở cây xăng", khung1, scene_length(1), False, False),
    (2, "Giữ tay, thả van", khung2, scene_length(2), False, False),
    (3, "Đánh rơi điểm tựa", khung3, scene_length(3), False, False),
    (4, "Một đường cho khí đi", khung4, scene_length(4), False, False),
    (5, "Dùng chính dòng xăng", khung5, scene_length(5), False, False),
    (6, "Biến chênh áp thành chuyển động", khung6, scene_length(6), False, False),
    (7, "Lắp chốt và chạy thử", khung7, scene_length(7), False, False),
    (8, "Đổi chiếc bình", khung8, scene_length(8), False, False),
]
CUM = phu_de_theo_khung(GOC, CANH, CHIA_CUM)
STYLES = [
    ("tc", "ffcf70", ["xe máy","bóp cò","ô tô","thiết kế"], ["Tạch","cần dừng"]),
    ("bc", "ffcc64", ["lò xo","chỗ tựa","nâng van","đóng van"], ["nâng van","lò xo"]),
    ("bl", "ffb767", ["điểm tựa","đầu cò","lò xo","đầu vòi"], ["tụt xuống","nhả chốt"]),
    ("tl", "70efde", ["đầu vòi","lỗ nhỏ","ống dẫn khí","tay cầm"], ["lỗ nhỏ xíu","bị chặn"]),
    ("bc", "74ffe0", ["dòng xăng","áp suất","lỗ nhỏ"], ["chạy nhanh hơn","áp suất giảm"]),
    ("tc", "91fafa", ["màng mềm","đường khí","đầu vòi","áp suất"], ["màng mềm","vào bù"]),
    ("bc", "ffe081", ["áp suất","điểm tựa","bù kịp"], ["chốt nhả","Van đóng"]),
    ("tc", "ffca6c", ["trụ bơm","mặt xăng","lỗ nhỏ","bao nhiêu"], ["mặt xăng","bao nhiêu lít"]),
]
TEXT = [
    ["Bình xe máy|gần đầy rồi.","Tay người bán xăng|vẫn đang bóp cò.","Bạn nghe nhé.","*Tạch!","Xăng ngừng chảy.","Còn đây là|một chiếc ô tô,","bình to hơn hẳn.","Vẫn cái vòi ấy,","vẫn biết lúc nào|*cần dừng.","Giờ mình cùng bạn thử|thiết kế một cái vòi như vậy,","xem nó cần biết những gì."],
    ["Trước hết, cho một cái van|chặn ngang đường xăng.","Có lò xo đè xuống|thì van đóng.","Giờ đặt bên dưới|một cái cò.","Một đầu cò có chỗ tựa.","Bóp đầu bên kia lên,","cò nâng van,|*xăng chảy.","Đến đây có một cái khó.","Muốn đóng van|mà tay người ta vẫn bóp cò","thì làm thế nào?"],
    ["Thử cho cái điểm tựa này|*tụt xuống.","Nhìn kỹ nhé,|đầu cò bên tay cầm","vẫn ở nguyên chỗ cũ,|nhưng đoạn giữa","đã hạ xuống rồi.","Thế là lò xo|đẩy van đóng lại.","Vậy mình chỉ cần|một cái chốt giữ điểm tựa,","đến lúc xăng dâng lên thì|*nhả chốt.","Nhưng xăng ở tận|đầu vòi cơ mà!"],
    ["Nếu nhìn sát đầu vòi,|bạn sẽ thấy","một lỗ nhỏ xíu|nằm cạnh miệng ống lớn.","Mình nối lỗ nhỏ|với một ống dẫn khí","chạy ngược về tay cầm.","Khi mực xăng còn thấp,|khí có thể đi vào được.","Xăng vừa ngập lỗ,|đường vào của khí","*bị chặn.","Nhưng khoan,|cái gì làm cho khí","chịu chạy vào đây?"],
    ["Mình tận dụng luôn|*dòng xăng.","Cho xăng đi qua|một đoạn thắt lại.","Vẫn từng ấy xăng|phải đi qua trong mỗi giây,","nên đến chỗ hẹp,|xăng phải chạy nhanh hơn.","Ở đây|*áp suất giảm.","Nối ống khí vào đúng|vùng áp suất thấp ấy,","khí từ ngoài sẽ bị đẩy|qua lỗ nhỏ,","chạy dọc ống vào trong."],
    ["Giờ lấy một cái hộp nhỏ,","căng một màng mềm|làm đáy hộp.","Nối phần trên màng|với đường khí vừa rồi.","Lúc lỗ còn hở,|khí bị cuốn đi bao nhiêu","lại có khí từ đầu vòi|*vào bù.","Áp suất trong hộp|có giảm,","nhưng chưa giảm đủ|để nâng màng lên.","Còn lúc này thì sao?"],
    ["Xăng vừa che mất cái lỗ.","Khí trong hộp|vẫn bị hút đi","mà chẳng còn khí|vào bù kịp nữa.","Áp suất|phía trên màng tụt xuống.","Khí phía dưới|đẩy màng lên.","Mình gắn cái chốt|lúc nãy vào màng này.","Bạn nhìn cả bộ nhé.","Màng nhấc lên,|*chốt nhả,","điểm tựa tụt xuống.","Tạch!","*Van đóng."],
    ["Quay lại hai chiếc xe|ban đầu.","Giả sử bạn đứng xa,|chẳng đọc được số lít","trên trụ bơm,","liệu còn biết lúc nào|vòi sắp ngắt không?","Chỉ cần nhìn xem|*mặt xăng","đã lên tới|cái lỗ nhỏ kia chưa.","Hóa ra, để ngừng đổ xăng|vào một cái bình,","cái vòi chẳng cần biết|bình ấy chứa","được bao nhiêu lít."]
]
marks = ld.nhip_chu(GOC / "voice")
cards, DAN_CHU, GIU_CUM = {}, {}, {}
for k, _, _, D, *_ in CANH:
    anchor, color, keep, accents = STYLES[k-1]
    text=" ".join(row[0] for row in CUM[k])
    beats=marks[f"{k:02d}"]
    rows=[[anchor,"word",color,t] for t in TEXT[k-1]]
    cards[k]=layout(text,rows,D,beats,keep=keep)
    CUM[k]=[(card.text,card.start,card.end) for card in cards[k]]
    DAN_CHU[k], GIU_CUM[k]=rows,keep
KHUNG = [(k, ten, bind(fn, cards[k]), D, vao, ra) for k, ten, fn, D, vao, ra in CANH]
MOOD = NHAC = AMBIENCE = CHUYEN_KHUNG = None
CUE_AM = [
    dict(khung=1,t=5.02,am="mau:van.wav",muc=-24,ly_do="Nghe tiếng van tự ngắt trước từ Tạch"),
    dict(khung=2,t=9.37,am="mau:van.wav",muc=-31,ly_do="Cò đẩy lên chạm thân van"),
    dict(khung=3,t=7.78,am="mau:van.wav",muc=-29,ly_do="Thử nhả điểm tựa, van về ghế"),
    dict(khung=7,t=15.56,am="mau:van.wav",muc=-24,ly_do="Lắp trọn bộ và van dừng dòng xăng"),
]
AM_THANH = dict(phien_ban=2, giong=dict(preset="ban_B", loc_click=True),
    nhac=None, ambience=None, sfx=dict(cue=CUE_AM, chuyen_khung=None, duck_db=-3),
    master=dict(lufs=-14., tran_db=-2.), khep_cuoi_s=.6)
