"""Dàn lời theo cụm đã biên tập. Ảnh chữ được tạo một lần, GPU ghép theo u."""
from functools import lru_cache, wraps
from math import isfinite
import re
from typing import NamedTuple

from PIL import Image, ImageDraw
from tools.chuan_hoa_vb import DON_VI_SAU_SO

from . import the_chu as tc
from .engine import FPS, RS, blit, blit_crop, ease_out, seg, size_of


class Card(NamedTuple):
    text: str
    start: float
    end: float
    anchor: str
    motion: str
    color: str
    lines: tuple
    onsets: tuple
    center: tuple = ()


def plain(s):
    return " ".join(s.replace("~", " ").split())


def _words(s):
    return re.findall(r"\w+", s.casefold())


_UNITS = re.compile(r"(?:\d{3}|°|" + "|".join(map(re.escape, [
    *DON_VI_SAU_SO, "mg", "mL", "L", "N", "Pa", "mol", "m²", "m³"
])) + r")(?!\w)")


def _check_breaks(lines, keep):
    for left, right in zip(lines, lines[1:]):
        if left[-1].isdigit() and _UNITS.match(right):
            raise ValueError(f"Giữ số và đơn vị trên cùng một dòng ({left} / {right})")
    if not isinstance(keep, (list, tuple)):
        raise ValueError("Cần danh sách cụm phải giữ liền")
    text = "\n".join(lines)
    for term in keep:
        if not isinstance(term, str) or not term.strip():
            raise ValueError("Cụm cần giữ liền phải là chữ")
        pattern = r"(?<!\w)" + re.escape(" ".join(term.split())) + r"(?!\w)"
        n = len(re.findall(pattern, text.replace("\n", " "), re.I))
        if not n or n != len(re.findall(pattern, text, re.I)):
            raise ValueError("Kiểm tra lời và giữ liền cụm " + term)


def _times(voice, duration, marks):
    # Nhiều tiếng hiển thị có thể chung một mốc (tên riêng, số và đơn vị).
    heard, starts, last = [], [], 0.
    for word, a, b in marks:
        if not last <= a < b <= duration:
            raise ValueError("Mốc chữ ngoài thời lượng hoặc chồng nhau")
        last = b
        group = _words(word)
        heard.extend(group)
        starts.extend([a]*len(group))
    tokens = _words(voice)
    if not tokens or (marks and heard != tokens):
        raise ValueError("Mốc khác lời hiển thị")
    return starts or [duration*i/len(tokens) for i in range(len(tokens))]


