"""ve_anh: tranh có sẵn -> nét mực (bản đồ mực kiểu whiteboard-animation-vi, CC0: lọc song phương + CLAHE +
ngưỡng thích nghi, bỏ đốm nhỏ) -> xương -> nét vẽ; rồi tô theo nhóm màu Lab (k-means, seed cố định), sáng
trước tối sau; nền gần trắng giữ màu giấy."""
from functools import lru_cache

import numpy as np
from PIL import Image, ImageFilter

from ..engine import RS
from .net import don_gian, lam_muot, lan_xuong, sap_gan_nhat
from .phac import hachure


def ban_do_muc(rgb, khoi=15, c=10):
    import cv2
    xam = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    xam = cv2.bilateralFilter(xam, 7, 12, 3)
    xam = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(xam)
    xam = cv2.bilateralFilter(xam, 5, 12, 2)
    muc = cv2.adaptiveThreshold(xam, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, khoi, c) == 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(muc.astype(np.uint8), connectivity=8)
    k = rgb.shape[0] / 720.0
    giu = (st[:, cv2.CC_STAT_AREA] >= max(3, round(6 * k * k))) | (
        np.maximum(st[:, cv2.CC_STAT_WIDTH], st[:, cv2.CC_STAT_HEIGHT]) >= max(4, round(10 * k)))
    giu[0] = False
    return giu[lab]


@lru_cache(maxsize=8)
def phan_tich(file, rong, so_mau=6, mau_muc=(28, 28, 30), seed=7):
    """-> dict: ảnh nét (RGBA, scale RS), [polyline bảng tương đối tâm], bán kính,
    nhóm màu [(ảnh RGBA scale RS, [polyline bảng tương đối tâm])] theo thứ tự tô."""
    import cv2
    from scipy import ndimage
    from skimage.morphology import skeletonize
    goc = Image.open(file).convert("RGB")
    w = int(round(rong * RS))
    h = int(round(goc.height * w / goc.width))
    rgb = np.asarray(goc.resize((w, h), Image.LANCZOS))
    muc = ban_do_muc(rgb, khoi=max(15, (w // 70) | 1))
    dt = ndimage.distance_transform_edt(muc)
    r = float(np.percentile(dt[muc], 95)) if muc.any() else 2.0
    duong = [d for d in lan_xuong(skeletonize(muc), cat_gai=2 * r)
             if len(d) == 1 or np.hypot(*np.diff(d, axis=0).T).sum() >= 4 * RS]
    duong = sap_gan_nhat([lam_muot(don_gian(d, 0.8), 1) if len(d) > 2 else d for d in duong], (0, 0),
                         uu_tien=lambda p: p[1] + 0.6 * p[0])
    cx, cy = w / 2, h / 2
    net_bang = [np.column_stack(((d[:, 0] - cx) / RS, (d[:, 1] - cy) / RS)) for d in duong]
    a = Image.fromarray((muc * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))
    net_anh = Image.merge("RGBA", [Image.new("L", (w, h), v) for v in mau_muc] + [a])
    net_anh.info["scale"] = RS
    # nhóm màu Lab
    lab = cv2.cvtColor(cv2.bilateralFilter(rgb, 9, 75, 75), cv2.COLOR_RGB2LAB).reshape(-1, 3).astype(np.float32)
    rng = np.random.RandomState(seed)
    mau_thu = lab[rng.choice(len(lab), min(len(lab), 60000), replace=False)]
    cv2.setRNGSeed(seed)
    _, _, tam = cv2.kmeans(mau_thu, so_mau, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5),
                           3, cv2.KMEANS_PP_CENTERS)
    nhan = np.argmin(((lab[:, None, :] - tam[None]) ** 2).sum(-1), 1).reshape(h, w)
    thu_tu = np.argsort(-tam[:, 0])                                   # sáng trước, tối sau
    nhom = []
    for g in thu_tu:
        L, A, B = tam[g]
        if L > 232 and abs(A - 128) < 8 and abs(B - 128) < 8:           # nền gần trắng: để giấy
            continue
        m = ndimage.binary_opening(nhan == g, iterations=1)
        if m.sum() < 0.002 * w * h:
            continue
        alpha = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
        im = Image.merge("RGBA", [Image.fromarray(rgb[..., i]) for i in range(3)] + [alpha])
        im.info["scale"] = RS
        nho = ndimage.binary_dilation(m[::RS, ::RS], iterations=3)
        quet = hachure(nho, 0, 0, goc_do=-41, khoang=24)
        quet = [np.column_stack((q[:, 0] - cx / RS, q[:, 1] - cy / RS)) for q in quet]
        nhom.append((im, quet))
    return dict(net_anh=net_anh, net=net_bang, r=r / RS * 1.25 + 0.8, nhom=nhom)
