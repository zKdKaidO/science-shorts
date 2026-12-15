"""Đo dải màu và bitrate SAU encode h264 (đúng tham số pipeline.ENCODER).
python kiem_tra_tham_my/do_dai_mau.py <tên_ra.json>"""
import json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
import test_frame as tf
from core.engine import W, H
from core.gpu_renderer import Renderer
from core.pipeline import ENCODER
sys.path.insert(0, str(HERE.parent / "tests"))
import test_anh


def ma_hoa(r, fn, n, mp4):
    row = tf.hang(fn); row["D"] = n / 60; row["frames"] = n
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pixel_format", "yuv420p", "-color_range", "tv",
                          "-colorspace", "bt709", "-video_size", "%dx%d" % (W, H), "-framerate", "60", "-i", "pipe:0"]
                         + ENCODER + [str(mp4)], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(bytes(r.frame_yuv(row, i)))
    p.stdin.close(); p.wait()
    return mp4.stat().st_size * 8 / (n / 60) / 1e6


def giai_ma(mp4, t):
    out = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(mp4), "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(out, np.uint8).reshape(H, W, 3)


def do(a, x=540):
    m = tf.dem_muc(a, x)
    vung = a[:, 300:780].reshape(-1, 3)
    m["mau_khac_nhau_vung_480px"] = len(np.unique(vung, axis=0))
    return m


def main():
    kq = {}
    tmp = Path(tempfile.mkdtemp())
    with Renderer(motion_samples=3) as r:
        g = lambda img, add, u, D: tf.nen_gradient(img)
        kq["mbps_gradient"] = round(ma_hoa(r, g, 60, tmp / "g.mp4"), 2)
        kq["gradient_sau_encode"] = do(giai_ma(tmp / "g.mp4", 0.5))
        rows = test_anh.hang_cua_video(test_anh.lay_video_cu("video_song_dien_tu", tmp))
        from core import timeline; timeline.CUES = {}
        for k in (2, 9):
            row = dict(rows[k]); s = row["frames"] // 2
            fn = row["fn"]; D = row["D"]
            kq["mbps_song_dien_tu_%02d" % k] = round(ma_hoa(r, lambda img, add, u, _D, fn=fn, s=s, D=D: fn(img, add, u + s / 60, D), 120, tmp / ("v%d.mp4" % k)), 2)
    (HERE / sys.argv[1]).write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(kq, ensure_ascii=False))


main()
