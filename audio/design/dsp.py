"""Khối xử lý tín hiệu dùng chung cho hệ âm thanh v2 (numpy + scipy, đã có trong môi trường render 3.9).

Chuyển từ Audio Lab 01 (bản B đã nghiệm thu), giữ nguyên thuật toán để tái tạo được bản B.
Mọi mảng âm là float32 (n, 2), 48 kHz.
"""
import math

import numpy as np
from scipy.signal import butter, fftconvolve, lfilter, resample_poly, sosfilt

from .. import thu_vien_am as TV

SR = 48000


def db(x):
    return 20 * math.log10(max(float(x), 1e-12))


def lufs(x):
    """Độ to tích hợp BS.1770 (hàm sẵn có của thu_vien_am)."""
    return TV.lufs_tich_hop(x)


def lufs_m_max(x):
    """Độ to tức thời (400 ms) lớn nhất."""
    return TV.lufs_tuc_thoi_max(x)


def true_peak_db(x):
    """Đỉnh thật xấp xỉ bằng lấy mẫu dư 4 lần (BS.1770 phụ lục 2)."""
    if len(x) == 0:
        return -120.0
    y = resample_poly(np.asarray(x, np.float64), 4, 1, axis=0)
    return db(np.abs(y).max())


# ---------------------------------------------------------------- EQ (RBJ cookbook) + lọc
def _biquad(kind, f0, q, gain_db=0.0):
    A = 10 ** (gain_db / 40)
    w = 2 * math.pi * f0 / SR
    c, s = math.cos(w), math.sin(w)
    al = s / (2 * q)
    if kind == "peak":
        b = [1 + al * A, -2 * c, 1 - al * A]
        a = [1 + al / A, -2 * c, 1 - al / A]
    elif kind == "highshelf":
        sq = 2 * math.sqrt(A) * al
        b = [A * ((A + 1) + (A - 1) * c + sq), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - sq)]
        a = [(A + 1) - (A - 1) * c + sq, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - sq]
    elif kind == "lowshelf":
        sq = 2 * math.sqrt(A) * al
        b = [A * ((A + 1) - (A - 1) * c + sq), 2 * A * ((A - 1) - (A + 1) * c), A * ((A + 1) - (A - 1) * c - sq)]
        a = [(A + 1) + (A - 1) * c + sq, -2 * ((A - 1) + (A + 1) * c), (A + 1) + (A - 1) * c - sq]
    else:
        raise ValueError("Kiểu EQ không hợp lệ: {} (peak | highshelf | lowshelf)".format(kind))
    return np.array(b) / a[0], np.array(a) / a[0]


def eq(x, kind, f0, q=0.707, gain_db=0.0):
    b, a = _biquad(kind, f0, q, gain_db)
    return lfilter(b, a, x, axis=0).astype(np.float32)


def hpf(x, f, order=2):
    return sosfilt(butter(order, f, "highpass", fs=SR, output="sos"), x, axis=0).astype(np.float32)


def lpf(x, f, order=2):
    return sosfilt(butter(order, f, "lowpass", fs=SR, output="sos"), x, axis=0).astype(np.float32)


# ---------------------------------------------------------------- đường bao, nén, ducking
def bao(x, blk_ms=5):
    """RMS theo khối -> (mảng khối, cỡ khối mẫu)."""
    blk = int(SR * blk_ms / 1000)
    m = len(x) // blk + 1
    p = np.zeros(m * blk)
    p[:len(x)] = (np.asarray(x, np.float64) ** 2).mean(1)
    return np.sqrt(p.reshape(m, blk).mean(1)), blk


def lam_muot(v, blk, attack, release):
    ka, kr = math.exp(-blk / SR / attack), math.exp(-blk / SR / release)
    g = np.empty_like(v)
    g[0] = v[0]
    for i in range(1, len(v)):
        k = ka if v[i] > g[i - 1] else kr
        g[i] = v[i] + (g[i - 1] - v[i]) * k
    return g


def mo_rong(gb, blk, n):
    """Khối -> mẫu, nội suy tuyến tính."""
    t = (np.arange(len(gb)) + 0.5) * blk
    return np.interp(np.arange(n), t, gb).astype(np.float32)[:, None]


def nen(x, nguong_db=-24.0, ti_le=2.0, attack=0.008, release=0.15, knee_db=6.0):
    """Nén feed-forward theo RMS 5 ms, knee mềm. Trả (y, mức giảm lớn nhất dB)."""
    r, blk = bao(x)
    lv = 20 * np.log10(np.maximum(r, 1e-9))
    over = lv - nguong_db
    giam = np.where(over <= -knee_db / 2, 0.0,
                    np.where(over >= knee_db / 2, over * (1 - 1 / ti_le),
                             (1 - 1 / ti_le) * (over + knee_db / 2) ** 2 / (2 * knee_db)))
    giam = lam_muot(giam, blk, attack, release)
    g = mo_rong(10 ** (-giam / 20), blk, len(x))
    return (x * g).astype(np.float32), float(giam.max())


