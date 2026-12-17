"""Nghe thử thư viện: mỗi nhóm một file audio/library/nghe_thu/danh_muc_<nhóm>.wav (các âm cách nhau 0,6 s)
kèm danh_muc_<nhóm>.txt ghi thứ tự, mốc giây và tên gọi trong video.py.
    python tools/am_thanh_nghe_thu.py [nhóm ...]          # nhạc: mỗi bài lấy 12 s đầu"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audio import thu_vien_am as tv  # noqa: E402

RA = tv.GOC / "nghe_thu"
CACH = 0.6


def main(chon):
    ml = tv.muc_luc()
    nhom = {}
    for loai in ("sfx", "nhac"):
        for m in ml.get(loai, {}).values():
            nhom.setdefault((loai, m["nhom"]), []).append(m)
    RA.mkdir(parents=True, exist_ok=True)
    for (loai, n), ds in sorted(nhom.items()):
        if chon and n not in chon:
            continue
        ds.sort(key=lambda m: m["ten"])
        phan, dong, t = [], [], 0.0
        for i, m in enumerate(ds, 1):
            x = tv.doc(tv.GOC / m["file"])
            if loai == "nhac":
                x = x[: 12 * tv.SR] * np.clip(np.linspace(12, 0, len(x[: 12 * tv.SR])) / 1.0, 0, 1)[:, None]
            ten = "lib:{}/{}".format(n, m["ten"]) if loai == "sfx" else 'NHAC = {{"file": "{}/{}"}}'.format(n, m["ten"])
            dong.append("{:2d}. {:6.2f} s  {}  ({:.2f} s, {}, {})".format(i, t, ten, m["do_dai"], m["nguon"], m["ten_goc"]))
            phan += [x, np.zeros((int(CACH * tv.SR), 2), np.float32)]
            t += len(x) / tv.SR + CACH
        tv.ghi_wav(RA / "danh_muc_{}.wav".format(n), np.concatenate(phan))
        (RA / "danh_muc_{}.txt".format(n)).write_text("\n".join(dong) + "\n", encoding="utf-8")
        print("{:<22} {:3d} âm  {:6.1f} s  -> nghe_thu/danh_muc_{}.wav".format(n, len(ds), t, n))
    if not nhom:
        print("Thư viện trống: chạy tools/am_thanh_nhap.py sau khi có file trong _nhap/.")


if __name__ == "__main__":
    main(sys.argv[1:])
