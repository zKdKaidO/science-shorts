"""Khung thử chất lượng hình của core (chỉ đo, không sửa core).
Chạy từ gốc project:  python tests/reference_frame.py
Ra: test_frame.png, crop_*.png, so_lieu.json."""
import json, math, sys, time
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
RA = Path(sys.argv[1]).resolve() if __name__ == "__main__" and len(sys.argv) > 1 else HERE / "build"   # thư mục ghi kết quả
if __name__ == "__main__":
    RA.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(HERE.parent))
from core import engine as E
from core.engine import W, H, RS, RECT, add_glow, circle, line, planet, polyline, text, blit, wave
from core.gpu_renderer import Renderer
from core.khong_gian import Scene3, look_at
from core.luoi_3d import Mesh3D
from core.the_chu import chip, formula_card, phu_de, ribbon
from geometry.hinh_hoc import arrow3d, box_mesh, sphere_mesh

TUYEN_TINH = (HERE.parent / "shaders" / "mau.glsl").exists()   # core sau đợt 1.4
TRANG = (0.78, 0.78, 0.78)          # dưới ngưỡng nén mềm 0.78 nên đo được độ phủ tuyến tính
GOC = (7, 30, 45)


def nen_phang(img, c=(0.0, 0.0, 0.0)):
    img.put(RECT, W / 2, H / 2, W, H, c, z=1)


def nen_gradient(img, c0=(0x05, 0x07, 0x0c), c1=(0x12, 0x18, 0x26), y0=0, y1=H, chua=None):
    """Gradient tối vẽ bằng các dải 2 px; màu truyền dạng số thực nên core mới là nơi làm tròn 8 bit."""
    for y in range(y0, y1, 2):
        if chua and chua[0] <= y < chua[1]:      # core luôn vẽ Mesh3D TRƯỚC mọi lớp 2D nên phải chừa chỗ
            continue
        k = (y + 1 - y0) / (y1 - y0)
        c = tuple((a + (b - a) * k) / 255 for a, b in zip(c0, c1))
        img.put(RECT, W / 2, y + 1, W, 2, c, z=1)


luoi = lru_cache(None)(lambda ten: {
    "cau": sphere_mesh(1.0, 48), "hop": box_mesh((1.5, 1.5, 1.5), 0.12),
    "ten": arrow3d((-1.1, -0.6, 0), (1.1, 0.6, 0), 0.06, 0.4, 0.17),
    "tam": box_mesh((3.0, 1.2, 0.02), 0.0)}[ten])


def xoay(rx, ry, rz, t, k=1.0):
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    R = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ \
        np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    M = np.eye(4, dtype=np.float32)
    M[:3, :3], M[:3, 3] = R * k, t
    return M


CAM = look_at((0, 0, 19), (0, 0, 0), 40)


def khung_tong(img, add, u, D):
    m, s3 = Mesh3D(CAM, 50, 90), Scene3(CAM, 50, 90)
    m.draw(luoi("cau"), xoay(0, 0, 0, (-2.3, -0.3, 0), 0.85), color=(0.36, 0.62, 0.88), metal=0.4)
    m.draw(luoi("hop"), xoay(0.45, 0.6, 0.0, (0.1, -0.3, 0), 0.8), color=(0.93, 0.50, 0.30), metal=0.4)
    m.draw(luoi("ten"), xoay(0, 0.2, 0, (2.2, -0.3, 0), 0.8), color=(1.25, 0.32, 0.30))
    nen_gradient(img, chua=(840, 1150))
    m.flush(img)
    for i, g in enumerate(GOC):
        c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
        for dx, w in ((0, 2), (45, 6)):
            x0, y0 = 60 + 330 * i + dx, 300 + dx
            line(img, (x0, y0), (x0 + 250 * c, y0 - 250 * s), TRANG, w)
    circle(img, (90, 420), 20, TRANG, 2)
    circle(img, (150, 420), 20, TRANG)
    circle(img, (860, 620), 300, TRANG, 3)
    wave(img, (60, 520), (520, 520), (0.55, 0.78, 0.78), 22, 14)
    polyline(img, [(60 + x, 610 + 26 * math.sin(x * 2 * math.pi / 18)) for x in range(0, 460, 2)], TRANG, 3)
    add_glow(add, 290, 420, 130, (0.5, 0.6, 0.9))
    planet(img, 420, 420, 46)
    s3.sphere((-2.3, -2.2, 0), 0.6, (0.36, 0.62, 0.88))
    s3.quads([[(-1.0, -2.7, 0), (0.6, -2.5, 0), (0.6, -1.7, 0), (-1.0, -1.9, 0)]], (0.9, 0.5, 0.3), two_sided=True)
    s3.strip([(1.1 + 0.05 * i, -2.2 + 0.35 * math.sin(i * 0.9), 0) for i in range(44)], (0.78, 0.7, 0.4), px=3)
    s3.flush(img)
    blit(img, chip("Lực từ làm lệch hướng", 44), 300, 1440)
    blit(img, ribbon("ĐIỆN TRƯỜNG & TỪ TRƯỜNG", 46), 540, 1590)
    blit(img, formula_card("F = qvB", 56, "độ lớn lực từ"), 820, 1440)
    blit(img, phu_de("Ánh sáng [khuếch tán]", 64), 540, 1740)
    blit(img, text("Chữ trần (engine.text): ngưỡng ẩm ướt", E.F_SB, 34), 540, 1855)


