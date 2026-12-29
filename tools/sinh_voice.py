"""Tự sinh voice AI cho mọi khung của một video, từ kịch bản (GPU).

Engine duy nhất (bản D, chốt qua blind test 2026-12-08): G-OmniVoice (g-group-ai-lab/g-omnivoice)
CLONE giọng của bạn từ đoạn tham chiếu (mặc định giong_mau/da_xu_ly/giong_chon.txt; ref_text = .txt
cùng tên), num_step=32.

Dùng (một lệnh, không cần prompt):
  python tools/sinh_voice.py <ten>                 # hoặc video_<ten>
  python tools/sinh_voice.py <ten> --khung 3       # chỉ khung 3 (3 | 1-3 | 1,4,7)
  python tools/sinh_voice.py <ten> --takes 3       # sinh 3 bản/khung, giữ bản gần 3,5 tiếng/s nhất
  python tools/sinh_voice.py <ten> --giong giong_mau/da_xu_ly/mau_05.wav   # đổi tham chiếu
  --num-step N           số bước giải mã (mặc định 32)
  --ra <thư mục>         ghi ra thư mục khác thay vì video_<ten>/voice
  --force                sinh lại khung AI kể cả khi văn bản không đổi

Tự chạy bằng Python của tts_env/omnivoice/.venv; không đụng Python 3.9 render.
CẤM CPU: không có CUDA, hoặc mô hình không nằm trên GPU -> dừng.
Giấy phép G-OmniVoice: card ghi Apache-2.0 nhưng mô hình gốc k2-fsa/OmniVoice là CC-BY-NC -> chưa rõ cho
kênh kiếm tiền; bộ mã hoá âm thanh theo Boson Higgs Audio 2 Community License.

Quy tắc file trong video_<ten>/voice/ (core/pipeline.py đọc khung_NN.{wav,mp3,m4a,aac,flac,ogg},
ưu tiên .wav; thời lượng khung = độ dài voice + 0,35 s):
  - Giọng THU THẬT luôn thắng: khung_NN.{mp3,m4a,aac,flac,ogg}, hoặc khung_NN.wav không do script
    sinh ra, thì script không ghi đè. Nếu khung đó còn bản AI .wav thì gỡ bản AI để core dùng bản thu.
  - Bản AI: khung_NN.wav (48 kHz mono 16-bit, cắt lặng, RMS -20 dBFS, peak <= -1 dBFS),
    khung_NN_take_K.wav khi --takes > 1, van_ban_da_doc.txt (văn bản đã chuẩn hoá để soát),
    .cache_voice.json (băm văn bản + giọng: khung không đổi thì không sinh lại).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _tts_env import GOC, dam_bao_tts_env, utf8_stdout  # noqa: E402

dam_bao_tts_env()
utf8_stdout()

import argparse  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402
import subprocess  # noqa: E402
import threading  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402
import soundfile as sf  # noqa: E402

import loi_doc as ld  # noqa: E402
from dem_tieng import dem  # noqa: E402

SR = 48_000
NHIP = 3.5
KHOANG = (3.2, 3.8)
PAD = 0.35                       # core/pipeline.py: PAD
RMS_DICH, PEAK_TRAN = -20.0, -1.0
PHIEN_AM = GOC / "pronunciation.txt"
MO_HINH = "G-OmniVoice (g-group-ai-lab/g-omnivoice)"   # đổi chuỗi này = mất cache
GIONG_CHON = GOC / "giong_mau" / "da_xu_ly" / "giong_chon.txt"
LO_OMNI = 8                      # số đoạn mỗi lượt generate của OmniVoice (giữ VRAM thấp)
DUOI_THU = ("mp3", "m4a", "aac", "flac", "ogg")   # đuôi khác .wav mà core đọc

KHUNG_RE = re.compile(r"\(\s*(\d+)\s*,\s*(['\"]).*?\2\s*,\s*\w+\s*,\s*([\d.]+)")


# ── đọc kịch bản / video.py ──────────────────────────────────────────────────
doc_kich_ban = ld.doc_kich_ban


def doc_khung_video(path):
    """{số khung: thời lượng gốc} từ KHUNG trong video.py (đọc text, không import)."""
    if not path.is_file():
        return {}
    s = path.read_text(encoding="utf-8")
    i = s.find("CANH = [") if "CANH = [" in s else s.find("KHUNG")
    return {int(m.group(1)): float(m.group(3)) for m in KHUNG_RE.finditer(s[i:])} if i >= 0 else {}


def chon_khung(spec, co):
    if not spec:
        return sorted(co)
    ds = set()
    for phan in spec.split(","):
        a, _, b = phan.partition("-")
        ds.update(range(int(a), int(b or a) + 1))
    thieu = sorted(ds - set(co))
    if thieu:
        sys.exit(f"Kịch bản không có Voice cho khung: {thieu}")
    return sorted(ds)


# ── âm thanh ────────────────────────────────────────────────────────────────
def db(x):
    return 20 * np.log10(max(float(x), 1e-9))


def hau_ky(y, sr_vao=SR):
    import librosa
    y = np.asarray(y, np.float32)
    if len(y) == 0:
        return y, 0.0
    if sr_vao != SR:
        y = librosa.resample(y, orig_sr=sr_vao, target_sr=SR, res_type="soxr_hq")
    _, (a, b) = librosa.effects.trim(y, top_db=40, frame_length=1024, hop_length=256)
    y = y[max(0, a - int(0.04 * SR)): min(len(y), b + int(0.06 * SR))]
    y = y * 10 ** ((RMS_DICH - db(np.sqrt(np.mean(y ** 2)))) / 20)
    giam = max(0.0, db(np.max(np.abs(y))) - PEAK_TRAN)
    if giam:
        y = y * 10 ** (-giam / 20)
    from khu_click import clean
    y, cuts = clean(y)
    if cuts:
        print("Đã loại click cô lập khỏi giọng tổng hợp (giây):", cuts)
    return y.astype(np.float32), giam


def bam_file(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def do_dai(p):
    if p.suffix.lower() == ".wav":
        return sf.info(str(p)).duration
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


# ── GPU ─────────────────────────────────────────────────────────────────────
def kiem_tra_gpu():
    import torch
    if not torch.cuda.is_available():
        sys.exit("DỪNG: torch.cuda.is_available() = False — không có GPU CUDA. Cấm chạy TTS bằng CPU.")
    cap = torch.cuda.get_device_capability(0)
    print(f"GPU: {torch.cuda.get_device_name(0)} (sm_{cap[0]}{cap[1]}) · torch {torch.__version__} · CUDA {torch.version.cuda}")


class TheoDoiGPU(threading.Thread):
    """Lấy mẫu nvidia-smi trong lúc sinh để xác nhận GPU thực sự làm việc."""

    def __init__(self, chu_ky=0.25):
        super().__init__(daemon=True)
        self.chu_ky, self.dung, self.mau = chu_ky, threading.Event(), []

    def run(self):
        while not self.dung.is_set():
            try:
                r = subprocess.run(["nvidia-smi", "--query-gpu=utilization.gpu,memory.used",
                                    "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=5)
                self.mau.append(tuple(int(x) for x in r.stdout.strip().splitlines()[0].split(",")))
            except Exception:
                pass
            self.dung.wait(self.chu_ky)

    def ket_qua(self):
        self.dung.set()
        self.join(2)
        if not self.mau:
            return "nvidia-smi: không lấy được mẫu"
        u = [a for a, _ in self.mau]
        return (f"nvidia-smi: GPU util tối đa {max(u)} %, trung bình {sum(u) / len(u):.0f} %, "
                f"VRAM tối đa {max(m for _, m in self.mau)} MiB")


class EngineGOmni:
    """G-OmniVoice clone giọng. API (README/model card): OmniVoice.from_pretrained(repo, device_map="cuda:0",
    dtype=torch.float16); create_voice_clone_prompt(ref_audio, ref_text);
    generate(text=[...], language="vi", voice_clone_prompt=[...], num_step=N) -> list wav 24 kHz."""
    REPO = "g-group-ai-lab/g-omnivoice"

    def __init__(self, giong, num_step):
        if not giong:
            if not GIONG_CHON.is_file():
                sys.exit("Chưa có giọng tham chiếu: chạy `python tools/kiem_tra_mau.py` hoặc dùng --giong <wav>.")
            giong = GIONG_CHON.read_text(encoding="utf-8").strip()
        self.ref = Path(giong) if Path(giong).is_absolute() else GOC / giong
        txt = self.ref.with_suffix(".txt")
        if not self.ref.is_file() or not txt.is_file():
            sys.exit(f"Thiếu tham chiếu {self.ref} hoặc {txt} (ref_text).")
        self.ref_text = txt.read_text(encoding="utf-8").strip()
        self.num_step = num_step
        h = hashlib.sha256(self.ref.read_bytes() + self.ref_text.encode()).hexdigest()
        self.id = f"{MO_HINH}|ref:{h}|step:{num_step}"
        self.old_id = self.id
        self.ref_audio = str(self.ref)
        # Work on a float copy. Never rewrite the speaker's reference or transcript.
        from khu_click import clean
        if self.ref.suffix.lower() == ".wav" and sf.info(self.ref).samplerate == SR:
            samples, rate = sf.read(self.ref, always_2d=True, dtype="float32")
            samples, edits = clean(samples)
            if edits:
                self.ref_audio = (np.ascontiguousarray(samples.T), rate)
                self.id += "|ref_clean:" + hashlib.sha256(samples.tobytes()).hexdigest()
                print("Đã lọc click trên bản tham chiếu trong RAM (giây):", edits)
        self.nhan = f"AI clone ({self.ref.stem})"

    def nap(self):
        os.environ.setdefault("USE_HUB_KERNELS", "NO")   # transformers 5: hub kernels cần Triton (không có trên Windows)
        import torch
        from omnivoice import OmniVoice
        self.model = OmniVoice.from_pretrained(self.REPO, device_map="cuda:0", dtype=torch.float16)
        dev = next(self.model.parameters()).device
        if dev.type != "cuda":
            sys.exit(f"DỪNG: G-OmniVoice không nằm trên GPU ({dev}).")
        self.prompt = self.model.create_voice_clone_prompt(ref_audio=self.ref_audio, ref_text=self.ref_text)
        return f"{MO_HINH} · {dev} · num_step={self.num_step} · tham chiếu {self.ref.name}"

    def sinh(self, texts):
        out = []
        for i in range(0, len(texts), LO_OMNI):
            lo = texts[i:i + LO_OMNI]
            out += self.model.generate(text=lo, language="vi", voice_clone_prompt=[self.prompt] * len(lo),
                                       num_step=self.num_step)
        return out, self.model.sampling_rate

    def dong(self):
        del self.model


# ── main ────────────────────────────────────────────────────────────────────
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", nargs="?", help="tên video: <ten> | video_<ten>")
    ap.add_argument("--khung", help="3 | 1-3 | 1,4,7 (mặc định: tất cả)")
    ap.add_argument("--takes", type=int, default=1)
    ap.add_argument("--giong", help="wav tham chiếu (mặc định giong_mau/da_xu_ly/giong_chon.txt)")
    ap.add_argument("--num-step", type=int, default=32, help="số bước giải mã (mặc định 32)")
    ap.add_argument("--ra", help="thư mục ra (mặc định video_<ten>/voice)")
    ap.add_argument("--loi-v2", action="store_true", help="Bật mốc lời v2 kể cả với kịch bản cũ")
    ap.add_argument("--force", action="store_true", help="sinh lại khung AI kể cả khi cache khớp")
    ap.add_argument("--reuse-only-existing", action="store_true",
                    help="Giữ WAV có cache khớp, chỉ sinh khung còn thiếu. Dừng khi có file khác.")
    a = ap.parse_args()

    if not a.video:
        ap.error("thiếu tên video")

    vdir = ld.project_folder(a.video, GOC)
    voices = doc_kich_ban(vdir / "script.txt")
    if not voices:
        sys.exit("Không tách được lời voice (cần '### Khung NN' + dòng '**Voice:**').")
    ds = chon_khung(a.khung, voices)
    takes = max(1, a.takes)
    eng = EngineGOmni(a.giong, a.num_step)

    ra = Path(a.ra) if a.ra else vdir / "voice"
    ra = ra if ra.is_absolute() else GOC / ra
    ra.mkdir(parents=True, exist_ok=True)

    bang = ld.tu_dien(PHIEN_AM, vdir / "pronunciation.txt")
    loi = {k: ld.tach(v, bang) for k, v in voices.items()}
    from shorts_v3.address import address_errors
    issue = next(address_errors(vdir, voice=loi), None)
    if issue:
        sys.exit(f"V3_ADDRESS: {issue[0].name}, {issue[1]}. Sửa thành mình – bạn hoặc lược đại từ trước khi thu.")
    van_ban = {k: row["tts"] for k, row in loi.items()}
    with open(ra / "van_ban_da_doc.txt", "w", encoding="utf-8") as f:
        for k in sorted(van_ban):
            f.write(f"### Khung {k:02d}\n{loi[k]['hien_thi']}\n→ {van_ban[k]}\n\n")

    cache_p = ra / ".cache_voice.json"
    cache = json.loads(cache_p.read_text(encoding="utf-8")) if cache_p.is_file() else {}
    cache = {k: (v if isinstance(v, dict) else {"key": v, "wav": None}) for k, v in cache.items()}

    def khoa(k, identity=None):
        return hashlib.sha256(f"{identity or eng.id}|{takes}|{van_ban[k]}".encode()).hexdigest()

    def khop(k, w):
        c = cache.get(str(k), {})
        if c.get("key") == khoa(k):
            return True
        # Keep previously aligned takes only when both the original key
        # (text, reference, settings) and the actual audio still match.
        return (eng.old_id != eng.id and c.get("key") == khoa(k, eng.old_id)
                and w.is_file() and c.get("wav") == bam_file(w))

    def la_ban_ai(k):
        """khung_NN.wav hiện có là do script sinh (không phải bản thu thật)?"""
        w, c = ra / f"khung_{k:02d}.wav", cache.get(str(k))
        return w.is_file() and c is not None and c.get("wav") in (None, bam_file(w))

    def go_ban_ai(k):
        for p in [ra / f"khung_{k:02d}.wav", *ra.glob(f"khung_{k:02d}_take_*.wav")]:
            p.unlink(missing_ok=True)
        cache.pop(str(k), None)

    nguon = {}                     # k -> ("thu" | "ai" | "cache", file, ghi chú)
    can = []
    for k in ds:
        w = ra / f"khung_{k:02d}.wav"
        khac = [ra / f"khung_{k:02d}.{e}" for e in DUOI_THU if (ra / f"khung_{k:02d}.{e}").is_file()]
        if a.reuse_only_existing and (khac or a.force or (w.exists() and
                (not khop(k, w) or cache[str(k)].get("wav") != bam_file(w)))):
            sys.exit(f"VOICE_CONFLICT {k}: giữ nguyên giọng hiện có, kiểm tra cache và lời.")
        if khac:
            if la_ban_ai(k):
                go_ban_ai(k)
                nguon[k] = ("thu", khac[0], "đã gỡ bản AI .wav")
            else:
                nguon[k] = ("thu", khac[0], "")
        elif w.is_file() and not la_ban_ai(k):
            nguon[k] = ("thu", w, "")
        elif a.force or not khop(k, w) or not w.is_file():
            can.append(k)
        else:
            nguon[k] = ("cache", w, "")
    if [k for k in ds if nguon.get(k, ("",))[0] == "thu"]:
        print(f"Giữ giọng thu thật, không sinh AI cho khung: {[k for k in ds if nguon.get(k, ('',))[0] == 'thu']}")

    if can:
        kiem_tra_gpu()
        t0 = time.time()
        mo_ta = eng.nap()
        print(f"Nạp mô hình: {time.time() - t0:.1f} s · {mo_ta}")
        texts = [van_ban[k] for k in can for _ in range(takes)]
        gpu = TheoDoiGPU()
        gpu.start()
        t0 = time.time()
        wavs, sr_vao = eng.sinh(texts)
        t_sinh = time.time() - t0
        print(gpu.ket_qua())
        tong = sum(len(w) for w in wavs) / sr_vao
        print(f"Sinh {len(texts)} đoạn, {tong:.1f} s audio trong {t_sinh:.1f} s · RTF {t_sinh / max(tong, 1e-9):.3f}")

        i = 0
        for k in can:
            ung = []
            for j in range(1, takes + 1):
                y, giam = hau_ky(wavs[i], sr_vao)
                i += 1
                toc = dem(van_ban[k]) / max(len(y) / SR, 1e-9)
                if takes > 1:
                    sf.write(str(ra / f"khung_{k:02d}_take_{j}.wav"), y, SR, subtype="PCM_16")
                ung.append((abs(toc - NHIP), j, y, giam))
            _, j, y, giam = min(ung, key=lambda x: x[0])
            w = ra / f"khung_{k:02d}.wav"
            sf.write(str(w), y, SR, subtype="PCM_16")
            ghi = ", ".join(x for x in (f"take {j}" if takes > 1 else "",
                                         f"giảm {giam:.1f} dB chống clip" if giam >= 0.05 else "") if x)
            nguon[k] = ("ai", w, ghi)
            cache[str(k)] = {"key": khoa(k), "wav": bam_file(w)}
        eng.dong()
    cache_p.write_text(json.dumps(cache, indent=1), encoding="utf-8")

    for k, row in loi.items():
        w = ra / f"khung_{k:02d}.wav"
        c = cache.get(str(k), {})
        if (khop(k, w) and w.is_file() and c.get("wav") == bam_file(w)
                and not any(w.with_suffix("." + e).is_file() for e in DUOI_THU)):
            row.update(wav=c["wav"], key=c["key"], nguon="ai")
            if c.get("nhip"):
                row["nhip"] = c["nhip"]
                if [u["toc"] for u in row["cum"]] != c["nhip"]["toc"]:
                    print(f"Khung {k}: tốc độ đã đổi, cần khôi phục gốc trước khi xử lý lại")
        else:
            row.update(wav=None, nguon="chua_xac_minh")
    bat_v2 = (a.loi_v2 or (vdir / "pronunciation.txt").is_file() or (ra / "moc_loi.json").exists()
              or any("{" in v for v in voices.values())
              or any(u["toc"] != 1 or "loai" in u or "ngon_ngu" in u for r in loi.values() for u in r["cum"]))
    ld.ghi(ra / "loi_doc.json", {"phien_ban": 2, "bat_moc": bat_v2,
                                 "khung": {f"{k:02d}": r for k, r in loi.items()}})

    # báo cáo
    goc = doc_khung_video(vdir / "video.py")
    ten_nguon = {"ai": eng.nhan, "cache": "AI (cache)", "thu": "thu thật"}
    print(f"\nThư mục: {ra}")
    print("| Khung | Nguồn | Số tiếng | Voice (s) | Tiếng/s | Khung thật (s) | KHUNG video.py (s) | Chênh (s) | Ghi chú |")
    print("|---|---|---|---|---|---|---|---|---|")
    ngoai = []
    for k in ds:
        loai, p, ghi = nguon[k]
        n = dem(van_ban[k])
        d = do_dai(p)
        toc = n / d
        that = d + PAD
        g = goc.get(k)
        if not (KHOANG[0] <= toc <= KHOANG[1]):
            ngoai.append(k)
            ghi = ", ".join(x for x in ("⚠ ngoài 3,2–3,8", ghi) if x)
        print(f"| {k:02d} | {ten_nguon[loai]} | {n} | {d:.2f} | {toc:.2f} | {that:.2f} | "
              f"{g if g is not None else '—'} | {f'{that - g:+.2f}' if g is not None else '—'} | {ghi} |")
    if ngoai:
        print(f"\nKhung ngoài khoảng 3,2–3,8 tiếng/s: {ngoai}. Chỉ báo (tốc độ chỉnh trong Camtasia); "
              "core tự co giãn hoạt hình theo độ dài voice.")
    return 0


if __name__ == "__main__":
    from gpu_lock import exclusive
    with exclusive():
        sys.exit(main())
