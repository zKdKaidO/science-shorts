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
                ds.append((c, D*i/count, D if j == count else D*j/count))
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


def co_phu_de(fn, ds):
    @wraps(fn)
    def ve(img, add, u, D):
        shake = fn(img, add, u, D)
        for text, a, b in ds:
            if a <= u < b:
                card = the_chu.phu_de(text, size=56, width=740)
                w, h = size_of(card)
                if w > 810 or h > 240:
                    raise ValueError("Chia ngắn phụ đề trong CHIA_CUM " + text)
                the_chu.phu_de_in(img, card, 540, 1350, u, a, b)
                break
        return shake
    return ve


def dat_chu(chu, mau):
    """Đặt cụm ở dải trống phía trên máy. Tâm tính theo bề rộng mực thật của từng cụm."""
    from core import chu_dong as cd
    out = {}
    for k, rows in chu.items():
        out[k] = []
        for row in rows:
            head, body = row.split("|", 1)
            neo, _, y = head.partition("@")
            lines = body.split("|")
            strong = any(s.startswith("*") for s in lines)
            do = [cd._line(s.strip(), mau, strong, len(s.split()) > 1, False)[:2] for s in lines]
            w, h = max(v[0] for v in do), sum(v[1] for v in do)
            h = min(h, 344)
            x = {"l": 92+w/2, "c": 540, "r": 988-w/2}[neo]
            out[k].append(["t"+neo, "word", mau, body, [round(x), max(round(238+h/2), int(y or 350))]])
    return out
