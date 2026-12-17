"""Kiểm tra video có doodle (GPU NVIDIA bắt buộc):
 1. Thời gian: hàm khung (CPU, 61 mốc) và khung GPU (motion blur 3) <= 30 ms.
 2. Chồng chữ: hộp doodle (the_chu.TRACE "doodle:...") không giao hộp chữ/thẻ (cách nhau >= 6 px); mọi hộp
    nằm trong khung, cách mép >= 20 px. Chụp ở 25/50/75/97 % mỗi khung.
 3. Đầu bút: tay 2D giả (ảnh có chấm hồng ở đầu bút) — 10 mốc ngẫu nhiên đang vẽ nét, chấm lệch đầu nét <= 3 px.
    python examples/doodle/scripts/kiem_tra_doodle.py [doodle_demo]"""
import json
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

GOC = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(GOC))
from core import design_tokens, pipeline, the_chu  # noqa: E402
from core.engine import H, W, Layer  # noqa: E402
from core.gpu_renderer import Renderer  # noqa: E402
from core.ve_tay import bang, tay  # noqa: E402

LOI = []


def bao(ten, ok, chi_tiet=""):
    print(("✔ " if ok else "✘ ") + ten + (" — " + chi_tiet if chi_tiet else ""))
    if not ok:
        LOI.append(ten)


def nap(thu_muc):
    from core.projects import load_video
    pipeline.configure(load_video(thu_muc), thu_muc)
    return pipeline.plan()


def giao(a, b, le=6):
    ax0, ay0, ax1, ay1 = a[0] - a[2] / 2 - le, a[1] - a[3] / 2 - le, a[0] + a[2] / 2 + le, a[1] + a[3] / 2 + le
    bx0, by0, bx1, by1 = b[0] - b[2] / 2, b[1] - b[3] / 2, b[0] + b[2] / 2, b[1] + b[3] / 2
    return ax0 < bx1 and bx0 < ax1 and ay0 < by1 and by0 < ay1


def hop_that(d):
    """Hộp thẻ không tính bóng đổ: lấy vùng alpha >= 150 của ảnh thẻ (bóng mờ nhạt hơn)."""
    x, y, w, h, im = d
    if isinstance(im, str) or im is None:
        return d
    k = im.info.get("scale", 1)
    bb = Image.fromarray((np.asarray(im.getchannel("A")) >= 150).astype(np.uint8) * 255).getbbox()
    if not bb:
        return d
    x0, y0, x1, y1 = (v / k for v in bb)
    return (x - w / 2 + (x0 + x1) / 2, y - h / 2 + (y0 + y1) / 2, x1 - x0, y1 - y0, im)


def cat_khoanh(h, c):
    """Vòng khoanh (ellipse nội tiếp hộp h) có CẮT hộp chữ c không: lỗi khi góc hộp chữ vừa trong vừa ngoài."""
    rx, ry = h[2] / 2, h[3] / 2
    goc = [(c[0] + sx * c[2] / 2, c[1] + sy * c[3] / 2) for sx in (-1, 1) for sy in (-1, 1)]
    trong = [((x - h[0]) / rx) ** 2 + ((y - h[1]) / ry) ** 2 <= 1 for x, y in goc]
    return any(trong) and not all(trong)


def kiem_trace(rows):
    for row in rows:
        for k in (0.25, 0.5, 0.75, 0.97):
            u = row["reference"] * k
            the_chu.TRACE = []
            row["fn"](Layer(), Layer(), u, row["reference"])
            ds = [hop_that(d) for d in the_chu.TRACE]
            the_chu.TRACE = None
            hinh = [d for d in ds if isinstance(d[4], str) and d[4].startswith("doodle:")]
            chu = [d for d in ds if not (isinstance(d[4], str) and d[4].startswith("doodle:"))]
            for h in hinh:
                for c in chu:
                    loi = cat_khoanh(h, c) if h[4].endswith(":khoanh") else giao(h, c)
                    if loi:
                        bao("k{} {:.0f}%: hình {} chồng chữ".format(row["k"], k * 100, h[4]), False,
                            "hộp hình {} / chữ {}".format(tuple(round(v) for v in h[:4]),
                                                         tuple(round(v) for v in c[:4])))
            for d in ds:
                if d[0] - d[2] / 2 < 20 or d[0] + d[2] / 2 > W - 20 or d[1] - d[3] / 2 < 20 or d[1] + d[3] / 2 > H - 20:
                    bao("k{}: hộp ra sát mép khung".format(row["k"]), False, str(d[4])[:40])
    bao("chồng chữ / sát mép: {} khung × 4 mốc".format(len(rows)), not LOI)


