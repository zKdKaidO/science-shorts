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
        line = voices[k]
        if k == 7:
            # Cụm phụ đề của riêng bài này. Phần đọc và thời điểm không đổi.
            line = line.replace("Mô phỏng còn cho thấy", "{Mô hình|Mô phỏng} còn cho thấy", 1)
        loi = ld.tach(line, bang)
        if loi["tts"] != ld.tach(voices[k], bang)["tts"]:
            raise ValueError("Sai lời đọc gốc khi đổi cụm hiển thị")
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
