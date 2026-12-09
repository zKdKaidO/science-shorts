"""Ánh xạ thời gian ghi âm sang thời gian hoạt hình gốc."""
import numpy as np
CUES = {}

def scene_time(row, seconds):
    reference = row.get("reference", row["D"])
    end = row["D"]
    points = ((0.0, 0.0), *CUES.get(row["k"], ()), (end, reference))
    for (t0, a0), (t1, a1) in zip(points, points[1:]):
        if not (t1 > t0 and a1 >= a0 and a1 <= reference):
            raise ValueError("Mốc CUES không hợp lệ ở khung {}".format(row["k"]))
        if seconds <= t1:
            return a0 + (a1-a0)*max(0.0,seconds-t0)/(t1-t0), reference
    return reference, reference

def real_time(row, anim):
    ts = np.linspace(0.0, row["D"], 2001)
    an = np.array([scene_time(row, t)[0] for t in ts])
    return float(np.interp(anim, an, ts))
