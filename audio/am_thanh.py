"""HIỆU ỨNG ÂM THANH (SFX) — tự tổng hợp bằng numpy, không cần tải file, không lo bản quyền.

- Mọi tiếng tạo bằng toán học với seed cố định -> chạy lại ra đúng từng mẫu (deterministic).
- Muốn dùng tiếng của riêng bạn: đặt file trùng tên vào thư mục sfx\\ (ví dụ sfx\\ding.wav,
  sfx\\impact.mp3). File đó sẽ thay tiếng tự tạo (FFmpeg đổi về 48 kHz stereo một lần rồi cache).
- Âm lượng, mức hạ khi có giọng (ducking): design_tokens.py (SFX_GAIN, PAD_GAIN, DUCK, SFX_LEVEL).

Danh sách tiếng: pop, tick, whoosh, riser, impact, sub_drop, ding, shimmer, suck, zap, heartbeat, pad.
CPU: mỗi khung chỉ vài chục mili-giây numpy (rất nhẹ, chạy một lần, có cache).
"""

import math
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np

SR = 48000
ROOT = Path(__file__).resolve().parent
SFX_DIR = ROOT / "overrides"
NAMES = ("pop", "tick", "whoosh", "riser", "impact", "sub_drop", "ding", "shimmer", "suck", "zap", "heartbeat")


# ======================================================================  công cụ cơ bản
def _t(dur):
    return np.arange(int(round(dur * SR))) / SR


def _env(n, attack, decay):
    """Đường bao: lên nhanh (attack, giây) rồi tắt dần hàm mũ (decay, giây)."""
    t = np.arange(n) / SR
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    return a * np.exp(-np.maximum(0.0, t - attack) / max(decay, 1e-4))


