"""Ảnh và đoạn phim cục bộ đã kiểm quyền. Chỉ chuẩn bị clip một lần, ngoài hàm cảnh."""
from functools import lru_cache
from math import isfinite
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageOps

from .engine import W, H, FPS, blit, ease_io, fade_win, size_of
from .the_chu import ghi_nguon


def chuan_bi_clip(src, folder, start, duration, *, fps=30, crop=False):
    """FFmpeg → clip_<tên>/0001.jpg… Giữ trọn hình, hoặc cắt giữa khi crop=True."""
    src, folder = Path(src), Path(folder)
    if not src.is_file():
        raise FileNotFoundError(src)
    if folder.exists():
        raise FileExistsError(folder)
    if not folder.name.startswith("clip_") or not folder.name[5:]:
        raise ValueError("Dùng thư mục mới clip_<tên> trong build/")
    if not all(map(isfinite, (start, duration, fps))) or start < 0 or min(duration, fps) <= 0:
        raise ValueError("Cần mốc đầu không âm, thời lượng và fps dương")
    mode = "increase" if crop else "decrease"
    fit = f"crop={W}:{H}" if crop else f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2"
    vf = (f"fps={fps},scale=trunc(iw*sar/2)*2:ih,setsar=1,"
          f"scale={W}:{H}:force_original_aspect_ratio={mode}:force_divisible_by=2,{fit},setsar=1")
    folder.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=folder.parent) as tmp:
        frames = Path(tmp) / "frames"
        frames.mkdir()
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-protocol_whitelist", "file",
                        "-ss", str(start), "-i", str(src.resolve()), "-t", str(duration), "-an",
                        "-vf", vf, "-pix_fmt", "yuvj420p", "-q:v", "2",
                        str(frames / "%04d.jpg")], check=True)
        if not (frames / "0001.jpg").is_file():
            raise ValueError("Không có hình trong khoảng đã chọn")
        frames.rename(folder)


@lru_cache(maxsize=8)
def _load(path, mtime, focus):
    with Image.open(path) as src:
        if focus is None:  # frame đã được FFmpeg chuẩn bị
            im = src.convert("RGBA")
        else:
            cx, cy = focus
            if not (0 <= cx <= 1 and 0 <= cy <= 1):
                raise ValueError("Tâm cắt ảnh nằm trong [0, 1]")
            src.draft("RGB", (4000, 4000))
            im = ImageOps.exif_transpose(src)
            w, h = im.size
            k = min(w / W, h / H)
            x = min(max(0, cx*w - k*W/2), w - k*W)
            y = min(max(0, cy*h - k*H/2), h - k*H)
            im = im.resize((W, H), Image.LANCZOS, box=(x, y, min(w, x+k*W), min(h, y+k*H))).convert("RGBA")
    im.info["scale"] = 1
    return im


@lru_cache(maxsize=16)
def _count(folder, mtime):
    n = len(list(folder.glob("*.jpg")))
    if not n:
        raise FileNotFoundError(f"Thiếu chuỗi JPG trong {folder}")
    return n


def tu_lieu(img, anh, credit, x=540, y=790, scale=1., *, alpha=1.):
    """Ghép ảnh đã nạp và nguồn cùng độ hiện. Giữ API của template."""
    if not credit.strip():
        raise ValueError("Cần nguồn gọn và ghi công trong build/CREDIT.txt, title.txt")
    blit(img, anh, x, y, alpha, scale)
    tag = ghi_nguon(credit)
    w, _ = size_of(tag)
    blit(img, tag, 90 + min(790, w)/2, 1160, alpha, min(1., 790/w))


def _show(img, path, credit, u, t0, t1, zoom, pan, fade, focus):
    z0, z1 = zoom
    dx, dy = pan
    if (not all(map(isfinite, (u, t0, t1, z0, z1, dx, dy, fade)))
            or t1 <= t0 or fade < 0 or min(z0, z1) < 1):
        raise ValueError("Cần t1 > t0, fade ≥ 0 và zoom ≥ 1")
    if not t0 <= u < t1:
        return 0.
    p = ease_io((u-t0)/(t1-t0))
    z = z0 + (z1-z0)*p
    alpha = ease_io(fade_win(u, t0, t1, min(fade, (t1-t0)/2))) if fade else 1.
    path = Path(path)
    im = _load(path, path.stat().st_mtime_ns, focus)
    # Giới hạn lia theo phần dư sau zoom để không hở mép.
    def center(length, distance):
        margin = length*(z-1)/2
        return length/2 + max(-margin, min(margin, distance*(p-.5)))
    tu_lieu(img, im, credit, center(W, dx), center(H, dy), z, alpha=alpha)
    return alpha


def anh(img, path, u, t0, t1, *, credit, focus=(.5, .5), zoom=(1., 1.08), pan=(0, 0), fade=.3):
    """Ảnh cắt 9:16 quanh focus (tỷ lệ), pan tính bằng pixel, thời gian bằng giây."""
    return _show(img, path, credit, u, t0, t1, zoom, pan, fade, tuple(focus))


def clip(img, folder, u, t0, t1, *, credit, fps=30, toc=1., zoom=(1., 1.), pan=(0, 0), fade=.3):
    """Phát theo u, fps lúc chuẩn bị và tốc độ toc. Giữ hình cuối khi hết clip."""
    if not all(map(isfinite, (fps, toc))) or min(fps, toc) <= 0:
        raise ValueError("fps và toc phải dương")
    folder = Path(folder)
    if t0 <= u < t1:
        # Giữ glob("*.jpg") cả khi thiếu thư mục để preflight nhận diện lỗi clip.
        n = _count(folder, folder.stat().st_mtime_ns if folder.is_dir() else None)
        # Không trộn hai khung nguồn ở điểm cắt. Lia và độ mờ vẫn theo u.
        elapsed = max(0., round(u * FPS) / FPS - t0)
        i = min(n, 1 + int(elapsed*fps*toc + 1e-9))
        folder = folder / f"{i:04d}.jpg"
    return _show(img, folder, credit, u, t0, t1, zoom, pan, fade, None)
