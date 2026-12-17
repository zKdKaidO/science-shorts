import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "web"))
import da_dang as D

NAY = datetime(2026, 12, 12, 10, 0, 0)


def tao(tm, ten, luc=NAY - timedelta(hours=1)):
    p = tm / (ten + ".mp4")
    p.write_bytes(b"x")
    os.utime(p, (luc.timestamp(), luc.timestamp()))
    return p


def test_danh_dau_khong_hen_xoa(tmp_path):
    a = tao(tmp_path, "video_a")
    for days in (1, 3, 7):
        with pytest.raises(ValueError):
            D.danh_dau("video_a", days, tmp_path, NAY)
    D.danh_dau("video_a", 0, tmp_path, NAY)
    mark = D.doc_so(tmp_path)["video_a"]
    assert mark == {"dang_luc": NAY.strftime(D.DANG)}
    assert D.con_hieu_luc(mark, a) and a.read_bytes() == b"x"
    assert not hasattr(D, "don")


def test_dau_cu_va_ban_dung_lai(tmp_path):
    a = tao(tmp_path, "video_a")
    old = {"dang_luc": NAY.strftime(D.DANG), "xoa_luc": "2026-12-13 10:00:00"}
    D._ghi_so({"video_a": old}, tmp_path)
    assert D.con_hieu_luc(D.doc_so(tmp_path)["video_a"], a)
    tao(tmp_path, "video_a", NAY + timedelta(hours=2))
    assert not D.con_hieu_luc(old, a)
    D.bo_danh_dau("video_a", tmp_path)
    assert not D.doc_so(tmp_path) and a.exists()
    old["da_xoa"] = "2026-12-13 10:01:00"
    D._ghi_so({"video_a": old}, tmp_path)
    with pytest.raises(ValueError):
        D.bo_danh_dau("video_a", tmp_path)
    assert not D.con_hieu_luc(old, a)


def test_tu_choi_dau_vao_sai(tmp_path):
    tao(tmp_path, "video_a")
    for ten, ngay in (("../video_a", 1), ("video_khong_co", 1), ("video_a", -5)):
        with pytest.raises(ValueError):
            D.danh_dau(ten, ngay, tmp_path, NAY)
    (tmp_path / "da_dang.json").write_text("{hong", encoding="utf-8")
    assert D.doc_so(tmp_path) == {}
