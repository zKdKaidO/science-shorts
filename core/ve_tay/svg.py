"""Icon nét mảnh (Tabler MIT / Lucide ISC, khung 24×24) -> nét vẽ theo đúng đường path gốc, thứ tự như
trong file. Vùng tô (để to_mau) = hợp các đường con đã khép kín (kể cả đường hở như thân người)."""
import re
import xml.etree.ElementTree as ET
from functools import lru_cache
from pathlib import Path

import numpy as np

from ..engine import ROOT

THU_MUC = ROOT / "assets" / "icon"


def tim_icon(ten):
    """'user' -> assets/icon/tabler/user.svg (hoặc lucide/); đường dẫn file cũng nhận."""
    p = Path(ten)
    if p.suffix == ".svg" and p.exists():
        return p
    for bo in ("tabler", "lucide"):
        q = THU_MUC / bo / (ten + ".svg")
        if q.exists():
            return q
    raise FileNotFoundError("không có icon '{}' trong {}".format(ten, THU_MUC))


def _so(s, mac_dinh=0.0):
    return float(re.sub(r"[^0-9.\-eE]", "", s)) if s else mac_dinh


def _mau_duong(path, mat_do=0.25):
    """svgpathtools Path -> list mảng điểm cho từng đường con liền."""
    ra = []
    for sub in path.continuous_subpaths():
        L = sub.length()
        n = max(2, int(L / mat_do) + 1)
        pts = []
        for seg in sub:
            ls = seg.length()
            m = max(2, int(n * ls / max(L, 1e-9)) + 1)
            t = np.linspace(0, 1, m)
            z = np.array([seg.point(x) for x in t])
            pts.append(np.column_stack([z.real, z.imag]) if not pts else np.column_stack([z.real, z.imag])[1:])
        ra.append(np.vstack(pts))
    return ra


@lru_cache(maxsize=64)
def doc_svg(file):
    """-> (danh sách polyline toạ độ hộp nhìn, (w, h) hộp nhìn, độ dày nét gốc)."""
    from svgpathtools import parse_path
    goc = ET.parse(str(file)).getroot()
    vb = [float(v) for v in goc.get("viewBox", "0 0 24 24").replace(",", " ").split()]
    day = _so(goc.get("stroke-width"), 2.0)
    duong = []
    for el in goc.iter():
        tag = el.tag.split("}")[-1]
        if el.get("stroke") == "none":
            continue
        if tag == "path":
            duong += _mau_duong(parse_path(el.get("d")))
        elif tag == "circle":
            cx, cy, r = (_so(el.get(k)) for k in ("cx", "cy", "r"))
            t = np.linspace(-np.pi / 2, 1.5 * np.pi, 64)
            duong.append(np.column_stack([cx + r * np.cos(t), cy + r * np.sin(t)]))
        elif tag == "ellipse":
            cx, cy, rx, ry = (_so(el.get(k)) for k in ("cx", "cy", "rx", "ry"))
            t = np.linspace(-np.pi / 2, 1.5 * np.pi, 64)
            duong.append(np.column_stack([cx + rx * np.cos(t), cy + ry * np.sin(t)]))
        elif tag == "line":
            duong.append(np.array([[_so(el.get("x1")), _so(el.get("y1"))], [_so(el.get("x2")), _so(el.get("y2"))]]))
        elif tag in ("polyline", "polygon"):
            v = [float(x) for x in re.split(r"[\s,]+", el.get("points").strip())]
            P = np.array(v).reshape(-1, 2)
            duong.append(np.vstack([P, P[:1]]) if tag == "polygon" else P)
        elif tag == "rect":
            x, y, w, h = (_so(el.get(k)) for k in ("x", "y", "width", "height"))
            rx = _so(el.get("rx"))
            if rx > 0:
                from svgpathtools import parse_path as pp
                d = ("M{0} {1}h{2}a{3} {3} 0 0 1 {3} {3}v{4}a{3} {3} 0 0 1 -{3} {3}h-{2}a{3} {3} 0 0 1 -{3} -{3}"
                     "v-{4}a{3} {3} 0 0 1 {3} -{3}z").format(x + rx, y, w - 2 * rx, rx, h - 2 * rx)
                duong += _mau_duong(pp(d))
            else:
                duong.append(np.array([[x, y], [x + w, y], [x + w, y + h], [x, y + h], [x, y]]))
    duong = [d - np.array(vb[:2]) for d in duong if len(d)]
    return duong, (vb[2], vb[3]), day


def vung_icon(duong, co_goc, co, x0, y0, day_px):
    """Mặt nạ vùng trong icon (toạ độ bảng, 1 px) -> (mask bool, gốc x, gốc y)."""
    import cv2
    k = co / co_goc[0]
    w, h = int(np.ceil(co_goc[0] * k)) + 4, int(np.ceil(co_goc[1] * k)) + 4
    m = np.zeros((h, w), np.uint8)
    for d in duong:
        P = np.round((d * k + 2) * 4).astype(np.int32)
        cv2.fillPoly(m, [P], 1, lineType=cv2.LINE_8, shift=2)
    return m.astype(bool), x0 - 2, y0 - 2