# ----------------------------------------------------------------- khung đo từng cạnh trên nền đen
def khung_canh(loai, goc):
    def f(img, add, u, D):
        t = math.radians(goc)
        if loai == "mesh":
            m = Mesh3D(CAM, 50, 90)
            m.draw(luoi("tam"), xoay(0, 0, t, (0, 0, 0), 1.2), color=(0.5, 0.5, 0.5))
            m.flush(img)
            return
        nen_phang(img)
        c, s = math.cos(t), math.sin(t)
        if loai == "line":                      # dây dày 200 px: đo đúng một mép trên
            line(img, (540 - 700 * c, 960 + 700 * s), (540 + 700 * c, 960 - 700 * s), TRANG, 200)
        if loai == "quad":
            P = [(x * c + y * s + 540, -x * s + y * c + 960) for x, y in ((-450, -150), (450, -150), (450, 150), (-450, 150))]
            img.quad(*P, TRANG)
    return f


def hang(fn):
    return dict(k=1, name="thu", fn=fn, D=1.0, frames=60, reference=1.0, fin=False, fout=False, voice=None, xfade=0.0)


def chup(r, fn, i=30):
    return np.frombuffer(bytes(r.frame(hang(fn), i)), np.uint8).reshape(H, W, 4)[:, :, :3].copy()


def chup_tb(r, fn, n=16):
    """Trung bình n khung của cảnh đứng yên, tắt hạt phim: khử nhiễu dither để đo hình học mép."""
    from core import design_tokens
    hat, design_tokens.GRAIN = getattr(design_tokens, "GRAIN", 0.0), 0.0
    a = np.mean([chup(r, fn, i).astype(float) for i in range(n)], axis=0)
    design_tokens.GRAIN = hat
    return a


def do_canh(a, goc, x0=480, x1=600):
    """Vị trí mép trên dưới-điểm-ảnh ở mỗi cột (tích phân độ phủ), so với đường thẳng khớp nhất."""
    g = a.astype(float).mean(2)
    if TUYEN_TINH:      # core pha màu trong tuyến tính: độ phủ tỉ lệ với ánh sáng, đổi ngược trước khi tích phân
        g = (g / 255) ** 1.04
        g = np.where(g <= 0.04045, g / 12.92, ((g + 0.055) / 1.055) ** 2.4)
    ys = []
    for x in range(x0, x1):
        cot = g[:, x]
        sang = np.nonzero(cot > 0.6 * cot.max())[0]
        y = sang[0]
        nen, dac = cot[y - 8:y - 4].mean(), cot[y + 5:y + 9].mean()
        ys.append(y + 5 - ((cot[y - 4:y + 5] - nen) / (dac - nen)).sum())
    ys = np.array(ys)
    xs = np.arange(len(ys))
    k = np.polyfit(xs, ys, 1)
    lech = ys - np.polyval(k, xs)
    bac = np.abs(np.diff(ys)) > 0.08                  # mép nhảy sang nấc mới
    vt = np.nonzero(bac)[0]
    dai = np.diff(vt) if len(vt) > 2 else np.array([1])
    muc = len(np.unique(np.round(ys - np.floor(ys), 2)))
    return dict(goc=goc, lech_max_px=round(float(np.abs(lech).max()), 3), lech_rms_px=round(float(lech.std()), 3),
                bac_thang_dai_nhat_px=int(dai.max()), so_nac_phu=int(muc))


def dem_muc(a, x=540, y0=0, y1=H):
    cot = a[y0:y1, x].astype(int)
    xam = np.round(cot @ np.array([0.2126, 0.7152, 0.0722]), 3)
    doi = np.nonzero(np.any(np.diff(cot, axis=0) != 0, axis=1))[0]
    dai = np.diff(np.concatenate([[0], doi, [y1 - y0]]))
    return dict(mau_khac_nhau=len(np.unique(cot, axis=0)), muc_xam=len(np.unique(np.round(xam))),
                muc_moi_kenh=[len(np.unique(cot[:, c])) for c in range(3)],
                dai_mau_rong_nhat_px=int(dai.max()), dai_mau_trung_binh_px=round(float(dai.mean()), 1))


