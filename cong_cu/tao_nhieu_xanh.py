"""Sinh nhiễu xanh 64×64 (void-and-cluster, Ulichney 1993) → shaders/nhieu_xanh_64.npy (uint16, hạng 0..4095).
Chạy lại cho ra đúng file cũ (hạt giống cố định): python cong_cu/tao_nhieu_xanh.py"""
from pathlib import Path
import numpy as np

N, SIGMA = 64, 1.5
d = np.minimum(np.arange(N), N - np.arange(N))
K = np.exp(-(d[:, None] ** 2 + d[None, :] ** 2) / (2 * SIGMA ** 2))   # nhân Gauss tuần hoàn
FK = np.fft.rfft2(K)


def nang_luong(p):
    return np.fft.irfft2(np.fft.rfft2(p) * FK, s=(N, N))


def tao():
    rng = np.random.default_rng(20261215)
    p = np.zeros((N, N)); p.flat[rng.choice(N * N, N * N // 10, replace=False)] = 1
    while True:                                   # dàn đều mẫu ban đầu
        e = nang_luong(p)
        cum = np.argmax(np.where(p == 1, e, -np.inf)); p.flat[cum] = 0
        e = nang_luong(p)
        lo = np.argmin(np.where(p == 0, e, np.inf)); p.flat[lo] = 1
        if lo == cum:
            break
    hang = np.zeros(N * N, np.int64)
    n1 = int(p.sum())
    q = p.copy(); e = nang_luong(q)
    for r in range(n1 - 1, -1, -1):               # pha 1: bỏ dần cụm dày nhất
        i = np.argmax(np.where(q.ravel() == 1, e.ravel(), -np.inf)); q.flat[i] = 0; hang[i] = r
        e -= np.roll(np.roll(K, i // N, 0), i % N, 1)
    q = p.copy(); e = nang_luong(q)
    for r in range(n1, N * N):                     # pha 2 + 3: lấp dần khoảng trống lớn nhất
        i = np.argmin(np.where(q.ravel() == 0, e.ravel(), np.inf)); q.flat[i] = 1; hang[i] = r
        e += np.roll(np.roll(K, i // N, 0), i % N, 1)
    return hang.reshape(N, N).astype(np.uint16)


if __name__ == "__main__":
    h = tao()
    assert sorted(h.ravel().tolist()) == list(range(N * N))
    ra = Path(__file__).resolve().parents[1] / "shaders" / "nhieu_xanh_64.npy"
    np.save(ra, h)
    f = np.abs(np.fft.fftshift(np.fft.fft2(h - h.mean())))
    yy, xx = np.indices(f.shape) - N // 2
    r = np.hypot(yy, xx)
    print("đã ghi", ra, "| năng lượng tần thấp (r<8) / tần cao (r>24):", round(f[(r > 0) & (r < 8)].mean() / f[r > 24].mean(), 3))
