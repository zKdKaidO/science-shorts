"""Đường ống dựng video bằng GPU (kèm hiệu ứng âm thanh tự tổng hợp). Gọi qua: python render.py <video> --help

Dựng hình (OpenGL) + đổi màu YUV (shader) + nén (NVENC) đều trên GPU NVIDIA.
CPU chỉ tính vị trí các vật thể và chuyển dữ liệu khung hình sang FFmpeg."""

import argparse
from contextlib import contextmanager
from fractions import Fraction
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

import numpy as np
from PIL import Image
from .engine import ROOT as CORE_ROOT, W, H, FPS
from .timeline import real_time
from audio import am_thanh
from .design_tokens import DUCK, PAD_GAIN, SFX_GAIN, SFX_LEAD, SFX_LEVEL

ROOT = CORE_ROOT
THANH_PHAM = CORE_ROOT / "outputs"   # mp4 hoàn chỉnh của mọi video nằm chung ở đây
KHUNG = []
VISUAL_PROJECT = None
SFX = {}
VIDEO_NAME = "demo"
AUTO_SFX = True
AUTO_EVENTS = {}
ARCHIVE = None
NHAC = None          # nhạc nền từ thư viện (video.py: NHAC = {...}), None = không có
AM_THANH = None      # hệ âm thanh v2 (video.py: AM_THANH = {"phien_ban": 2, ...}), None = luồng cũ
from .design_tokens import GRAIN as GRAIN_MAC_DINH

def configure(config, directory):
    """Cấu hình video riêng, lõi không bị phụ thuộc video.py."""
    global KHUNG, SFX, VIDEO_NAME, ROOT, AUTO_SFX, ARCHIVE, NHAC, AM_THANH, VISUAL_PROJECT
    from . import timeline
    KHUNG = list(config.KHUNG)
    VISUAL_PROJECT = config if getattr(config, "KIEM_HINH", False) or hasattr(config, "BEATS") else None
    SFX = getattr(config, "SFX", {})
    NHAC = getattr(config, "NHAC", None)
    AM_THANH = getattr(config, "AM_THANH", None)
    AUTO_SFX = getattr(config, "TU_DONG_AM", True)
    timeline.CUES = getattr(config, "CUES", {})
    VIDEO_NAME = directory.name
    ROOT = directory
    from . import the_chu
    the_chu.VIDEO_DIR = directory
    archive = getattr(config, "ARCHIVE", None)
    ARCHIVE = (directory / archive) if archive else None
    am_thanh.set_video(directory.name, getattr(config, "BANG_AM", "dien_anh"))
    from . import design_tokens
    design_tokens.GRAIN = getattr(config, "GRAIN", GRAIN_MAC_DINH)   # video.py có thể đặt GRAIN = 0 để tắt hạt
    design_tokens.ap_dung_chu_de(getattr(config, "CHU_DE", None), getattr(config, "NEN", None))  # không có = bảng cũ
    design_tokens.ANH_SANG = getattr(config, "ANH_SANG", None)      # không có = chiếu sáng cũ

PAD = 0.35
EXTENSIONS = ("wav", "mp3", "m4a", "aac", "flac", "ogg")
ENCODER = [
    "-c:v",
    "h264_nvenc",
    "-preset",
    "p5",
    "-rc",
    "vbr",
    "-cq",
    "18",
    "-b:v",
    "0",
    "-pix_fmt",
    "yuv420p",
    "-colorspace",
    "bt709",
    "-color_primaries",
    "bt709",
    "-color_trc",
    "bt709",
]
FFMPEG = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-y"]


def voice_file(k, directory):
    return next(
        (p for ext in EXTENSIONS for p in [directory / f"khung_{k:02d}.{ext}"] if p.is_file()), None
    )


def probe(path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf8",
    )
    return json.loads(result.stdout)


