"""Bảng mẫu ánh sáng × vật liệu (GPU): mỗi ô là vài vật dưới một bộ đèn, để duyệt bằng mắt.
    python tools/bang_mau_3d.py [--den studio,duoi_nuoc] [--vat vay_ca,nhua_cam] [--ra build/anh_sang/bang_mau.png]
Mỗi hàng = một bộ đèn; cột đầu là công thức cũ (đèn trắng, màu phẳng) để so sánh."""
import argparse
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))
from core.anh_sang import BO_DEN  # noqa: E402
from core.engine import H, W  # noqa: E402
from core.gpu_renderer import Renderer  # noqa: E402
from core.khong_gian import look_at  # noqa: E402
from core.luoi_3d import Mesh3D  # noqa: E402
from geometry.hinh_hoc import box_mesh, loft, sphere_mesh, cylinder_mesh  # noqa: E402

CA = loft(((-0.62, 0.0, 0, 0.02, 0.01), (-0.45, 0.0, 0, 0.10, 0.04), (-0.25, 0.01, 0, 0.18, 0.08),
           (0.0, 0.02, 0, 0.23, 0.11), (0.25, 0.02, 0, 0.21, 0.11), (0.45, 0.0, 0, 0.14, 0.09),
           (0.58, -0.02, 0, 0.05, 0.04), (0.6, -0.02, 0, 0.01, 0.01)), 32, 3)
QUE = loft(((-0.5, 0, 0, 0.02, 0.02), (-0.47, 0, 0, 0.12, 0.12), (-0.38, 0, 0, 0.19, 0.19), (-0.2, 0, 0, 0.2, 0.2),
            (0.2, 0, 0, 0.2, 0.2), (0.38, 0, 0, 0.19, 0.19), (0.47, 0, 0, 0.12, 0.12), (0.5, 0, 0, 0.02, 0.02)), 28, 2)


def T(v, k=1.0, ry=0.0, rx=0.0):
    c, s = math.cos(ry), math.sin(ry)
    m = np.array([[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1]], np.float32)
    c2, s2 = math.cos(rx), math.sin(rx)
    m = m @ np.array([[1, 0, 0, 0], [0, c2, -s2, 0], [0, s2, c2, 0], [0, 0, 0, 1]], np.float32)
    m[:3, :3] *= k
    m[:3, 3] = v
    return m


def hinh_cho(ten):
    """Hình đại diện hợp với vật liệu."""
    if ten in ("vay_ca",):
        return CA, 1.6, 0.5
    if ten in ("te_bao_xanh", "te_bao_vang"):
        return QUE, 1.6, 0.6
    if ten in ("vai_jean", "be_tong", "tuong_xuong", "mai_ton", "go", "bun", "nhua_cam", "nhua_trang", "nhua_xanh"):
        return box_mesh((0.9, 0.9, 0.9), bevel=0.08), 1.0, 0.6
    if ten in ("rong",):
        return cylinder_mesh(0.22, 1.5, 24), 0.7, 0.0
    return sphere_mesh(0.5, 48), 1.0, 0.0


def ve_o(den, vat):
    def fn(img, add, u, D):
        cam = look_at((0, 0.3, 6.4), (0, 0, 0), 38)
        m = Mesh3D(cam, 3, 12, anh_sang=den or None)
        if den:
            m.anh_sang(den, t=u + 2.0)
        n = len(vat)
        for i, ten in enumerate(vat):
            cot = 2 if n <= 6 else 3
            hang = (n + cot - 1) // cot
            x = (-0.6 + 1.2 * (i % 2)) if cot == 2 else (-0.78 + 0.78 * (i % 3))
            y = 1.75 - 3.5 * ((i // cot) + 0.5) / max(3, hang)
            mesh, k, ry = hinh_cho(ten)
            X = T((x, y, 0), k * (0.6 if cot == 2 else 0.42), ry=ry + 0.5, rx=0.35 if mesh is not CA else 0.0)
            if den:
                m.draw(mesh, xform=X, vat_lieu=ten)
            else:                                         # công thức cũ: màu "giữa" của vật liệu, đèn trắng
                from core.vat_lieu import vat_lieu, _uniform
                m.draw(mesh, xform=X, color=_uniform(vat_lieu(ten))["a_giua"], metal=vat_lieu(ten).kim)
        m.flush(img)
    return fn


def o(r, den, vat):
    row = {"k": 9999, "D": 1.0, "reference": 1.0, "frames": 60, "fn": ve_o(den, vat), "ten": "bang_mau",
           "fin": False, "fout": False}
    return np.frombuffer(bytes(r.frame(row, 0)), np.uint8).reshape(H, W, 4)[:, :, :3]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--den", default=",".join(BO_DEN))
    ap.add_argument("--vat", default="vay_ca,te_bao_xanh,vai_jean,nhua_cam,kim_loai_xuoc,hong_cau")
    ap.add_argument("--ra", default=str(GOC / "build" / "anh_sang" / "bang_mau.png"))
    a = ap.parse_args()
    dens = [""] + a.den.split(",")
    vat = a.vat.split(",")
    f = ImageFont.truetype(str(GOC / "assets/fonts" / "BeVietnamPro-ExtraBold.ttf"), 30)
    cot = []
    with Renderer(motion_samples=1) as r:
        if "NVIDIA" not in r.device:
            raise SystemExit("Không phải GPU NVIDIA: " + r.device)
        for den in dens:
            im = Image.fromarray(o(r, den, vat)).resize((W // 3, H // 3), Image.LANCZOS)
            ImageDraw.Draw(im).text((8, 6), den or "cũ (đèn trắng)", font=f, fill=(255, 80, 80))
            cot.append(np.asarray(im))
    Path(a.ra).parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.concatenate(cot, 1)).save(a.ra)
    print("xong:", a.ra, "| vật:", ", ".join(vat))


if __name__ == "__main__":
    main()