def crop8(a, cx, cy, ten, n=48):
    x, y = max(0, int(cx - n / 2)), max(0, int(cy - n / 2))
    Image.fromarray(a[y:y + n, x:x + n]).resize((n * 8, n * 8), Image.NEAREST).save(RA / ("crop_%s.png" % ten))


def main():
    RA.mkdir(exist_ok=True)
    kq = dict(RS=RS)
    with Renderer(motion_samples=3) as r:
        kq["GL_RENDERER"] = r.device
        assert "nvidia" in r.device.lower() or "geforce" in r.device.lower()
        a = chup(r, khung_tong)
        Image.fromarray(a).save(RA / "test_frame.png")
        for ten, x, y in (("day_7do", 185, 285), ("day_30do", 500, 235), ("day_45do", 830, 195), ("song_ngan", 200, 520),
                          ("vong_tron_20", 90, 420), ("scene3_cau", 0, 0), ("chu_chip", 190, 1440), ("chu_ribbon", 300, 1590),
                          ("chu_tran", 330, 1855), ("phu_de", 260, 1740)):
            if ten != "scene3_cau":
                crop8(a, x, y, ten)
        X, Y, Z = CAM.p((-2.3, -0.3, 0)); R = CAM.px(0.85, Z)
        crop8(a, X + R * math.cos(1.9), Y - R * math.sin(1.9), "canh_cau_mesh")
        X, Y, Z = CAM.p((-2.3, -2.2, 0)); R = CAM.px(0.6, Z)
        crop8(a, X + R * math.cos(1.9), Y - R * math.sin(1.9), "canh_cau_scene3")
        X, Y, Z = CAM.p((2.2, -0.3, 0))
        crop8(a, X, Y, "mui_ten_mesh")
        kq["canh"] = {}
        for loai in ("line", "quad", "mesh"):
            kq["canh"][loai] = [do_canh(chup_tb(r, khung_canh(loai, g)), g) for g in GOC]
        g = chup(r, lambda img, add, u, D: nen_gradient(img))
        kq["gradient_de_bai"] = dem_muc(g)
        n = chup(r, lambda img, add, u, D: None)
        kq["nen_mac_dinh"] = dem_muc(n)
        Image.fromarray(np.clip((n.astype(int) - n.min((0, 1))) * 9, 0, 255).astype(np.uint8)).save(RA / "nen_mac_dinh_x9.png")
        Image.fromarray(np.clip((g.astype(int) - g.min((0, 1))) * 9, 0, 255).astype(np.uint8)).save(RA / "gradient_x9.png")

        # đường cong màu ra / màu vào
        vao = (0.2, 0.5, 0.78, 0.9, 1.0, 1.25, 1.5, 2.0)
        cong = {}
        for v in vao:
            p = chup_tb(r, lambda img, add, u, D: nen_phang(img, (v, 0.32, 0.30)))[900:1000, 500:600].reshape(-1, 3).mean(0)
            cong[str(v)] = [round(float(c), 1) for c in p]
        kq["do_ra_theo_kenh_R"] = cong
        b = chup_tb(r, lambda img, add, u, D: (nen_phang(img), img.put(RECT, 540, 960, 540, 960, (1, 1, 1), 0.5, z=1))[1])
        kq["trang_alpha_0.5_tren_den"] = [round(float(c), 1) for c in b[900:1000, 500:600].reshape(-1, 3).mean(0)]
        # viền chữ: chữ trắng trên nền trắng phải vô hình; nếu tối đi là do rìa chữ bị nhân alpha hai lần
        t = chup_tb(r, lambda img, add, u, D: (nen_phang(img, TRANG), blit(img, text("Ngưỡng", E.F_B, 90, (199, 199, 199)), 540, 960))[1])
        kq["chu_cung_mau_nen"] = dict(nen=round(float(t[500, 540, 0]), 1), toi_nhat=round(float(t[860:1060, 200:880, 0].min()), 1), sang_nhat=round(float(t[860:1060, 200:880, 0].max()), 1))
        t = t.round().astype(np.uint8)
        vung = t[860:1060, 200:880, 0].astype(int)
        cy, cx = np.unravel_index(vung.argmin(), vung.shape)
        crop8(np.clip((t.astype(int) - 150) * 4, 0, 255).astype(np.uint8), cx + 200, cy + 860, "vien_chu_cung_mau_nen_x4")

        for mau in (3, 1):
            r.motion_samples = mau
            for ten, ham in (("rgba", r.frame), ("yuv", r.frame_yuv)):
                ham(hang(khung_tong), 0)
                t0 = time.perf_counter()
                for i in range(30):
                    ham(hang(khung_tong), i)
                kq["ms_khung_mb%d_%s" % (mau, ten)] = round((time.perf_counter() - t0) / 30 * 1000, 2)
    (RA / "so_lieu.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(kq, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
