"""Chữ viết tay: rasterize chữ (độ phân giải RS) -> xương (skimage) -> tách nét theo từng ký tự,
thân chữ trước, DẤU sau (dấu = mảnh nhỏ nằm trên x-height hoặc dưới chân chữ). Ảnh chữ đặc mép mịn
được LỘ DẦN qua mặt nạ vệt bút (GPU) nên không bao giờ thấy vết xương; vẽ xong hiện nguyên ảnh."""
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from ..engine import RS
from .net import don_gian, lam_muot, lan_xuong, sap_gan_nhat

LE = 8          # lề quanh chữ (px ảnh RS)


@lru_cache(maxsize=32)
def _face(font, px):
    return ImageFont.truetype(font, px)


def _ky_tu(text, face):
    """[(ký tự, x bắt đầu)] theo độ rộng tích luỹ (khớp tuyệt đối với ảnh ghép từng ký tự)."""
    return [(c, face.getlength(text[:i])) for i, c in enumerate(text)]


@lru_cache(maxsize=96)
def chu_net(text, font, co, mau):
    """-> (ảnh RGBA scale RS, [(nhóm, [polyline (k×2) toạ độ bảng tương đối tâm ảnh], bán kính px)]).
    nhóm: 'than' | 'dau'. Thứ tự danh sách = thứ tự vẽ."""
    from scipy import ndimage
    from skimage.morphology import skeletonize

    face = _face(font, int(round(co * RS)))
    asc, desc = face.getmetrics()
    ds = _ky_tu(text, face)
    tong = face.getlength(text)
    # chừa chỗ cho dấu chồng (Ỗ, Ữ...) vượt ascent
    tren = int(0.45 * co * RS)
    Wc, Hc = int(tong + 2 * LE + co * RS * 0.3), int(asc + desc + tren + 2 * LE)
    rieng = []
    tong_a = np.zeros((Hc, Wc), np.float32)
    for c, x in ds:
        if c.isspace():
            continue
        im = Image.new("L", (Wc, Hc), 0)
        ImageDraw.Draw(im).text((LE + x, LE + tren), c, font=face, fill=255)
        a = np.asarray(im, np.float32) / 255.0
        rieng.append((c, a))
        tong_a = np.maximum(tong_a, a)
    ys, xs = np.nonzero(tong_a > 0.003)
    y0, y1 = max(ys.min() - LE, 0), min(ys.max() + LE + 1, Hc)
    x0, x1 = max(xs.min() - LE, 0), min(xs.max() + LE + 1, Wc)
    tong_a = tong_a[y0:y1, x0:x1]
    h, w = tong_a.shape
    rgba = np.zeros((h, w, 4), np.uint8)
    rgba[..., :3] = mau
    rgba[..., 3] = np.round(tong_a * 255).astype(np.uint8)
    anh = Image.fromarray(rgba, "RGBA")
    anh.info["scale"] = RS
    cx, cy = w / 2.0, h / 2.0
    dong_x = LE + tren + asc - y0                         # chân chữ (baseline) trong ảnh cắt
    nhom = []
    for c, a in rieng:
        a = a[y0:y1, x0:x1]
        nhi = a > 0.5
        lab, so = ndimage.label(nhi, structure=np.ones((3, 3)))
        if not so:
            continue
        dt = ndimage.distance_transform_edt(nhi)
        dien_tich = ndimage.sum(nhi, lab, range(1, so + 1))
        lon = float(np.max(dien_tich))
        manh = []
        for i in range(1, so + 1):
            m = lab == i
            yy, xx = np.nonzero(m)
            yc = (yy.min() + yy.max()) / 2
            nho = dien_tich[i - 1] < 0.4 * lon
            la_dau = nho and (yc < dong_x - 0.5 * asc or yy.min() > dong_x - 0.05 * co * RS)
            r = float(dt[m].max())
            sk = skeletonize(m)
            duong = lan_xuong(sk, cat_gai=1.2 * r)
            if not duong:
                duong = [np.array([[xx.mean(), yy.mean()]])]
            duong = [lam_muot(don_gian(d, 0.7), 1) if len(d) > 2 else d for d in duong]
            manh.append((la_dau, xx.min(), yy.min(), duong, r))
        manh.sort(key=lambda t: (t[0], t[1] if not t[0] else t[2]))      # thân trái->phải, rồi dấu trên->dưới
        for la_dau, _, _, duong, r in manh:
            thu_tu = sap_gan_nhat(duong, (0, 0), uu_tien=lambda p: p[1] + 0.6 * p[0])
            bang = [np.column_stack(((d[:, 0] - cx) / RS, (d[:, 1] - cy) / RS)) for d in thu_tu]
            nhom.append(("dau" if la_dau else "than", bang, r / RS * 1.2 + 1.0))
    return anh, nhom