def voice_duration(path):
    info = probe(path)
    stream = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if stream is None:
        raise ValueError(f"Không có audio trong {path}")
    # ffprobe rounds decimal seconds to six digits. At an exact frame boundary
    # rounding up by a fraction of a microsecond used to add a whole video frame.
    if (Path(path).suffix.lower() == ".wav" and isinstance(stream.get("duration_ts"), int)
            and stream.get("time_base")):
        duration = float(stream["duration_ts"] * Fraction(stream["time_base"]))
    else:
        duration = float(stream.get("duration") or info["format"]["duration"])
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError(f"Thời lượng âm thanh không hợp lệ: {path}")
    return duration


def plan(voices=None):
    if voices is None:
        voices = ROOT / "voice"
    rows = []
    for k, name, fn, default, fin, fout in KHUNG:
        voice = voice_file(k, voices)
        # A scene can reserve a listening or observation beat after the voice.
        tail = getattr(fn, "hold_after", PAD)
        if not math.isfinite(tail) or tail < 0:
            raise ValueError("Khoảng giữ hình không hợp lệ ở khung {}".format(k))
        duration = voice_duration(voice) + tail if voice else default
        frames = math.ceil(duration * FPS - 1e-9)
        rows.append(
            dict(
                k=k,
                name=name,
                fn=fn,
                D=frames / FPS,
                frames=frames,
                reference=default,
                fin=fin,
                fout=fout,
                voice=voice,
                # fin là số giây -> hoà tan từ khung trước (chuyển cảnh mượt, không về màn đen)
                xfade=float(fin) if (fin is not True and fin is not False) else 0.0,
            )
        )
    for prev, row in zip(rows, rows[1:]):
        if row["xfade"] > 0:
            row["prev"] = prev
    return rows


def parse_ids(values):
    chosen = set()
    for value in values:
        ends = value.split("-")
        if len(ends) > 2 or not all(x.isdigit() for x in ends):
            raise ValueError(f"Cảnh không hợp lệ: {value}")
        a, b = int(ends[0]), int(ends[-1])
        if not 1 <= a <= b <= len(KHUNG):
            raise ValueError(f"Cảnh ngoài khoảng 1–{len(KHUNG)}: {value}")
        chosen.update(range(a, b + 1))
    return sorted(chosen or range(1, len(KHUNG) + 1))


