"""Render khung giữa của vài cảnh, gom cụm màu, đo tương phản chữ. Dùng:
python kiem_tra_tham_my/khung_video.py <thư mục chứa video cũ lấy từ tag luu-chu-de-cu>"""
import colorsys, importlib.util, json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).resolve().parent
GOC = HERE.parent
sys.path.insert(0, str(GOC))
from core import pipeline, the_chu
from core.engine import W, H, FPS
from core.gpu_renderer import Renderer
from core.pipeline import ENCODER

CHON = [(Path(sys.argv[1]) / "video_song_dien_tu", (2, 5, 9)), (Path(sys.argv[1]) / "video_luc_tu_lorentz", (2, 4, 7)),
        (GOC / "du_an" / "video_kinh_roman", (3, 4, 6))]


def lum(c):
    c = np.asarray(c, float) / 255
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return c @ np.array([0.2126, 0.7152, 0.0722])


def cum(a, k=8):
    x = a[::4, ::4].reshape(-1, 3).astype(float)
    rng = np.random.RandomState(0)
    c = x[rng.randint(len(x))][None]
    for _ in range(k - 1):                                # khởi tạo k-means++ tất định
        d = ((x[:, None] - c[None]) ** 2).sum(2).min(1)
        c = np.vstack([c, x[rng.choice(len(x), p=d / d.sum())]])
    for _ in range(25):
        g = ((x[:, None] - c[None]) ** 2).sum(2).argmin(1)
        c = np.array([x[g == i].mean(0) if (g == i).any() else c[i] for i in range(k)])
    n = np.bincount(g, minlength=k) / len(x)
    ra = []
    for i in np.argsort(-n):
        r, gg, b = c[i] / 255
        h, l, s = colorsys.rgb_to_hls(r, gg, b)
        v = max(r, gg, b); hsv = 0 if v == 0 else (v - min(r, gg, b)) / v
        ra.append(("#%02x%02x%02x" % tuple(int(round(t)) for t in c[i]), round(100 * n[i], 1), round(hsv, 2), round(v, 2), round(h * 360)))
    return ra


def tuong_phan(a, hop):
    ra = []
    for x, y, w, h, im in hop:
        pad = 14
        z = a[max(0, int(y - h / 2 + pad)):int(y + h / 2 - pad), max(0, int(x - w / 2 + pad)):int(x + w / 2 - pad)].reshape(-1, 3)
        if len(z) < 200:
            continue
        L = lum(z)
        t = (np.percentile(L, 2) + np.percentile(L, 98)) / 2
        s, d = np.median(L[L > t]), np.median(L[L <= t])
        ra.append(round(float((s + 0.05) / (d + 0.05)), 1))
    return ra


def main():
    kq = {}
    with Renderer(motion_samples=3) as r:
        for thu_muc, cac in CHON:
            for m in ("canh_a", "canh_b", "the_gioi", "canh_c"):
                sys.modules.pop(m, None)
            sys.path.insert(0, str(thu_muc))
            sp = importlib.util.spec_from_file_location("v_" + thu_muc.name, thu_muc / "video.py")
            mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
            pipeline.configure(mod, thu_muc)
            rows = {x["k"]: x for x in pipeline.plan()}
            for k in cac:
                row = rows[k]
                the_chu.TRACE = []
                i = row["frames"] // 2
                a = np.frombuffer(bytes(r.frame(row, i)), np.uint8).reshape(H, W, 4)[:, :, :3].copy()
                hop = the_chu.TRACE[:max(1, len(the_chu.TRACE) // 3)]; the_chu.TRACE = None
                ten = "%s_%02d" % (thu_muc.name.replace("video_", ""), k)
                Image.fromarray(a).save(HERE / ("khung_%s.png" % ten))
                v = a[::2, ::2].reshape(-1, 3) / 255.0
                mx, mn = v.max(1), v.min(1)
                tho = float(((mx > 0.7) & ((mx - mn) / np.maximum(mx, 1e-6) > 0.75)).mean() * 100)
                kq[ten] = dict(mau=cum(a), tuong_phan=tuong_phan(a, hop), pt_bao_hoa_cao=round(tho, 2),
                               pt_toi=round(float((mx < 0.2).mean() * 100), 1))
            sys.path.remove(str(thu_muc))
        from core import timeline; timeline.CUES = {}
        # banding sau khi nén: nền mặc định đứng yên 1 giây, đúng tham số encode của pipeline
        row = dict(k=1, name="", fn=lambda img, add, u, D: None, D=1.0, frames=60, reference=1.0, fin=False, fout=False, voice=None, xfade=0.0)
        mp4 = HERE / "_nen.mp4"
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pixel_format", "yuv420p", "-color_range", "tv", "-colorspace", "bt709",
                              "-video_size", "%dx%d" % (W, H), "-framerate", "60", "-i", "pipe:0"] + ENCODER + [str(mp4)], stdin=subprocess.PIPE)
        for i in range(60):
            raw = bytes(r.frame_yuv(row, i)); p.stdin.write(raw)
        p.stdin.close(); p.wait()
        y0 = np.frombuffer(raw[:W * H], np.uint8).reshape(H, W)
        out = subprocess.run(["ffmpeg", "-v", "error", "-ss", "0.5", "-i", str(mp4), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], capture_output=True).stdout
        y1 = np.frombuffer(out[:W * H], np.uint8).reshape(H, W)
        kq["banding"] = dict(muc_Y_truoc=len(np.unique(y0)), muc_Y_sau=len(np.unique(y1)), lech_lon_nhat=int(np.abs(y0.astype(int) - y1).max()))
        Image.fromarray(np.clip((y1.astype(int) - y1.min()) * 12, 0, 255).astype(np.uint8)).save(HERE / "nen_sau_nen_x12.png")
        mp4.unlink()
    (HERE / "mau_video.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    for t, v in kq.items():
        print(t, json.dumps(v, ensure_ascii=False))


main()
