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


SIZES = {'Có một đoạn phim': 53, 'quay chiếc [trực thăng] bé xíu\nnhấc mình lên khỏi mặt đất,': 42, 'đứng [lơ lửng] vài giây': 53, 'rồi hạ xuống\ngần đúng chỗ cũ.': 53, 'Chuyến bay ấy\ntrông đơn giản đến mức': 51, 'một chiếc máy bay': 53, 'đồ chơi ngoài công viên\ncũng làm được.': 51, 'Chỉ có điều, dưới chân nó\nlà đất [Sao Hỏa].': 49, 'Chiếc [trực thăng]\nmang tên Ingenuity': 53, 'có [khối lượng] khoảng\nmột phẩy tám kilôgam.': 53, 'Trên [Sao Hỏa],': 53, '[trọng lực] tác dụng lên nó\nchỉ bằng hơn một phần ba': 45, 'so với khi ở Trái Đất.': 53, 'Nghe vậy, có vẻ': 53, 'các kĩ sư đã được tặng\nmột lợi thế rất lớn.': 53, 'Thế rồi họ phải tính đến thứ\nngay bên trên [cánh quạt].': 45, 'Hãy lấy hai chiếc hộp': 53, 'trong suốt có\ncùng thể tích.': 53, 'Một hộp chứa không khí\nsát mặt đất ở đây,': 51, 'hộp còn lại chứa': 53, '[khí quyển] gần\nbề mặt Sao Hỏa.': 53, 'Nếu mỗi chấm đại diện cho\ncùng một [khối lượng] khí,': 47, 'hộp thứ hai\ntrông gần như trống rỗng.': 43, 'Mật độ khí ở đó\nchỉ cỡ [một phần trăm]': 53, 'ở Trái Đất.': 53, 'Muốn [lơ lửng],': 53, '[cánh quạt] phải liên tục\nlàm một lượng khí': 51, 'chuyển động xuống dưới.': 47, 'Đổi lại, khí đẩy\n[trực thăng] lên.': 53, 'Khi mỗi vòng quay\ngặp quá ít khí,': 53, 'chỉ việc giảm nhẹ\ntrọng lượng vẫn chưa đủ.': 45, 'Bạn có thể quét qua\nmột vùng rộng hơn,': 53, 'hoặc khiến dòng khí\nđi xuống nhanh hơn.': 53, '[Ingenuity] tận dụng\ncả hai cách.': 53, 'Hãy nhìn vệt màu\ntheo đầu cánh.': 53, 'Nó quét qua\ncả một đĩa tròn rộng,': 53, 'trong khi thân máy bên dưới\nchỉ chiếm một góc nhỏ': 43, 'của chiếc đĩa đó.': 53, 'Nhìn từ trên cao,\nhai bộ cánh': 53, 'có đường kính hơn một mét\nquay ngược chiều nhau.': 45, 'Cách bố trí này\ncòn giúp hạn chế': 53, 'xu hướng thân máy': 53, 'xoay ngược lại\nkhi động cơ kéo cánh.': 53, 'Nhưng quay nhanh đến đâu\ncũng có giới hạn.': 45, 'Đầu cánh đi nhanh hơn\nphần sát trục': 53, 'và có thể gặp rắc rối': 53, 'khi tiến gần\n[tốc độ âm thanh] địa phương.': 42, 'Ngày [19.04.2021],': 53, 'chiếc máy nhỏ ấy\nđã bay lên khoảng ba mét.': 45, 'Ở một hành tinh': 53, 'xa đến mức người dưới đất\nchẳng thể điều khiển': 45, 'từng nhịp nghiêng\ntheo thời gian thực,': 53, 'nó còn phải\ntự giữ [thăng bằng].': 53, 'Vài giây cái bóng\ntách khỏi những chân đáp': 47, 'chính là khoảnh khắc\ncả bài toán đã có lời giải.': 47}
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
