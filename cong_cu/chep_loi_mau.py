"""Chép lời giọng mẫu bằng faster-whisper large-v3 (GPU, CUDA) và so với mau_XX.txt.

Dùng:  python cong_cu/chep_loi_mau.py        (tự chạy bằng Python của tts_env)
In bảng: file | câu mẫu | câu chép được | chữ thừa / thiếu / sai. Ghi kết quả vào
giong_mau/chep_loi.json. CẤM CPU: dừng nếu ctranslate2 không thấy GPU CUDA.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _tts_env import GOC, dam_bao_tts_env, utf8_stdout  # noqa: E402

dam_bao_tts_env()
utf8_stdout()

import difflib  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402
import time  # noqa: E402

THU_MUC = GOC / "giong_mau"
DUOI = (".wav", ".m4a", ".flac", ".mp3", ".ogg")


def nap_dll_cuda():
    """cuBLAS/cuDNN cho ctranslate2: dùng DLL đi kèm torch cu128 trong cùng venv."""
    try:
        import torch
        lib = Path(torch.__file__).parent / "lib"
        if lib.is_dir():
            os.add_dll_directory(str(lib))
            os.environ["PATH"] = str(lib) + os.pathsep + os.environ.get("PATH", "")
    except Exception:
        pass


def giai_ma(path):
    """ffmpeg -> float32 mono 16 kHz (tránh PyAV: av 19 lỗi với faster-whisper 1.2.1)."""
    import subprocess

    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(path), "-f", "f32le",
                          "-ac", "1", "-ar", "16000", "-"], check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def tach_chu(s):
    return [w for w in re.sub(r"[^\w\s-]", " ", s.lower()).replace("-", " ").split() if w]


def so_sanh(mau, chep):
    a, b = tach_chu(mau), tach_chu(chep)
    thua, thieu, sai = [], [], []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        if op == "insert":
            thua += b[j1:j2]
        elif op == "delete":
            thieu += a[i1:i2]
        elif op == "replace":
            sai.append(f"{' '.join(a[i1:i2])} → {' '.join(b[j1:j2])}")
    return thua, thieu, sai


def main():
    nap_dll_cuda()
    import ctranslate2
    n = ctranslate2.get_cuda_device_count()
    if n < 1:
        sys.exit("DỪNG: ctranslate2 không thấy GPU CUDA. Cấm chạy Whisper bằng CPU.")
    import torch
    print(f"GPU: {torch.cuda.get_device_name(0)} · ctranslate2 {ctranslate2.__version__} · CUDA devices {n}")

    from faster_whisper import WhisperModel
    t0 = time.time()
    model = WhisperModel("large-v3", device="cuda", compute_type="float16")
    print(f"Nạp large-v3 (float16, cuda): {time.time() - t0:.1f} s")

    files = sorted(p for p in THU_MUC.glob("mau_*") if p.suffix.lower() in DUOI)
    if not files:
        sys.exit(f"Không có file mẫu trong {THU_MUC}")
    kq = []
    for p in files:
        t0 = time.time()
        segs, info = model.transcribe(giai_ma(p), language="vi", beam_size=5, vad_filter=False,
                                      condition_on_previous_text=False)
        chep = " ".join(s.text.strip() for s in segs).strip()
        dt = time.time() - t0
        txt = p.with_suffix(".txt")
        mau = txt.read_text(encoding="utf-8").strip() if txt.is_file() else None
        d = dict(file=p.name, mau=mau, chep=chep, giay=round(info.duration, 2), sinh=round(dt, 2))
        if mau is not None:
            d["thua"], d["thieu"], d["sai"] = so_sanh(mau, chep)
        kq.append(d)
        print(f"  {p.name}: {info.duration:.1f}s audio, chép {dt:.2f}s")

    print("\n| File | Câu mẫu | Câu chép được | Thừa / thiếu / sai |")
    print("|---|---|---|---|")
    for d in kq:
        if d["mau"] is None:
            lech = "(không có .txt để so)"
        elif not (d["thua"] or d["thieu"] or d["sai"]):
            lech = "khớp"
        else:
            lech = "; ".join(x for x in (
                "thừa: " + ", ".join(d["thua"]) if d["thua"] else "",
                "thiếu: " + ", ".join(d["thieu"]) if d["thieu"] else "",
                "sai: " + ", ".join(d["sai"]) if d["sai"] else "") if x)
        print(f"| {d['file']} | {d['mau'] or '—'} | {d['chep']} | {lech} |")
    (THU_MUC / "chep_loi.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