def _band(x, lo, hi):
    """Lọc dải tần bằng FFT (dùng cho tiếng ngắn)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def _sweep(f0, f1, dur, curve=1.0):
    t = _t(dur)
    k = (t / max(dur, 1e-6)) ** curve
    f = f0 + (f1 - f0) * k
    return np.sin(2 * math.pi * np.cumsum(f) / SR)


def _stereo(x, pan=0.0):
    """pan: -1 trái … +1 phải (có thể là mảng để quét)."""
    p = (np.asarray(pan) + 1) * math.pi / 4
    return np.stack([x * np.cos(p), x * np.sin(p)], 1).astype(np.float32)


def _norm(x, peak=0.9):
    m = float(np.max(np.abs(x))) if len(x) else 0.0
    return x * (peak / m) if m > 1e-9 else x


# ======================================================================  các tiếng
def pop(pitch=1.0):
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    f = 950 * pitch * (1 - 0.35 * t / 0.09)
    x = np.sin(2 * math.pi * np.cumsum(f) / SR) * _env(n, 0.002, 0.025)
    x += 0.15 * _band(np.random.default_rng(1).normal(0, 1, n), 2000, 7000) * _env(n, 0.001, 0.006)
    return _stereo(_norm(x, 0.8))


def tick(pitch=1.0):
    n = int(0.03 * SR)
    rng = np.random.default_rng(int(pitch * 1000))
    x = _band(rng.normal(0, 1, n), 1800 * pitch, 6500) * _env(n, 0.0005, 0.004)
    x += 0.4 * np.sin(2 * math.pi * 2600 * pitch * np.arange(n) / SR) * _env(n, 0.0005, 0.003)
    return _stereo(_norm(x, 0.7))


def whoosh(dur=0.8, rise=True):
    n = int(dur * SR)
    rng = np.random.default_rng(7)
    noise = rng.normal(0, 1, n)
    out = np.zeros(n)
    chunks = 24
    edges = np.linspace(0, n, chunks + 1).astype(int)
    for i in range(chunks):          # bộ lọc quét tần số theo từng đoạn, nối mềm
        a, b = edges[i], edges[i + 1]
        k = i / (chunks - 1)
        lo = 250 + 1600 * (k if rise else 1 - k)
        seg_ = _band(noise[max(0, a - 512):min(n, b + 512)], lo, lo * 3.2)
        s0 = a - max(0, a - 512)
        out[a:b] = seg_[s0:s0 + (b - a)]
    env = np.sin(np.pi * np.clip(np.arange(n) / n, 0, 1)) ** 1.6
    pan = np.linspace(-0.7, 0.7, n)
    return _stereo(_norm(out * env, 0.75), pan)


def suck(dur=0.8):
    return whoosh(dur)[::-1].copy()


def riser(dur=1.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(3)
    noise = _band(rng.normal(0, 1, n), 400, 9000)
    tone = _sweep(180, 1100, dur, 2.2)
    env = (t / dur) ** 2.4
    x = (0.55 * noise + 0.5 * tone) * env
    x[-int(0.01 * SR):] *= np.linspace(1, 0, int(0.01 * SR))
    return _stereo(_norm(x, 0.7))


def impact(weight=1.0):
    dur = 1.4
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 32 + 60 * np.exp(-t / 0.08)
    body = np.sin(2 * math.pi * np.cumsum(f) / SR) * _env(n, 0.002, 0.42 * weight)
    rng = np.random.default_rng(11)
    crack = _band(rng.normal(0, 1, n), 120, 3500) * _env(n, 0.001, 0.05)
    x = np.tanh(1.6 * (body + 0.45 * crack))
    return _stereo(_norm(x, 0.95))


def sub_drop(dur=1.2):
    n = int(dur * SR)
    x = _sweep(95, 30, dur, 0.7) * _env(n, 0.01, dur * 0.45)
    return _stereo(_norm(x, 0.9))


def ding(pitch=1.0):
    dur = 2.2
    n = int(dur * SR)
    t = np.arange(n) / SR
    base = 880 * pitch
    x = np.zeros(n)
    for ratio, amp, dec in ((1.0, 1.0, 1.1), (2.0, 0.45, 0.6), (2.76, 0.30, 0.45), (5.40, 0.12, 0.25)):
        x += amp * np.sin(2 * math.pi * base * ratio * t) * _env(n, 0.003, dec)
    return _stereo(_norm(x, 0.7))


def shimmer(dur=1.4):
    n = int(dur * SR)
    rng = np.random.default_rng(21)
    x = np.zeros(n)
    for _ in range(int(40 * dur)):
        s = int(rng.uniform(0, n - 0.25 * SR))
        f = rng.uniform(2200, 6500)
        m = int(0.25 * SR)
        g = np.sin(2 * math.pi * f * np.arange(m) / SR) * _env(m, 0.004, 0.06)
        x[s:s + m] += g * rng.uniform(0.3, 1.0)
    x *= np.sin(np.pi * np.arange(n) / n) ** 0.7
    pan = np.sin(np.arange(n) / SR * 3.0) * 0.6
    return _stereo(_norm(x, 0.55), pan)


def zap(pitch=1.0):
    dur = 0.35
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 2400 * pitch * np.exp(-t / 0.08) + 180
    ph = 2 * math.pi * np.cumsum(f) / SR
    x = np.sign(np.sin(ph)) * 0.35 + np.sin(ph) * 0.65
    x = _band(x, 120, 9000) * _env(n, 0.001, 0.09)
    return _stereo(_norm(x, 0.6))


def heartbeat(strength=1.0):
    """Một nhịp tim "thịch-thịch" (trầm 50–60 Hz + hoạ âm cho loa điện thoại)."""
    dur = 0.7
    n = int(dur * SR)
    x = np.zeros(n)
    for off, amp in ((0.0, 1.0), (0.18, 0.7)):
        s = int(off * SR)
        m = int(0.22 * SR)
        t = np.arange(m) / SR
        f = 48 + 30 * np.exp(-t / 0.03)
        th = np.sin(2 * math.pi * np.cumsum(f) / SR) + 0.25 * np.sin(2 * math.pi * 2 * np.cumsum(f) / SR)
        x[s:s + m] += amp * th * _env(m, 0.004, 0.06)
    return _stereo(_norm(np.tanh(1.4 * x), 0.95 * strength))


GEN = dict(pop=pop, tick=tick, whoosh=whoosh, riser=riser, impact=impact, sub_drop=sub_drop, ding=ding,
           shimmer=shimmer, suck=suck, zap=zap, heartbeat=heartbeat)


@lru_cache(maxsize=16)
def _file(name):
    """Tiếng trong sfx\\ (nếu có) — đổi về 48 kHz stereo float32 bằng FFmpeg."""
    for ext in ("wav", "mp3", "ogg", "flac", "m4a", "aac"):
        p = SFX_DIR / f"{name}.{ext}"
        if p.exists():
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "2", "-ar",
                                  str(SR), "-"], check=True, capture_output=True).stdout
            return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    return None


@lru_cache(maxsize=128)
def sound(name, *args):
    """Mảng (n, 2) float32 của một tiếng. File trong sfx\\ được ưu tiên."""
    f = _file(name)
    if f is not None:
        return f
    if name not in GEN:
        raise ValueError("Không có âm '{}'. Danh sách: docs/api/audio.md".format(name))
    import inspect
    n_max = len(inspect.signature(GEN[name]).parameters)
    if len(args) > n_max:                       # tham số thừa (vd click(1.2)) -> bỏ qua, báo một lần
        _warn_once(name, n_max)
        args = args[:n_max]
    return GEN[name](*args)


_WARNED = set()


def _warn_once(name, n_max):
    if name not in _WARNED:
        _WARNED.add(name)
        print("Chú ý: âm '{}' nhận tối đa {} tham số — phần thừa bị bỏ qua.".format(name, n_max))


def custom_files():
    """Danh sách file người dùng đặt trong sfx\\ (để đưa vào chữ ký clip)."""
    if not SFX_DIR.exists():
        return []
    return sorted(p for p in SFX_DIR.iterdir() if p.suffix.lower().lstrip(".") in
                  ("wav", "mp3", "ogg", "flac", "m4a", "aac"))


def pad(n, start_sample, gain=1.0):
    """Nền trầm ấm liên tục theo thời gian CỦA CẢ VIDEO -> ghép clip không gãy sóng."""
    t = (start_sample + np.arange(n)) / SR
    lfo = 0.6 + 0.4 * np.sin(2 * math.pi * 0.07 * t)
    x = (np.sin(2 * math.pi * 55 * t) * 0.5 + np.sin(2 * math.pi * 82.4 * t) * 0.3
         + np.sin(2 * math.pi * 110.2 * t + 0.3 * np.sin(2 * math.pi * 0.2 * t)) * 0.25) * lfo
    return _stereo(x * 0.5 * gain)


# ======================================================================  dựng track cho một khung
def expand(events):
    """Mở rộng sự kiện dạng chuỗi: ("ticks", t0, t1, rate) -> nhiều tick; ("beats", t0, t1, bpm0, bpm1)."""
    out = []
    for ev in events:
        t, name, *args = ev
        if name == "ticks":
            t1, rate = args[0], args[1]
            k = 0
            while t + k / rate < t1:
                out.append((t + k / rate, "tick", 1.0 + 0.08 * ((k * 7) % 5)))
                k += 1
        elif name == "beats":
            t1, b0, b1 = args
            x = t
            while x < t1:
                out.append((x, "heartbeat"))
                f = (x - t) / max(t1 - t, 1e-6)
                x += 60.0 / (b0 + (b1 - b0) * f)
        else:
            out.append(ev)
    return out


def build_track(events, n, to_real, level, lead=0.04):
    """events: [(giây hoạt hình, tên, tham số...)] -> mảng (n, 2).
    to_real: hàm đổi giây hoạt hình -> giây thực trong clip (khớp co giãn theo giọng)."""
    buf = np.zeros((n, 2), np.float32)
    for ev in expand(events):
        t, name, *args = ev
        g = level.get(name, 1.0)
        if g is None or g <= 0:
            continue
        s = sound(name, *args)
        start = int(round((to_real(t) - lead) * SR))
        if start >= n:
            continue
        a = max(0, start)
        b = min(n, start + len(s))
        if b > a:
            buf[a:b] += s[a - start:b - start] * g
    return buf


def duck(voice, depth, thresh=0.02, attack=0.03, release=0.25):
    """Độ lợi cho SFX: giảm `depth` khi giọng đang nói (bám theo đường bao giọng)."""
    if voice is None or depth <= 0:
        return None
    e = np.abs(voice).max(1)
    win = int(0.03 * SR)
    e = np.convolve(e, np.ones(win) / win, "same")
    target = np.clip(e / thresh, 0, 1)
    # mượt hoá: lên nhanh (attack), xuống chậm (release) — làm theo khối 10 ms (vector hoá)
    blk = int(0.01 * SR)
    m = len(target) // blk + 1
    tb = np.array([target[i * blk:(i + 1) * blk].max() if i * blk < len(target) else 0 for i in range(m)])
    g = np.zeros(m)
    ka, kr = math.exp(-0.01 / attack), math.exp(-0.01 / release)
    for i in range(1, m):
        k = ka if tb[i] > g[i - 1] else kr
        g[i] = tb[i] + (g[i - 1] - tb[i]) * k
    g = np.repeat(g, blk)[:len(target)]
    return (1 - depth * g).astype(np.float32)[:, None]


def read_audio(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def write_wav(path, x):
    import wave
    y = np.clip(x, -1, 1)
    pcm = (y * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def impact_shake(u, t0, amp=9.0, dur=0.45):
    """Rung khung ngắn sau cú va (pixel), hàm thuần của thời gian -> deterministic."""
    d = u - t0
    if d < 0 or d > dur:
        return 0.0, 0.0
    k = (1 - d / dur) ** 2
    return amp * k * math.sin(d * 61.0), amp * 0.7 * k * math.sin(d * 47.0 + 1.3)


VIDEO_SEED = "demo"
BANG_AM = "dien_anh"
BIEN_TAU = True

def set_video(name, bank="dien_anh"):
    global VIDEO_SEED, BANG_AM
    VIDEO_SEED = str(name)
    BANG_AM = bank

# Nâng cấp thư viện 35 hiệu ứng, giữ tên 11 hiệu ứng cũ.
from .bo_sung import NEW_NAMES as _NEW_NAMES, GEN as _NEW_GEN
GEN.update(_NEW_GEN)
NAMES = tuple(GEN)

BANKS = {
    'giay_but': {'tone':.85,'reverb':.09},
    'ky_thuat_so': {'tone':1.0,'reverb':0.0},
    'dien_anh': {'tone':.95,'reverb':.14},
}


def _variant(waveform,name,t,seed_label):
    """Biến tấu cao độ/âm lượng/độ dài bằng seed ổn định (không dùng hash Python)."""
    import hashlib
    h=hashlib.sha256(('{}|{}|{:.6f}|{}'.format(VIDEO_SEED,seed_label,t,name)).encode()).digest()
    rng=np.random.default_rng(int.from_bytes(h[:8],'little'))
    pitch=rng.uniform(.97,1.03)
    gain=10**(rng.uniform(-1.5,1.5)/20)
    old=np.asarray(waveform)
    if len(old)<4:return old
    locations=np.arange(0,len(old)-1,pitch)
    idx=np.arange(len(old))
    return (np.column_stack([np.interp(locations,idx,old[:,j]) for j in range(2)])*gain).astype(np.float32)


def _apply_bank(wave):
    cfg=BANKS.get(BANG_AM,BANKS['dien_anh'])
    # Hậu kỳ âm thanh chạy một lần cho mỗi sự kiện, không ảnh hưởng GPU video.
    x=np.array(wave,dtype=np.float32,copy=True)
    if len(x)>10:
        tone=cfg.get('tone',1.0)
        if tone<.99:
            freqs=np.fft.rfftfreq(len(x),1/SR)
            multiplier=1.0/(1+(freqs/(6500*max(.5,tone)))**4)
            X=np.fft.rfft(x,axis=0)
            x=np.fft.irfft(X*multiplier[:,None],n=len(x),axis=0).astype(np.float32)
        # Reverb ngắn, không tạo bội âm gây rối.
        decay=cfg['reverb'];delay=int(.046*SR)
        if decay and len(x)>delay:
            x[delay:]+=decay*wave[:-delay]
    return x

# Giữ bản build_track cũ ở đây để mở rộng biến tấu mà không đổi API.
def build_track(events,n,to_real,level,lead=.04,seed_label=''):
    buf=np.zeros((n,2),np.float32)
    for ev in expand(events):
        t,name,*args=ev
        custom=args[-1] if args and isinstance(args[-1],dict) else {}
        if custom:args=args[:-1]
        if name.startswith('lib:') or name.startswith('lib?:'):
            # âm thật trong audio/library: giữ nguyên chất âm (không biến tấu, không qua bảng âm)
            from . import thu_vien_am
            gain=level.get('lib',0.5)*10**(custom.get('db',0.0)/20)
            if gain is None or gain<=0:continue
            s=thu_vien_am.am_sfx(name,VIDEO_SEED,seed_label,'{:.4f}'.format(t))
        else:
            gain=level.get(name,1.0)
            if gain is None or gain<=0:continue
            s=sound(name,*args)
            if BIEN_TAU and custom.get('bien_tau',True):s=_variant(s,name,t,seed_label)
            s=_apply_bank(s)
        start=int(round((to_real(t)-lead)*SR))
        if start>=n:continue
        a=max(0,start);b=min(n,start+len(s))
        if b>a:buf[a:b]+=s[a-start:b-start]*gain
    return buf