def duck_gain(sidechain, depth_db, nguong_db=-38.0, attack=0.06, release=0.45, lookahead=0.08, n=None):
    """Độ lợi (n, 1) hạ depth_db khi giọng vượt ngưỡng; nhìn trước `lookahead` giây, chuyển mềm trong 6 dB."""
    n = n or len(sidechain)
    if depth_db == 0:
        return np.ones((n, 1), np.float32)
    r, blk = bao(sidechain, 10)
    lv = 20 * np.log10(np.maximum(r, 1e-9))
    on = np.clip((lv - nguong_db) / 6.0, 0, 1)
    la = min(len(on), max(0, int(lookahead * SR / blk)))
    if la:
        on = np.maximum(on, np.concatenate([on[la:], np.zeros(la)]))
    on = lam_muot(on, blk, attack, release)
    return mo_rong(10 ** (depth_db * on / 20), blk, n)


# ---------------------------------------------------------------- limiter đỉnh thật
def limiter(x, tran_db=-1.0, lookahead=0.005, release=0.08):
    """Limiter nhìn trước, phát hiện đỉnh trên tín hiệu lấy mẫu dư 4 lần. Trả (y, mức giảm lớn nhất dB, âm)."""
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    tran = 10 ** (tran_db / 20)
    os4 = np.abs(resample_poly(np.asarray(x, np.float64), 4, 1, axis=0)).max(1)
    pk = os4[: len(os4) // 4 * 4].reshape(-1, 4).max(1)
    pk = np.concatenate([pk, np.zeros(len(x) - len(pk))])
    can = np.minimum(1.0, tran / np.maximum(pk, 1e-9))
    la = max(1, int(lookahead * SR))
    m = minimum_filter1d(can, size=2 * la + 1)
    g = np.minimum(uniform_filter1d(m, size=la + 1), m)
    kr = math.exp(-1 / SR / release)
    out = np.empty_like(g)
    cur = 1.0
    blk = 64
    for i in range(0, len(g), blk):
        seg = g[i:i + blk]
        lo = seg.min()
        cur = lo if lo < cur else cur + (1 - kr ** blk) * (lo - cur)
        out[i:i + blk] = np.minimum(seg, cur) if lo < 1 else cur
    out = np.minimum(out, m)
    return (x * out[:, None]).astype(np.float32), db(out.min())


# ---------------------------------------------------------------- reverb tổng hợp
def ir(dai=2.6, rt=0.9, sang=4500, seed=7):
    rng = np.random.default_rng(seed)
    n = int(dai * SR)
    t = np.arange(n) / SR
    h = rng.standard_normal((n, 2)) * np.exp(-6.91 * t / rt)[:, None]
    h = lpf(h, sang, 2)
    k = int(0.012 * SR)
    h[:k] *= np.linspace(0, 1, k)[:, None]
    return (h / np.sqrt((h ** 2).sum(0))).astype(np.float32)


def reverb(x, h, uot=0.25):
    y = np.stack([fftconvolve(x[:, c], h[:, c])[: len(x)] for c in range(2)], 1)
    return (x * (1 - uot) + y * uot).astype(np.float32), y.astype(np.float32)


# ---------------------------------------------------------------- độ to, fade, master
def chuan_do_to(x, dich_lufs):
    """Đưa x về dich_lufs. Tín hiệu im lặng giữ nguyên."""
    if not np.any(x):
        return x, -120.0
    lv = lufs(x)
    if not math.isfinite(lv) or lv < -90:
        return x, lv
    return (x * 10 ** ((dich_lufs - lv) / 20)).astype(np.float32), lv


def fade(n, vao=0.0, ra=0.0, tong=None):
    """Đường độ lợi (n, 1): tăng tuyến tính `vao` giây ở đầu, giảm `ra` giây ở cuối."""
    t = np.arange(n) / SR
    tong = n / SR if tong is None else tong
    g = np.ones(n, np.float32)
    if vao > 0:
        g *= np.clip(t / vao, 0, 1)
    if ra > 0:
        g *= np.clip((tong - t) / ra, 0, 1)
    return g[:, None].astype(np.float32)


def master(x, dich_lufs=-14.0, tran_db=-1.0, lap=3):
    """Đưa về dich_lufs rồi limiter đỉnh thật ở tran_db - 0,2; lặp để bù phần limiter làm giảm độ to."""
    y, giam = x, 0.0
    for _ in range(lap):
        y, _ = chuan_do_to(y, dich_lufs)
        y, giam = limiter(y, tran_db - 0.2)
    return y, giam


def dinh_s(x):
    """Giây của đỉnh đường bao RMS 10 ms."""
    r, blk = bao(x, 10)
    return (int(np.argmax(r)) + 0.5) * blk / SR
