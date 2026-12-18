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


from functools import lru_cache
from PIL import Image

def on_screen(text):
    # Rút gọn đơn vị SI sau khi đối chiếu nguyên văn với kịch bản.
    return re.sub(r'\bjoule\b','J',text,flags=re.I)

@lru_cache(maxsize=160)
def balanced_card(text):
    # Hai dòng được chia theo nghĩa và độ rộng chữ Be Vietnam Pro.
    lines=on_screen(text).splitlines()
    assert 1<=len(lines)<=2 and min(len(t.split()) for t in lines)>=3
    for size in (53,51,49,47,45):
        ims=[the_chu.phu_de(t,size=size,width=1600) for t in lines]
        if max(size_of(im)[0] for im in ims)<=802:break
    if len(ims)==1:
        if size_of(ims[0])[0]>806:
            return the_chu.phu_de(on_screen(text), size=43, width=1600, font=the_chu.INTER)
        return ims[0]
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
                the_chu.phu_de_in(img,card,540,1360,u,a,b)
                break
        return shake
    return ve
