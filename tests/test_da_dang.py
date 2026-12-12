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


def test_xoa_dung_hen(tmp_path):
    a, b, c = (tao(tmp_path, "video_" + t) for t in "abc")
    D.danh_dau("video_a", 1, tmp_path, NAY)
    D.danh_dau("video_b", 0, tmp_path, NAY)           # giữ mãi; c chưa đánh dấu
    assert D.don(tmp_path, NAY + timedelta(hours=23)) == []
    assert D.don(tmp_path, NAY + timedelta(hours=25)) == ["video_a"]
    assert not a.exists() and b.exists() and c.exists()
    assert D.con_hieu_luc(D.doc_so(tmp_path)["video_a"], a)          # vẫn nhớ đã đăng
    assert D.don(tmp_path, NAY + timedelta(days=99)) == []
    with pytest.raises(ValueError):
        D.bo_danh_dau("video_a", tmp_path)
    tao(tmp_path, "video_a", NAY + timedelta(days=2))                # dựng lại sau khi xoá
    assert not D.con_hieu_luc(D.doc_so(tmp_path)["video_a"], a)
    assert D.don(tmp_path, NAY + timedelta(days=99)) == [] and a.exists()


def test_dung_lai_va_hoan_tac_thi_khong_xoa(tmp_path):
    a, b = tao(tmp_path, "video_a"), tao(tmp_path, "video_b")
    D.danh_dau("video_a", 1, tmp_path, NAY)
    D.danh_dau("video_b", 1, tmp_path, NAY)
    tao(tmp_path, "video_a", NAY + timedelta(hours=2))
    D.bo_danh_dau("video_b", tmp_path)
    assert D.don(tmp_path, NAY + timedelta(days=9)) == []
    assert a.exists() and b.exists()


def test_tu_choi_dau_vao_sai(tmp_path):
    tao(tmp_path, "video_a")
    for ten, ngay in (("../video_a", 1), ("video_khong_co", 1), ("video_a", -5)):
        with pytest.raises(ValueError):
            D.danh_dau(ten, ngay, tmp_path, NAY)
    (tmp_path / "da_dang.json").write_text("{hong", encoding="utf-8")
    assert D.don(tmp_path, NAY) == []