@contextmanager
def staging(path):
    """Use a private sibling file and publish only after FFmpeg succeeds."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(dir=path.parent, suffix=path.suffix)
    os.close(fd)
    temp = Path(name)
    try:
        yield temp
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def clip_path(out, row):
    return out / f"khung_{row['k']:02d}.mp4"


def prepare_audio(rows, out, use_sfx=True):
    """Tạo build/am_khung_XX.wav cho từng khung: giọng (nếu có) + SFX + nền, SFX tự hạ khi đang có giọng.
    Mốc SFX ghi theo giây hoạt hình gốc, được đổi sang giây thực (khớp co giãn theo giọng)."""
    out.mkdir(parents=True, exist_ok=True)
    global AUTO_EVENTS
    v2 = isinstance(AM_THANH, dict) and AM_THANH.get("phien_ban") == 2
    if use_sfx and AUTO_SFX and (not v2 or (AM_THANH.get("sfx") or {}).get("tu_dong")):
        from audio import tu_dong
        AUTO_EVENTS = tu_dong.collect(rows, SFX, enabled=True)
    else:
        AUTO_EVENTS = {}
    if v2:
        from audio.design import tron as tron_v2         # chỉ nạp khi video bật v2 (cần scipy)
        tron_v2.prepare_audio_v2(rows, out, AM_THANH, VIDEO_NAME, ROOT / "voice", SFX, AUTO_EVENTS, real_time,
                                 use_sfx, SFX_LEVEL, SFX_LEAD, SFX_GAIN, ROOT / "title.txt", FPS)
        return
    from audio import thu_vien_am
    thu_vien_am.DA_DUNG.clear()
    sizes = [row["frames"] * am_thanh.SR // FPS for row in rows]
    bed = None
    if use_sfx and NHAC:
        # nhạc nền liền mạch cho cả video, fade đầu/cuối, hạ nhẹ ở chỗ đổi khung; ducking dưới giọng ở từng khung
        bed, bai = thu_vien_am.nhac_nen(NHAC, [0] + list(np.cumsum(sizes)), VIDEO_NAME)
        print("Nhạc nền: {} ({})".format(bai["file"], bai["nguon"]), flush=True)
    offset = 0
    for row in rows:
        n = row["frames"] * am_thanh.SR // FPS
        voice = None
        if row["voice"]:
            v = am_thanh.read_audio(row["voice"])[:n]
            voice = np.zeros((n, 2), np.float32)
            voice[:len(v)] = v
        mix = np.zeros((n, 2), np.float32)
        if use_sfx:
            fx = am_thanh.build_track(SFX.get(row["k"], []) + AUTO_EVENTS.get(row["k"], []), n,
                                      lambda a, r=row: real_time(r, a), SFX_LEVEL, SFX_LEAD,
                                      seed_label=str(row["k"])) * SFX_GAIN
            if bed is None:                                    # có nhạc nền thì tắt nền trầm tổng hợp
                fx += am_thanh.pad(n, offset, PAD_GAIN)
            last = row["k"] == KHUNG[-1][0]
            if last:                                           # nền tắt dần ở cuối video
                fx *= np.clip(np.linspace(row["D"], 0, n) / 2.5, 0, 1)[:, None]
            g = am_thanh.duck(voice, DUCK)
            mix += fx * (g if g is not None else 1.0)
            if bed is not None:
                gm = am_thanh.duck(voice, thu_vien_am.do_duck(NHAC))
                mix += bed[offset:offset + n] * (gm if gm is not None else 1.0)
        if voice is not None:
            mix += voice
        peak = float(np.abs(mix).max()) if n else 0.0
        if peak > 0.98:
            mix *= 0.98 / peak
        path = out / f"am_khung_{row['k']:02d}.wav"
        am_thanh.write_wav(path, mix)
        row["audio"] = path
        offset += n
    if thu_vien_am.DA_DUNG:
        them = thu_vien_am.them_ghi_nguon(ROOT / "title.txt")
        if them:
            print("Đã thêm {} dòng ghi nguồn âm thanh vào title.txt".format(len(them)), flush=True)
        yt = thu_vien_am.chi_youtube()
        if yt:
            print("CHÚ Ý: {} file chỉ được dùng trên YouTube (YouTube Audio Library): {}. Không đăng bản này lên TikTok/Reels."
                  .format(len(yt), ", ".join(yt)), flush=True)


def audio_input(row):
    if row.get("audio"):
        return ["-i", str(row["audio"])]
    if row["voice"]:
        return ["-i", str(row["voice"])]
    return ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]


def render_clip(renderer, row, out):
    target = clip_path(out, row)
    before = time.perf_counter()
    pipe_time = 0.0
    with staging(target) as temp:
        cmd = (
            FFMPEG
            + [
                "-f",
                "rawvideo",
                "-pixel_format",
                "yuv420p",
                "-color_range",
                "tv",
                "-colorspace",
                "bt709",
                "-video_size",
                f"{W}x{H}",
                "-framerate",
                str(FPS),
                "-i",
                "pipe:0",
            ]
            + audio_input(row)
            + [
                "-map",
                "0:v:0",
                "-map",
                "1:a:0",
                "-af",
                "apad",
                "-ar",
                "48000",
                "-ac",
                "2",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
            ]
            + ENCODER
            + [
                "-t",
                f"{row['D']:.9f}",
                "-metadata",
                "comment=" + row["signature"],
                "-movflags",
                "+faststart",
                str(temp),
            ]
        )
        with subprocess.Popen(cmd, stdin=subprocess.PIPE) as ff:
            try:
                for pixels in renderer.iter_yuv(row, range(row["frames"])):
                    t = time.perf_counter()
                    ff.stdin.write(pixels)
                    pipe_time += time.perf_counter() - t
                ff.stdin.close()
                if ff.wait():
                    raise RuntimeError(f"FFmpeg lỗi khi dựng cảnh {row['k']}: {ff.returncode}")
            except BaseException:
                ff.kill()
                raise
    elapsed = time.perf_counter() - before
    print(
        f"{target.name} | {row['frames']} frames | {elapsed:.2f}s | "
        f"{row['frames'] / elapsed:.1f} fps | pipe {pipe_time:.2f}s",
        flush=True,
    )


def signature(row, source_hash):
    h = source_hash.copy()
    h.update(str((row["k"], row["frames"], row["fin"], row["fout"])).encode())
    if row["voice"]:
        h.update(row["voice"].read_bytes())
    if row.get("audio"):                      # âm thanh đã trộn (SFX, giọng, âm lượng, file sfx\\)
        h.update(Path(row["audio"]).read_bytes())
    prev = row.get("prev")
    if prev is not None:      # khung hoà tan phụ thuộc cả độ dài khung trước
        h.update(str((prev["k"], prev["frames"])).encode())
    return "physics-gl-" + h.hexdigest()


def source_hash():
    h = hashlib.sha256()
    from core.projects import inputs
    for label, path in inputs(ROOT, CORE_ROOT):
        h.update(label.encode("utf8") + b"\0")
        h.update(path.stat().st_size.to_bytes(8, "big"))
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                h.update(chunk)
    return h


def reusable(out, row):
    path = clip_path(out, row)
    if path.exists():
        try:
            data = probe(path)
            return data["format"].get("tags", {}).get("comment") == row["signature"]
        except subprocess.CalledProcessError:
            pass
    return False


def join(out, rows, target):
    # Stream-copy video. Build a continuous AAC track at exact scene sample boundaries,
    # avoiding accumulation of AAC priming / packet padding at each scene change.
    with tempfile.TemporaryDirectory(dir=out) as scratch, staging(target) as temp:
        listing = Path(scratch) / "clips.ffconcat"
        listing.write_text(
            "ffconcat version 1.0\n"
            + "".join(f"file '../{clip_path(out, r).name}'\nduration {r['D']:.9f}\n" for r in rows),
            encoding="utf8",
        )
        cmd = FFMPEG + ["-copyts", "-f", "concat", "-safe", "0", "-i", str(listing)]
        filters = []
        for i, r in enumerate(rows, 1):
            cmd += audio_input(r)
            samples = r["frames"] * 48000 // FPS
            filters.append(
                f"[{i}:a:0]aresample=48000,aformat=channel_layouts=stereo,apad,"
                f"atrim=end_sample={samples},asetpts=PTS-STARTPTS[a{i}]"
            )
        chain = "".join(f"[a{i}]" for i in range(1, len(rows) + 1))
        filters.append(chain + f"concat=n={len(rows)}:v=0:a=1[audio]")
        subprocess.run(
            cmd
            + [
                "-filter_complex",
                ";".join(filters),
                "-map",
                "0:v:0",
                "-map",
                "[audio]",
                "-c:v",
                "copy",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-movflags",
                "+faststart",
                str(temp),
            ],
            check=True,
        )
    print(f"Đã ghép {target}", flush=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenes", nargs="*", help="Ví dụ: 3 hoặc 1-9")
    parser.add_argument("--preview", action="store_true", help="Xuất 4 ảnh PNG mỗi cảnh")
    parser.add_argument("--only", action="store_true", help="Chỉ xuất clip lẻ")
    parser.add_argument("--draft", action="store_true", help="Dựng nháp nhanh (30fps, RS=1 dự kiến)")
    parser.add_argument("--mb", type=int, default=3, choices=range(0,9), help="Số mẫu motion blur")
    parser.add_argument("--profile", action="store_true", help="Đo GPU bằng OpenGL timer query")
    parser.add_argument("--no-sfx", action="store_true", help="Không chèn hiệu ứng âm thanh (chỉ giọng)")
    parser.add_argument(
        "--output-root", type=Path, default=ROOT, help="Thư mục cha cho build/, build/preview/ và MP4"
    )
    args = parser.parse_args(argv)
    try:
        ids = parse_ids(args.scenes)
    except ValueError as exc:
        parser.error(str(exc))
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            parser.error(f"Thiếu {tool} trong PATH.")
    if not args.preview:
        check = subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True)
        if "h264_nvenc" not in check.stdout:
            parser.error("Không có h264_nvenc. Hãy cài bản FFmpeg hỗ trợ NVIDIA NVENC.")
    start = time.perf_counter()
    cpu = time.process_time()
    root = args.output_root.resolve()
    out = root / "build"
    rows = plan()
    selected = [r for r in rows if r["k"] in ids]
    part = selected if any("-" in a for a in args.scenes) else rows
    design = None
    if VISUAL_PROJECT is not None and ROOT != CORE_ROOT / "projects" / "template":
        from tools import visual_direction as direction
        release = (not (args.preview or args.draft or args.only)
                   and not any("-" in a for a in args.scenes) and root == ROOT.resolve())
        design = direction.prepare(ROOT, VISUAL_PROJECT, rows, out / "preview", not release)
    for r in selected:
        print(
            f"{r['k']:02d}  {r['D']:6.2f}s  {r['voice'].name if r['voice'] else '(thời lượng mặc định)'}  {r['name']}"
        )
    from .gpu_renderer import Renderer
    try:
        archive = ARCHIVE if ARCHIVE is not None and ARCHIVE.exists() else None
        if ARCHIVE is not None and archive is None:
            print('Chú ý: thiếu ảnh tư liệu {}; video vẫn dựng bình thường'.format(ARCHIVE))
        renderer_context = Renderer(args.profile, archive=archive,
                                    motion_samples=(0 if args.draft else args.mb))
    except Exception as exc:
        parser.error("Không thể khởi tạo GPU NVIDIA: {}".format(exc))
    with renderer_context as renderer:
        if args.preview:
            directory = out / "preview"
            directory.mkdir(parents=True, exist_ok=True)
            for r in selected:
                for pct in (15, 45, 75, 97):
                    pixels = renderer.frame(r, r["frames"] * pct // 100)
                    im = Image.frombuffer("RGBA", (W, H), pixels, "raw", "RGBA", 0, 1)
                    dest = directory / f"khung_{r['k']:02d}_{pct:02d}.png"
                    meta = None
                    if design and not args.draft:
                        from PIL.PngImagePlugin import PngInfo
                        meta = PngInfo()
                        meta.add_text("ss-design", design)
                        meta.add_text("ss-sample", dest.stem)
                    im.convert("RGB").save(dest, compress_level=3, pnginfo=meta)
            # Contact sheet: từ các frame GPU đã đọc về, PIL chỉ dùng tạo ảnh xem trước.
            pictures = sorted(directory.glob("khung_*.png"))
            if pictures:
                thumbs = []
                for picture in pictures:
                    with Image.open(picture) as pic:
                        thumbs.append(pic.convert("RGB").resize((162,288)))
                cols = 4
                sheet = Image.new("RGB", (cols*162, ((len(thumbs)+cols-1)//cols)*288), (16,20,32))
                for idx,thumb in enumerate(thumbs):
                    sheet.paste(thumb, ((idx%cols)*162, (idx//cols)*288))
                sheet.save(directory / "contact.jpg", quality=85)
            print(f"Đã xuất {4 * len(selected)} ảnh vào {directory}")
            if design and not args.draft and len(selected) == len(rows) and root == ROOT.resolve():
                key = direction.review_id(directory, [r["k"] for r in rows], design)
                print("Sau khi xem và đối chiếu với WAV, ghi nhận xét trong shot_plan.md dưới " +
                      direction.REVIEW + key)
        else:
            prepare_audio(rows, out, not args.no_sfx)
            digest = source_hash()
            for r in selected if args.only else part:
                r["signature"] = signature(r, digest)
                if r["k"] in ids or not reusable(out, r):
                    render_clip(renderer, r, out)
            if not args.only:
                if len(part) != len(KHUNG):
                    dich = out / f"video_khung_{ids[0]}-{ids[-1]}.mp4"
                elif args.draft or root != ROOT.resolve():
                    dich = out / (VIDEO_NAME + ".mp4")   # bản nháp không đè lên bản hoàn chỉnh
                else:
                    dich = THANH_PHAM / (VIDEO_NAME + ".mp4")
                join(out, part, dich)
        if args.profile:
            print("Profile seconds:", renderer.times)
    print(f"Total wall {time.perf_counter() - start:.2f}s | Python CPU {time.process_time() - cpu:.2f}s")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    main()
