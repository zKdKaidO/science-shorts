"""Dùng cùng lời hiển thị cho CUES và lớp phụ đề. Không lấy chữ từ bản chép ASR."""
import re
from functools import wraps
from tools import loi_doc as ld
from core import the_chu
from core.engine import size_of


def phu_de_theo_khung(goc, canh, chia_cum):
    voices = ld.doc_kich_ban(goc / "script.txt")
    bang = ld.tu_dien(goc.parents[1] / "pronunciation.txt", goc / "pronunciation.txt")
    meta = goc / "voice" / "loi_doc.json"
    old = ld.doc(meta)["khung"] if meta.is_file() else {}
    out = {}
    for k, _, _, D, *_ in canh:
        if k not in voices:  # Cảnh không lời
            out[k] = []
            continue
        loi = ld.tach(voices[k], bang)
        row = old.get(f"{k:02d}")
        if row and any(row[key] != loi[key] for key in ("hien_thi", "tts", "cum")):
            raise ValueError(f"Khung {k} đã đổi lời. Cập nhật voice và căn lại trước khi dựng.")
        if k in chia_cum:
            ds = chia_cum[k]
        else:
            chunks = re.split(r"(?<=[.!?…,;])\s+", loi["hien_thi"])
            count = sum(len(c.split()) for c in chunks)
            ds, i = [], 0
            for c in chunks:
                j = i + len(c.split())
                ds.append((c, D*i/count, D*j/count))
                i = j
        text = " ".join(t for t, _, _ in ds)
        ld.kiem_chu(text, loi)
        if ld.tokens(text) != ld.tokens(loi["hien_thi"]):
            raise ValueError(f"Khung {k} có chữ khác kịch bản")
        last = 0
        for _, a, b in ds:
            if not last <= a < b <= D:
                raise ValueError(f"Sai thứ tự cụm khung {k}")
            last = b
        out[k] = ds
    return out


SIZES = {'Bạn và một người bạn\nđứng sát vai nhau,': 53, 'cùng nhìn lên\nmột chiếc [cầu vồng]': 53, 'sau cơn mưa.': 53, 'Cả hai cùng chỉ vào': 53, 'một dải đỏ\ntrên mái nhà phía xa.': 53, 'Nếu có thể\nđánh dấu từng [giọt mưa]': 51, 'đang gửi [ánh sáng] đỏ\nđến mắt mình,': 53, 'liệu hai người\ncó đánh dấu trúng': 53, 'cùng một nhóm\n[giọt nước] không?': 53, 'Trước hết, hãy quay lưng\nvề phía [Mặt Trời].': 47, 'Ánh nắng từ sau vai': 53, 'bạn chiếu vào\nmột [giọt nước] phía trước.': 45, 'Lúc đi từ\nkhông khí vào nước,': 53, '[tia sáng] đổi hướng.': 53, 'Một phần [ánh sáng]\nphản xạ ở mặt sau giọt,': 51, 'rồi đổi hướng\nthêm lần nữa khi đi ra ngoài.': 43, '[Giọt nước] nhỏ\nvừa làm công việc': 53, 'của cả gương\nlẫn [lăng kính].': 53, 'Nếu bạn lần theo\nđường tia trên hình,': 53, 'bạn sẽ thấy vì sao\nta phải nhìn về phía có mưa,': 45, 'trong khi [Mặt Trời]\nlại ở sau lưng mình.': 53, '[Ánh sáng] trắng\ngồm nhiều màu,': 53, 'và nước làm các màu\nđổi hướng hơi khác nhau.': 49, 'Sau cả hành trình ấy,\ncó những góc': 53, 'mà rất nhiều [tia sáng]\nđi ra gần nhau.': 53, 'Với màu đỏ\ncủa [cầu vồng] chính,': 53, 'hướng nhìn đến [giọt nước]': 47, 'tạo một góc\nkhoảng [bốn mươi hai độ]': 51, 'so với đường kéo dài': 53, 'từ [Mặt Trời] qua đầu bạn\nvề phía trước.': 49, 'Mình buộc một sợi dây\ntưởng tượng theo hướng ấy': 43, 'rồi xoay quanh trục\nđi qua bóng đầu bạn.': 53, 'Đầu dây vẽ thành vòng tròn.': 42, 'Mỗi [giọt nước]\nnằm đúng hướng': 53, 'đều có thể gửi\n[màu đỏ] về mắt.': 53, 'Những giọt gửi [màu tím]': 53, 'lại nằm ở góc\nnhỏ hơn một chút.': 53, 'Vì vậy tím nằm phía trong,\nđỏ nằm phía ngoài.': 47, 'Bây giờ bạn bước sang bên.': 45, 'Trục của chiếc nón': 53, 'tưởng tượng cũng\nđi cùng bạn.': 53, 'Những giọt vừa đúng góc\nlúc nãy có thể': 47, 'lệch khỏi vị trí cần thiết,\ntrong khi nhóm giọt khác': 47, 'lại vừa khớp.': 53, 'Hai người nhìn thấy hai cung': 43, 'gần như chồng lên nhau\ntrên nền trời,': 49, 'nhưng mỗi người\nnhận [ánh sáng]': 53, 'từ một tập hợp giọt\ncó thể khác nhau.': 53, 'Và nếu trên cao\ncòn một cung mờ thứ hai,': 47, 'hãy nhìn thử thứ tự màu.': 49, 'Ở đó, [ánh sáng]\nđã phản xạ hai lần': 53, 'bên trong giọt\ntrước khi thoát ra,': 53, 'khiến thứ tự bị đảo.': 53, 'Bây giờ thử\ngiơ điện thoại lên': 53, 'giữa hai bạn và bấm máy.': 49, '[Cầu vồng] trong ảnh\nthuộc về ai?': 53, 'Nó được tạo ra\nbởi những [giọt nước]': 53, 'gửi [ánh sáng]\ntới đúng vị trí ống kính.': 51}
from functools import lru_cache
from PIL import Image

@lru_cache(maxsize=120)
def balanced_card(text):
    size=SIZES[text]
    # Hai dòng được chia theo nghĩa và độ rộng chữ Be Vietnam Pro.
    lines=text.splitlines()
    assert 1<=len(lines)<=2 and (min(len(t.split()) for t in lines)>=3 or text=='Khoan đã.' or text=='Ngày [19.04.2021],')
    for size in range(size,39,-1):
        ims=[the_chu.phu_de(t,size=size,width=1600) for t in lines]
        if max(size_of(im)[0] for im in ims)<=802:break
    if len(ims)==1:return ims[0]
    a,b=ims
    scale=the_chu.RS
    # Giữ bóng ngoài, dùng cùng đường cơ sở và khoảng cách dòng của core.
    dy=a.height-(2*24+14)*scale
    out=Image.new("RGBA",(max(a.width,b.width),dy+b.height))
    out.alpha_composite(a,((out.width-a.width)//2,0))
    out.alpha_composite(b,((out.width-b.width)//2,dy))
    out.info["scale"]=scale
    return out





def co_phu_de(fn, ds):
    @wraps(fn)
    def ve(img, add, u, D):
        shake=fn(img,add,u,D)
        for text,a,b in ds:
            if a<=u<b:
                card=balanced_card(text)
                w,h=size_of(card)
                if w>806 or h>239:raise ValueError(text)
                the_chu.phu_de_in(img,card,540,1350,u,a,b)
                break
        return shake
    return ve