def layout(voice, rows, duration, marks=(), *, keep=()):
    """Nhận mốc hiển thị đã kiểm, cùng hệ giây với u. Thiếu mốc thì giữ cả cụm."""
    if not isfinite(duration) or duration <= 0 or not isinstance(rows, (tuple, list)) or not rows:
        raise ValueError("Thiếu cụm chữ hoặc sai thời lượng")
    starts = _times(voice, duration, marks)
    parsed = []
    for row in rows:
        if not (isinstance(row, (tuple, list)) and len(row) in (4,5) and all(isinstance(v, str) for v in row[:4])):
            raise ValueError("Cần [neo, hiệu ứng, màu, lời] và tâm [x,y] tùy chọn")
        anchor, motion, color, content = row[:4]
        center = ()
        if len(row)==5:
            if (not isinstance(row[4],(list,tuple)) or len(row[4])!=2 or
                    any(type(v) not in (int,float) or not isfinite(v) for v in row[4])):
                raise ValueError("Tâm chữ cần tọa độ [x,y] hữu hạn")
            center = tuple(row[4])
        lines = tuple(s.strip() for s in content.split("|"))
        if (not re.fullmatch("[tmb][lcr]", anchor) or motion not in ("hold", "word", "rise", "punch", "mask")
                or not re.fullmatch("[0-9a-fA-F]{6}", color) or len(lines) > 3
                or sum(s.startswith("*") for s in lines) > 1
                or any(not plain(s.lstrip("*")) or len(s) > 90 or "*" in s[1:] for s in lines)):
            raise ValueError("Sai bố cục, màu hoặc cách hiện chữ")
        text = plain(" ".join(s.lstrip("*") for s in lines))
        parsed.append((text, anchor, motion, color, center, lines))
    if " ".join(r[0] for r in parsed) != " ".join(voice.split()):
        raise ValueError("Dàn chữ phải giữ nguyên lời hiển thị, kể cả dấu và đơn vị")
    all_lines = [plain(s.lstrip("*")) for row in parsed for s in row[-1]]
    _check_breaks(all_lines, keep)
    if any(not _words(s) for s in all_lines):
        raise ValueError("Không tách dấu thành một dòng riêng")

    cards, i = [], 0
    for text, anchor, motion, color, center, lines in parsed:
        a = starts[i]
        times = []
        strong = any(s.startswith("*") for s in lines)
        for line in lines:
            _metrics(line, strong, anchor[0] == "b" and len(lines) == 3)
            parts = line.lstrip("*").split()
            count = len(_words(line))
            # Không tách dấu đứng riêng, không đoán mốc từng từ khi thiếu neo.
            if motion == "word" and marks and all(_words(p) for p in parts):
                offsets = []
                for part in parts:
                    offsets.append(starts[i])
                    i += len(_words(part))
                times.append(tuple(offsets))
            else:
                times.append((starts[i] if marks and motion != "hold" else a,))
                i += count
        b = starts[i] if i < len(starts) else duration
        if b <= times[-1][-1]:
            raise ValueError("Cắt giữa một cụm cùng mốc, cần giữ nguyên cụm")
        card = Card(text, a, b, anchor, motion, color, lines, tuple(times), center)
        if center:
            _place(card)  # Validate the fitted block during planning, before recording a scene.
        cards.append(card)
    return tuple(cards)


@lru_cache(maxsize=256)
def _metrics(line, emphasis, compact):
    """Đo ngay khi lập kế hoạch để có thể chia lại trước khi dựng."""
    hero = line.startswith("*")
    s = plain(line.lstrip("*"))
    face = tc.BV_BLACK if hero else tc.BV_XBOLD
    if tc._needs_swap(face, s):
        face = tc.INTER
    size = (106 if compact else 174) if hero else (61 if emphasis else 77)
    shear = .15 if hero else 0
    # Size breaks against the same 2x metrics used in production. Hinting
    # at 1x can otherwise invalidate an already checked line in the draft.
    measure = tc._f(face, size * 2 / RS)
    l, t, r, b = measure.getbbox(s)
    size = min(size, int(size*778*2/max(1, r-l+shear*(b-t))))
    if size < 49:
        raise ValueError("Chia lại dòng quá dài: " + s)
    font = tc._f(face, size)
    return font, shear, font.getbbox(s)


