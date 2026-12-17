"""Ảnh bàn tay cầm bút (nền trắng / sáng đều) -> PNG có alpha + meta đầu bút cho doodle (core/ve_tay, TAY=True).
    python tools/tach_tay.py <ảnh> [--dau-but X Y] [--rong 520] [--nguon "link + giấy phép"]
- Tách nền: ngưỡng độ sáng/độ bão hoà so với màu nền (đo ở 4 góc) + làm mịn mép (mở/đóng hình thái + mờ alpha).
- Đầu bút: tự tìm điểm tối nhất ở đầu xa cổ tay (điểm vật thể xa góc dưới-phải nhất); sai thì truyền --dau-but
  (pixel trên ảnh GỐC, mở ảnh bằng Paint để đọc toạ độ).
- Ra assets/tay/tay.png + meta.json; ảnh xem thử assets/tay/xem_thu.png (chấm đỏ = đầu bút).
Chỉ dùng ảnh có giấy phép cho phép dùng thương mại; ghi nguồn vào --nguon."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

GOC = Path(__file__).resolve().parent.parent
RA = GOC / "assets" / "tay"


def tach_nen(rgb, nguong=38.0):
    import cv2
    h, w = rgb.shape[:2]
    g = max(4, min(h, w) // 40)
    nen = np.median(np.concatenate([rgb[:g, :g], rgb[:g, -g:], rgb[-g:, :g], rgb[-g:, -g:]]).reshape(-1, 3), 0)
    d = np.sqrt(((rgb.astype(float) - nen) ** 2).sum(-1))
    m = (d > nguong).astype(np.uint8)
    k = np.ones((5, 5), np.uint8)
    m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, k), cv2.MORPH_CLOSE, k)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    if n > 1:
        m = (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
    from scipy import ndimage
    m = ndimage.binary_fill_holes(m).astype(np.uint8)
    a = np.clip((d - nguong * 0.6) / (nguong * 0.8), 0, 1) * m
    return (np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))))


def tim_dau_but(alpha, rgb):
    ys, xs = np.nonzero(alpha > 128)
    h, w = alpha.shape
    xa = np.hypot(xs - w, ys - h)                     # xa góc dưới-phải (cổ tay thường ở đó)
    chon = xa >= np.percentile(xa, 99.7)
    sang = rgb[ys[chon], xs[chon]].sum(1)
    i = int(np.argmin(sang))
    return float(xs[chon][i]), float(ys[chon][i])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("anh")
    ap.add_argument("--dau-but", nargs=2, type=float)
    ap.add_argument("--rong", type=float, default=520.0, help="bề rộng tay trên khung 1080 (px)")
    ap.add_argument("--nguon", default="")
    a = ap.parse_args()
    goc = Image.open(a.anh).convert("RGB")
    rgb = np.asarray(goc)
    al = tach_nen(rgb)
    ys, xs = np.nonzero(al > 8)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    nx, ny = a.dau_but if a.dau_but else tim_dau_but(al, rgb)
    im = Image.fromarray(np.ascontiguousarray(np.dstack([rgb, al])[y0:y1, x0:x1]))
    RA.mkdir(parents=True, exist_ok=True)
    im.save(RA / "tay.png")
    meta = {"file": "tay.png", "dau_but": [round(float(nx - x0), 1), round(float(ny - y0), 1)], "goc": 0.0,
            "ti_le": round(a.rong / im.width, 4), "nguon": a.nguon}
    (RA / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    xem = Image.new("RGBA", im.size, (246, 241, 230, 255))
    xem.alpha_composite(im)
    d = ImageDraw.Draw(xem)
    px, py = meta["dau_but"]
    d.ellipse((px - 6, py - 6, px + 6, py + 6), outline=(255, 0, 0, 255), width=3)
    xem.save(RA / "xem_thu.png")
    print("Đã ghi", RA / "tay.png", "| đầu bút", meta["dau_but"], "| xem", RA / "xem_thu.png")
    if not a.nguon:
        print("Nhớ ghi nguồn + giấy phép ảnh: chạy lại với --nguon \"...\"", file=sys.stderr)


if __name__ == "__main__":
    main()
