"""Kiểm tra và chuẩn hoá giọng mẫu làm tham chiếu clone giọng G-OmniVoice (bản D).

Dùng:  python cong_cu/kiem_tra_mau.py            (tự chạy bằng Python của tts_env)
       python cong_cu/kiem_tra_mau.py --khong-xu-ly   (chỉ báo cáo)

- Duyệt giong_mau/mau_XX.{wav,flac,m4a,mp3,ogg,aac} + mau_XX.txt (bản xử lý luôn là .wav).
- Báo: độ dài, sample rate, số kênh, RMS/peak (dBFS), nhiễu nền, SNR ước lượng, clip, thiếu .txt.
- Bản sao chuẩn hoá -> giong_mau/da_xu_ly/mau_XX.wav: mono, 48 kHz, cắt lặng đầu cuối,
  RMS -20 dBFS, peak <= -1 dBFS. KHÔNG sửa file gốc.
- Gợi ý 1–3 đoạn tốt nhất, ghi đoạn tốt nhất vào giong_mau/da_xu_ly/giong_chon.txt
  (sinh_voice.py dùng mặc định khi không có --giong).

Tham chiếu tốt: 3–10 s, sạch nhiễu, đọc đúng câu trong mau_XX.txt (dùng làm ref_text).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _tts_env import GOC, dam_bao_tts_env, utf8_stdout  # noqa: E402

dam_bao_tts_env()
utf8_stdout()

import argparse  # noqa: E402
import shutil  # noqa: E402

import numpy as np  # noqa: E402
import soundfile as sf  # noqa: E402

SR_MO_HINH = 48_000
RMS_DICH = -20.0          # dBFS
PEAK_TRAN = -1.0          # dBFS
DAI_MIN, DAI_MAX = 3.0, 8.0
THU_MUC = GOC / "giong_mau"
RA = THU_MUC / "da_xu_ly"


def db(x):
    return 20 * np.log10(max(float(x), 1e-9))


def khung_rms(y, sr, dai=0.05):
    n = max(1, int(sr * dai))
    m = len(y) // n
    if m == 0:
        return np.array([np.sqrt(np.mean(y ** 2) + 1e-12)])
    return np.sqrt(np.mean(y[: m * n].reshape(m, n) ** 2, axis=1) + 1e-12)


def cat_lang(y, sr, top_db=35, chua=0.08):
    import librosa
    _, (a, b) = librosa.effects.trim(y, top_db=top_db)
    a = max(0, a - int(chua * sr))
    b = min(len(y), b + int(chua * sr))
    return y[a:b]


DUOI = (".wav", ".flac", ".m4a", ".mp3", ".ogg", ".aac")
NEN = (".m4a", ".mp3", ".ogg", ".aac")   # định dạng nén mất dữ liệu


def doc_audio(path):
    """-> (mảng float32 [n, kênh], sr). WAV/FLAC qua soundfile, còn lại giải mã bằng ffmpeg."""
    if path.suffix.lower() in (".wav", ".flac"):
        return sf.read(str(path), dtype="float32", always_2d=True)
    import json
    import subprocess
    st = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
                                    "stream=sample_rate,channels", "-of", "json", str(path)],
                                   check=True, capture_output=True, text=True).stdout)["streams"][0]
    sr, ch = int(st["sample_rate"]), int(st["channels"])
    raw = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(path), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).copy(), sr


def phan_tich(wav):
    y, sr = doc_audio(wav)
    clip = int(np.sum(np.abs(y) >= 0.999))
    mono = y.mean(axis=1)
    r = khung_rms(mono, sr)
    nen = db(np.percentile(r, 10))
    tieng = db(np.percentile(r, 90))
    txt = wav.with_suffix(".txt")
    return dict(
        ten=wav.name, sr=sr, kenh=y.shape[1], dai=len(mono) / sr,
        rms=db(np.sqrt(np.mean(mono ** 2))), peak=db(np.max(np.abs(y))),
        nen=nen, snr=tieng - nen, clip=clip,
        txt=txt.read_text(encoding="utf-8").strip() if txt.is_file() else None,
        mono=mono,
    )


def xu_ly(p):
    import soxr
    y = p["mono"]
    if p["sr"] != SR_MO_HINH:
        y = soxr.resample(y, p["sr"], SR_MO_HINH, quality="VHQ")
    y = cat_lang(y, SR_MO_HINH)
    g = RMS_DICH - db(np.sqrt(np.mean(y ** 2)))
    y = y * 10 ** (g / 20)
    pk = db(np.max(np.abs(y)))
    if pk > PEAK_TRAN:
        y = y * 10 ** ((PEAK_TRAN - pk) / 20)
    return y.astype(np.float32)


def diem(p, dai_xl):
    """Điểm càng cao càng tốt (tham chiếu nhân bản giọng)."""
    s = min(p["snr"], 45) * 1.0                       # sạch
    if p["clip"]:
        s -= 25
    if dai_xl < DAI_MIN:
        s -= (DAI_MIN - dai_xl) * 10
    elif dai_xl > DAI_MAX:
        s -= min((dai_xl - DAI_MAX) * 2, 12)           # tham chiếu dài làm chậm và dễ lệch giọng
    if p["rms"] < -40:
        s -= 8                                         # quá nhỏ, khuếch đại kéo nhiễu
    if p["nen"] > -50:
        s -= (p["nen"] + 50) * 0.8                     # nhiễu nền to
    if p["txt"] is None:
        s -= 3
    return s


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--khong-xu-ly", action="store_true", help="chỉ báo cáo, không ghi da_xu_ly/")
    a = ap.parse_args()

    THU_MUC.mkdir(exist_ok=True)
    mau = sorted(p for p in THU_MUC.glob("mau_*") if p.suffix.lower() in DUOI)
    txt_le = sorted(t for t in THU_MUC.glob("mau_*.txt")
                    if not any(t.with_suffix(d).is_file() for d in DUOI))
    if not mau:
        print(f"Chưa có file mẫu trong {THU_MUC}. Xem giong_mau/HUONG_DAN_THU.md để thu.")
        return 1

    if not a.khong_xu_ly:
        RA.mkdir(exist_ok=True)
    print(f"{'file':<12} {'dài s':>6} {'SR':>6} {'kênh':>4} {'RMS':>6} {'peak':>6} "
          f"{'nền':>6} {'SNR':>5} {'clip':>5}  txt   ghi chú")
    kq = []
    for w in mau:
        p = phan_tich(w)
        ghi = []
        if p["clip"]:
            ghi.append(f"CLIP {p['clip']} mẫu")
        if p["snr"] < 25:
            ghi.append("nhiễu/ồn")
        if p["nen"] > -50:
            ghi.append("nền to")
        if p["rms"] < -40:
            ghi.append("quá nhỏ")
        if p["sr"] < 44_100:
            ghi.append("SR thấp")
        if w.suffix.lower() in NEN:
            ghi.append(f"nén {w.suffix[1:]}")
        dai_xl = p["dai"]
        if not a.khong_xu_ly:
            y = xu_ly(p)
            dai_xl = len(y) / SR_MO_HINH
            sf.write(str(RA / (w.stem + ".wav")), y, SR_MO_HINH, subtype="PCM_24")
            if p["txt"] is not None:
                shutil.copyfile(w.with_suffix(".txt"), RA / w.with_suffix(".txt").name)
        if dai_xl < DAI_MIN:
            ghi.append(f"ngắn ({dai_xl:.1f}s<3)")
        elif dai_xl > DAI_MAX:
            ghi.append(f"dài ({dai_xl:.1f}s) → nên cắt ≤ 8 s")
        print(f"{p['ten']:<12} {p['dai']:6.2f} {p['sr']:6d} {p['kenh']:4d} {p['rms']:6.1f} {p['peak']:6.1f} "
              f"{p['nen']:6.1f} {p['snr']:5.1f} {p['clip']:5d}  {'có ' if p['txt'] is not None else 'THIẾU'}  "
              f"{', '.join(ghi) or 'tốt'}")
        kq.append((diem(p, dai_xl), w.stem + ".wav", dai_xl))
    for t in txt_le:
        print(f"{t.name}: có .txt nhưng THIẾU file âm thanh")

    kq.sort(reverse=True)
    print("\nGợi ý giọng tham chiếu (tốt nhất trước):")
    for i, (s, ten, d) in enumerate(kq[:3], 1):
        print(f"  {i}. {ten}  (điểm {s:.0f}, {d:.1f}s sau xử lý)")
    if not a.khong_xu_ly:
        chon = RA / kq[0][1]
        (RA / "giong_chon.txt").write_text(chon.relative_to(GOC).as_posix() + "\n", encoding="utf-8")
        print(f"\nĐã chuẩn hoá vào {RA.relative_to(GOC)}/ (mono, 48 kHz, RMS {RMS_DICH:.0f} dBFS, peak ≤ {PEAK_TRAN:.0f} dBFS).")
        print(f"Giọng mặc định cho sinh_voice.py: {chon.relative_to(GOC).as_posix()} (sửa trong giong_chon.txt).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