@lru_cache(maxsize=96)
def _line(line, color, emphasis, split, compact):
    """Đo trọn dòng rồi tách theo khoảng trắng. Các phần cùng đường chân chữ."""
    hero = line.startswith("*")
    raw = line.lstrip("*")
    font, shear, (l, t, r, b) = _metrics(line, emphasis, compact)
    pad = 9*RS
    size = (r-l+round(shear*(b-t))+2*pad, b-t+2*pad)
    ink = tuple(bytes.fromhex(color)) if hero else (255,255,255)
    art = Image.new("RGBA", (1,2))
    art.putdata([tuple(round(c+.28*(255-c)) for c in ink), ink])
    art = art.resize(size, Image.Resampling.BILINEAR)
    # Mỗi phần giữ nguyên độ nghiêng, cả dấu và bóng. Dùng dải alpha riêng
    # để mép của từ kế tiếp không xuất hiện trước khi đọc.
    parts = raw.split() if split else [raw]
    fragments = []
    for j, part in enumerate(parts):
        prefix = plain(" ".join(parts[:j]))
        x = pad-l+(font.getlength(prefix+" ") if prefix else 0)
        def alpha(stroke):
            m = Image.new("L", size)
            ImageDraw.Draw(m).text((x, pad-t), plain(part), font=font, fill=255, stroke_width=stroke)
            if shear:
                m = m.transform(m.size, Image.Transform.AFFINE, (1,shear,-shear*(b-t+pad),0,1,0),
                                Image.Resampling.BICUBIC)
            return m
        rim = alpha(4*RS)
        box = rim.getbbox()
        if not box:
            raise ValueError("Cụm không có nét chữ")
        face_img = art.crop(box)
        face_img.putalpha(alpha(RS).crop(box))
        bit = Image.new("RGBA", face_img.size, (8,16,26))
        bit.putalpha(rim.crop(box).point(lambda v: round(.82*v)))
        bit.alpha_composite(face_img)
        bit = tc._finish(tc._shadow(bit, radius=5, offset=(2,5), alpha=.97, pad=16))
        fragments.append((bit,(box[0]+box[2]-art.width)/(2*RS),(box[1]+box[3]-art.height)/(2*RS)))
    return art.width/RS, art.height/RS, tuple(fragments)


@lru_cache(maxsize=48)
def _place(card):
    band, edge = card.anchor
    strong = any(s.startswith("*") for s in card.lines)
    compact = band == "b" and len(card.lines)==3
    rows = [_line(s, card.color, strong, len(ts)>1, compact) for s,ts in zip(card.lines, card.onsets)]
    width = max(w for w,h,p in rows)
    height = sum(h for w,h,p in rows)
    scale = min(1., (258 if band=="b" else 344)/height)
    y = {"t":440, "m":842, "b":1343}[band]-height*scale/2
    x = {"l":110, "c":511-width*scale/2, "r":912-width*scale}[edge]
    if card.center:
        cx, cy = card.center
        x, y = cx-width*scale/2, cy-height*scale/2
        if (x < 84 or x+width*scale > 996 or y < 230
                or y+height*scale+(15 if card.motion=="rise" else 0) > 1490):
            raise ValueError("Tâm chữ đẩy cụm ra ngoài vùng an toàn: " + card.text)
    result = []
    for j, ((w,h,pieces), times) in enumerate(zip(rows,card.onsets)):
        align = {"l":0, "c":.5, "r":1}[edge]
        if strong and edge != "c" and not card.lines[j].startswith("*"):
            align = .05 if j==0 else .95
        mid = x+((width-w)*align+w/2)*scale
        for (im,dx,dy), at in zip(pieces,times):
            result.append((im, mid+dx*scale, y+(h/2+dy)*scale, scale, at,
                           card.lines[j].startswith("*")))
        y += h*scale
    return tuple(result)


def draw(img, cards, u):
    """Vẽ một lớp lời. Có thể gọi giữa hai lớp ảnh khi tự dựng mặt nạ."""
    for card in cards:
        if not card.start <= u < card.end:
            continue
        for im,x,y,scale,at,hero in _place(card):
            if u < at:
                continue
            p = ease_out(seg(u,at,at+min(.18,(card.end-at)*.35)))
            if card.motion == "mask":
                h = size_of(im)[1]*scale
                blit_crop(img, im, x, y+(1-p)*h/2, 0, p, p, scale)
                continue
            if card.motion == "rise":
                y += 15*(1-p)
            if card.motion == "punch" and hero:
                scale *= .84+.16*p
            blit(img, im, x, y, 1. if card.motion=="hold" else p, scale)
        break


def bind(fn, cards):
    @wraps(fn)
    def scene(img, add, u, D):
        shake = fn(img, add, u, D)
        # Các mẫu nhòe chuyển động trong cùng một hình chỉ dùng một thẻ lời.
        draw(img, cards, min(round(u * FPS) / FPS, D - 1e-8))
        return shake
    return scene