def kiem_thoi_gian(r, rows):
    cpu = []
    for row in rows:
        for u in np.linspace(0, row["reference"], 61):
            t = time.perf_counter()
            row["fn"](Layer(), Layer(), float(u), row["reference"])
            cpu.append((time.perf_counter() - t) * 1000)
    gpu = []
    for row in rows:
        for k in (0.2, 0.4, 0.6, 0.8):
            i = int(row["frames"] * k)
            r.frame(row, i)
            t = time.perf_counter()
            r.frame(row, i)
            gpu.append((time.perf_counter() - t) * 1000)
    bao("thời gian hàm khung CPU: TB {:.1f} ms, max {:.1f} ms".format(np.mean(cpu), max(cpu)), max(cpu) <= 30)
    bao("thời gian khung GPU (mb3): TB {:.1f} ms, max {:.1f} ms".format(np.mean(gpu), max(gpu)), max(gpu) <= 30)
    return max(gpu)


def kiem_dau_but(rows):
    """Tay giả: hộp xám mờ + chấm hồng 6 px tâm ở đầu bút; so tâm chấm với đầu nét BangVe.but()."""
    with tempfile.TemporaryDirectory() as tmp:
        im = Image.new("RGBA", (300, 400), (120, 120, 120, 90))
        ImageDraw.Draw(im).ellipse((27, 27, 33, 33), fill=(255, 0, 255, 255))
        im.save(Path(tmp) / "tay.png")
        (Path(tmp) / "meta.json").write_text(json.dumps({"file": "tay.png", "dau_but": [30, 30], "ti_le": 1.0}))
        cu_dir, cu_tay = tay.THU_MUC, bang.TAY
        tay.THU_MUC, bang.TAY = Path(tmp), True
        tay.anh_tay.cache_clear()
        ghi = {}
        goc_xong = bang.BangVe.xong

        def xong(self):
            st = self.but()
            ghi["but"] = st
            return goc_xong(self)
        bang.BangVe.xong = xong
        rng = np.random.RandomState(3)
        lech = []
        try:
            with Renderer(motion_samples=1) as r:
                thu = 0
                while len(lech) < 10 and thu < 400:
                    thu += 1
                    row = rows[rng.randint(len(rows))]
                    i = rng.randint(row["frames"])
                    ghi.clear()
                    a = np.frombuffer(bytes(r.frame(row, i)), np.uint8).reshape(H, W, 4)[:, :, :3].astype(int)
                    st = ghi.get("but")
                    if not st or st[1] > 0.01:                 # chỉ lấy lúc bút đang chạm giấy
                        continue
                    m = (a[..., 0] > 200) & (a[..., 1] < 90) & (a[..., 2] > 200)
                    if m.sum() < 4:
                        continue
                    ys, xs = np.nonzero(m)
                    lech.append(float(np.hypot(xs.mean() - st[0][0] + 0.5, ys.mean() - st[0][1] + 0.5)))
        finally:
            tay.THU_MUC, bang.TAY = cu_dir, cu_tay
            bang.BangVe.xong = goc_xong
            tay.anh_tay.cache_clear()
    bao("đầu bút bám đầu nét: {} mốc, lệch max {:.2f} px".format(len(lech), max(lech) if lech else -1),
        len(lech) >= 10 and max(lech) <= 3.0)


def main():
    ten = sys.argv[1] if len(sys.argv) > 1 else "doodle_demo"
    rows = nap(GOC / "projects" / ten)
    design_tokens.GRAIN = 0.0
    kiem_trace(rows)
    with Renderer(motion_samples=3) as r:
        if "NVIDIA" not in r.device:
            raise SystemExit("Không phải GPU NVIDIA: " + r.device)
        kiem_thoi_gian(r, rows)
    kiem_dau_but(rows)
    print("KẾT QUẢ:", "ĐẠT" if not LOI else "{} lỗi".format(len(LOI)))
    sys.exit(1 if LOI else 0)


if __name__ == "__main__":
    main()
