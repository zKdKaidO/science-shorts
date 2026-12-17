"""So ảnh render hiện tại với ảnh chuẩn trong tests/fixtures/images/.

python -m pytest tests/test_anh.py -s             # in PSNR, % pixel lệch; ảnh khác biệt ở tests/build/
python -m pytest tests/test_anh.py -s --cap-nhat  # chấp nhận ảnh mới làm chuẩn

Ngưỡng 32 dB từ phép đo trước migration.
"""
import importlib.util
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CHUAN = ROOT / "tests" / "fixtures/images"
RA = ROOT / "tests" / "build"
NGUONG_PSNR = 32.0               # ví dụ 45.0 để đánh trượt khi hình lệch quá mức
KHUNG = (2, 5, 9)


def _nap(ten, path):
    spec = importlib.util.spec_from_file_location(ten, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def hang_cua_video():
    from core import pipeline
    from core.projects import load_video
    folder = ROOT / "tests/fixtures/waves"
    pipeline.configure(load_video(folder), folder)
    return {r["k"]: r for r in pipeline.plan()}


@pytest.fixture(scope="module")
def anh():
    """Render mọi khung một lần bằng GPU."""
    from core import design_tokens, timeline
    from core.engine import H, W
    from core.gpu_renderer import Renderer
    tf = _nap("test_frame", ROOT / "tests" / "reference_frame.py")
    try:
        r = Renderer(motion_samples=3)
    except RuntimeError as e:
        pytest.skip("Cần GPU NVIDIA: {}".format(e))
    ra = {}
    hat, design_tokens.GRAIN = getattr(design_tokens, "GRAIN", 0.0), 0.0   # hạt phim ngẫu nhiên theo thiết kế: tắt khi so ảnh
    with r:
        timeline.CUES = {}
        ra["khung_thu"] = tf.chup(r, tf.khung_tong)
        rows = hang_cua_video()
        for k in KHUNG:
            b = bytes(r.frame(rows[k], rows[k]["frames"] // 2))
            ra["song_dien_tu_%02d" % k] = np.frombuffer(b, np.uint8).reshape(H, W, 4)[:, :, :3].copy()
    timeline.CUES = {}
    design_tokens.GRAIN = hat
    return ra


def so_sanh(a, b):
    """(PSNR dB, % pixel có kênh lệch > 4/255, lệch lớn nhất)."""
    d = np.abs(a.astype(int) - b.astype(int))
    mse = float((d ** 2).mean())
    return (99.0 if mse == 0 else 10 * np.log10(255 ** 2 / mse)), float((d.max(2) > 4).mean() * 100), int(d.max())


@pytest.mark.parametrize("ten", ["khung_thu"] + ["song_dien_tu_%02d" % k for k in KHUNG])
def test_so_anh_chuan(anh, ten, request):
    chuan = CHUAN / ("truoc_%s.png" % ten)
    moi = anh[ten]
    if request.config.getoption("--cap-nhat"):
        CHUAN.mkdir(exist_ok=True)
        Image.fromarray(moi).save(chuan, optimize=True)
        print("\n{}: đã cập nhật ảnh chuẩn".format(ten))
        return
    assert chuan.exists(), "Chưa có ảnh chuẩn, chạy lại với --cap-nhat"
    cu = np.asarray(Image.open(chuan).convert("RGB"))
    assert cu.shape == moi.shape
    psnr, pt, lon = so_sanh(cu, moi)
    RA.mkdir(exist_ok=True)
    khac = np.clip(np.abs(cu.astype(int) - moi) * 8, 0, 255).astype(np.uint8)
    Image.fromarray(khac).save(RA / ("khac_%s_x8.png" % ten))
    Image.fromarray(moi).save(RA / ("moi_%s.png" % ten))
    print("\n{:<18} PSNR {:5.1f} dB | pixel lệch > 4/255: {:5.2f} % | lệch lớn nhất {}".format(ten, psnr, pt, lon))
    if NGUONG_PSNR is not None:
        assert psnr >= NGUONG_PSNR
