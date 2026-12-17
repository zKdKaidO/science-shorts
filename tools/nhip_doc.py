"""Áp dụng một lần trên giọng AI đã căn và có biên mẫu được duyệt."""
import subprocess
import numpy as np
import argparse
import shutil
import tempfile
from pathlib import Path
from scipy.io import wavfile

if __package__:
    from . import loi_doc as ld
else:
    import loi_doc as ld

SR = 48000


def keo(x, a, b, toc):
    """Biên mẫu đã duyệt trên PCM16 mono. Trả PCM mới và độ dài thực của đoạn."""
    if x.ndim != 1 or x.dtype != np.int16 or not 1 < toc <= 1.10:
        raise ValueError("Cần mono PCM16 và 1 < toc <= 1.10")
    pad, fade = 2880, 720
    if not pad <= a < b <= len(x) - pad or b - a < SR // 4:
        raise ValueError("Thiếu lề hoặc cụm quá ngắn")
    y = x.astype(np.float32) / 32768
    for i in (a, b):
        if np.max(np.abs(y[i-pad:i+pad])) > 0.01:
            raise ValueError("Chưa xác nhận khoảng lặng ở biên")
    if np.max(np.abs(y[a:b])) < 0.01:
        raise ValueError("Không thấy tiếng trong cụm")
    cmd = ["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "pipe:0",
           "-af", f"rubberband=tempo={toc}:pitch=1:formant=preserved", "-f", "f32le", "pipe:1"]
    buf = subprocess.run(cmd, input=y[a-pad:b+pad].tobytes(), stdout=subprocess.PIPE, check=True)
    cut = round(pad / toc)
    z = np.frombuffer(buf.stdout, dtype="<f4")[cut:-cut].copy()
    if abs(len(z) - (b-a)/toc) > SR * .005 or not np.isfinite(z).all() or np.max(np.abs(z)) >= 1:
        raise ValueError("Độ dài hoặc mức tín hiệu bất thường")
    f = np.linspace(0, 1, fade)
    z[:fade] = z[:fade]*f + y[a:a+fade]*(1-f)
    z[-fade:] = z[-fade:]*(1-f) + y[b-fade:b]*f
    return np.concatenate([x[:a], np.rint(z * 32768).clip(-32768, 32767).astype(np.int16), x[b:]]), len(z)


def doi_giay(t, doan):
    """Mốc gốc -> mốc thật sau các đoạn (đầu, cuối, độ dài mới) tính bằng mẫu."""
    s, delta = t * SR, 0
    for a, b, m in doan:
        if s < a:
            break
        if s < b:
            return (a + delta + (s - a)*m/(b-a))/SR
        delta += m - (b - a)
    return (s + delta)/SR


def xu_ly(vd, k, duyet):
    """Chỉ thay WAV AI đã xác minh, theo danh sách biên mẫu được duyệt trên WAV gốc."""
    vd = Path(vd)
    num = f"{k:02d}"
    w = vd / ("khung_" + num + ".wav")
    paths = [vd / n for n in (".cache_voice.json", "loi_doc.json", "moc_loi.json", "moc_chu.json")]
    before = {p: ld.bam(p) for p in paths}
    cache, loi, moc, chu = map(ld.doc, paths)
    c, l, r = cache[str(k)], loi["khung"][num], moc["khung"][num]
    digest = ld.bam(w)
    if (l.get("nguon") != "ai" or not isinstance(c, dict) or not c.get("key")
            or l.get("key") != c["key"] or any(obj.get("wav") != digest for obj in (c, l, r))
            or l["tts"] != r["tts"] or l["cum"] != r["cum"]
            or r.get("chu_sha256") != ld.bam_chu(chu[num])):
        raise ValueError("Không xác minh được nguồn AI, mốc hoặc WAV")
    speeds = [u["toc"] for u in l["cum"]]
    cfg = dict(goc=duyet["wav"], bien=duyet["bien"], toc=speeds, bo_xu_ly="rubberband-p1-formant-v1")
    if c.get("nhip") or l.get("nhip"):
        if c.get("nhip") == l.get("nhip") == cfg and digest == c.get("wav_sau_nhip"):
            return False
        raise ValueError("Đã chỉnh nhịp, cần khôi phục gốc trước")
    if digest != cfg["goc"] or not l["tach_ok"] or r["tin_cay"] != "cao" or r["thap"]:
        raise ValueError("Cần mốc tin cậy trên đúng bản gốc")
    if num not in ld.moc(vd):
        raise ValueError("Thiếu mốc")
    need = {str(i) for i, u in enumerate(l["cum"]) if u["toc"] > 1}
    if not need or set(cfg["bien"]) != need:
        raise ValueError("Duyệt đúng các cụm cần tăng tốc (chỉ số từ 0)")
    rate, x = wavfile.read(w)
    if rate != SR:
        raise ValueError("Cần WAV 48 kHz")
    pieces, spans, last = [], [], 0
    for i, u in enumerate(l["cum"]):
        if str(i) not in need:
            continue
        a, b = cfg["bien"][str(i)]
        j = u["nhom"]
        words = r["hien_thi"]
        label, t0, t1 = words[j]
        if (label != u["hien_thi"] or not last <= a <= t0*SR < t1*SR <= b
                or (j and words[j-1][2]*SR > a) or (j+1 < len(words) and words[j+1][1]*SR < b)):
            raise ValueError("Biên không khớp cụm đã căn")
        y, m = keo(x, a, b, u["toc"])
        pieces.extend([x[last:a], y[a:a+m]])
        spans.append((a, b, m))
        last = b
    pieces.append(x[last:])
    for group in (r["hien_thi"], chu[num]):
        for word in group:
            word[1:3] = [doi_giay(t, spans) for t in word[1:3]]
    r.update(doi_mau=spans, chu_sha256=ld.bam_chu(chu[num]))
    parent = vd / "goc_truoc_nhip"
    parent.mkdir(exist_ok=True)
    backup = Path(tempfile.mkdtemp(prefix=num + "-" + digest + "-", dir=parent))
    for p in [w] + paths:
        shutil.copyfile(p, backup / p.name)
    with tempfile.TemporaryDirectory(dir=vd) as tmp:
        new = Path(tmp) / w.name
        wavfile.write(new, SR, np.concatenate(pieces))
        h = ld.bam(new)
        for obj in (c, l, r):
            obj.update(wav=h, nhip=cfg)
        c.update(wav_sau_nhip=h, ban_goc=backup.name)
        for p, data in zip(paths, (cache, loi, moc, chu)):
            ld.ghi(new.parent / p.name, data)
        before[w] = digest
        if any(ld.bam(p) != h0 or ld.bam(backup / p.name) != h0 for p, h0 in before.items()):
            raise ValueError("Tệp thay đổi khi xử lý")
        try:
            for p in [w] + paths:
                (new.parent / p.name).replace(p)
        except Exception:
            for p in [w] + paths:
                shutil.copyfile(backup / p.name, p)
            raise
    return True


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("voice", type=Path)
    ap.add_argument("khung", type=int)
    ap.add_argument("duyet", type=Path)
    a = ap.parse_args()
    print("Đã chỉnh nhịp" if xu_ly(a.voice, a.khung, ld.doc(a.duyet)) else "Đã xử lý trước đó")

