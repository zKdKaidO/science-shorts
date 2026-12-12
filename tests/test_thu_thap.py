import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
import thu_thap


def test_xoa_ngay_cu_giu_ngay_dang_cho(tmp_path):
    cho = tmp_path / "cho"
    cho.mkdir()
    (cho / "a.json").write_text(json.dumps({"loai": "cham_diem", "ngay": "2026-12-10"}), encoding="utf-8")
    (cho / "hong.json").write_text("{", encoding="utf-8")
    for ngay in ("2026-12-09", "2026-12-10", "2026-12-11", "2026-12-12"):
        for duoi in ("md", "jsonl"):
            (tmp_path / "tin_{}.{}".format(ngay, duoi)).write_text("x", encoding="utf-8")
    (tmp_path / "da_thay.json").write_text("{}", encoding="utf-8")
    (tmp_path / "tin_ghi_chu.md").write_text("x", encoding="utf-8")
    (tmp_path / "nhat_ky.txt").write_text("dòng\n" * 500, encoding="utf-8")

    thu_thap.don_ngay_cu("2026-12-12", tmp_path, cho)

    con = {p.name for p in tmp_path.iterdir() if p.is_file()}
    assert con == {"tin_2026-12-10.md", "tin_2026-12-10.jsonl", "tin_2026-12-12.md", "tin_2026-12-12.jsonl",
                   "da_thay.json", "tin_ghi_chu.md", "nhat_ky.txt"}
    assert len((tmp_path / "nhat_ky.txt").read_text(encoding="utf-8").splitlines()) == 200
