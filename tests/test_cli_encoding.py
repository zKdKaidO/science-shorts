"""CLI render.py khi stdout/stderr bị chuyển hướng (Phase 02A). Không cần GPU; không ghi gì vào project.

Mỗi test chạy render.py trong tiến trình con, đã GỠ PYTHONIOENCODING / PYTHONUTF8 khỏi môi trường,
ghi stdout/stderr vào file tạm ngoài repo rồi đọc lại bằng UTF-8 nghiêm ngặt.
"""
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RENDER = ROOT / "render.py"


def _env():
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONIOENCODING", "PYTHONUTF8", "PYTHONLEGACYWINDOWSSTDIO")}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return env


def chay(*args, code=None):
    """Chạy render.py (hoặc đoạn code) với stdout/stderr vào file; trả (rc, stdout, stderr) đã giải mã UTF-8."""
    with tempfile.TemporaryDirectory() as d:
        so, se = Path(d) / "out.txt", Path(d) / "err.txt"
        cmd = [sys.executable, "-c", code] if code else [sys.executable, str(RENDER), *args]
        with open(so, "wb") as fo, open(se, "wb") as fe:
            rc = subprocess.run(cmd, cwd=str(ROOT), env=_env(), stdout=fo, stderr=fe, timeout=300).returncode
        return rc, so.read_bytes().decode("utf-8"), se.read_bytes().decode("utf-8")   # strict: lỗi nếu không UTF-8


class TestCliEncoding(unittest.TestCase):
    def test_T02_list_chuyen_huong_stdout(self):
        rc, out, err = chay("--list")
        self.assertEqual(rc, 0, err)
        self.assertIn("Các project hiện có:", out)
        self.assertIn("template", out)
        self.assertNotIn("UnicodeEncodeError", out + err)

    def test_T03_sai_ten_chuyen_huong_ca_hai(self):
        truoc = sorted(p.name for p in (ROOT / "projects").iterdir())
        rc, out, err = chay("video_khong_ton_tai_02a")
        self.assertEqual(rc, 1)                                    # hành vi cũ: ValueError -> exit 1
        self.assertIn("LỖI: Không tìm thấy video video_khong_ton_tai_02a", err)
        self.assertNotIn("charmap", err)
        self.assertEqual(truoc, sorted(p.name for p in (ROOT / "projects").iterdir()))

    def test_T06_loi_doi_so_giu_exit_code(self):
        rc, out, err = chay("demo", "99", "--preview")        # cảnh ngoài khoảng: argparse error -> exit 2
        self.assertEqual(rc, 2)
        self.assertIn("Cảnh ngoài khoảng", err)
        self.assertNotIn("UnicodeEncodeError", err)

    def test_T05_import_khong_dung_luong(self):
        # import render như thư viện: luồng của tiến trình gọi giữ nguyên mã hoá ban đầu
        code = ("import sys; e0 = (sys.stdout.encoding, sys.stderr.encoding); import render; "
                "assert (sys.stdout.encoding, sys.stderr.encoding) == e0, e0; print('ok')")
        rc, out, err = chay(code=code)
        self.assertEqual(rc, 0, err)
        self.assertEqual(out.strip(), "ok")

    def test_T05_luong_khong_co_reconfigure(self):
        sys.path.insert(0, str(ROOT))
        import render
        cu = sys.stdout, sys.stderr
        try:
            sys.stdout, sys.stderr = io.StringIO(), None             # harness thay luồng / pythonw
            render.utf8_cli_streams()
            print("tiếng Việt")
            self.assertEqual(sys.stdout.getvalue(), "tiếng Việt\n")
        finally:
            sys.stdout, sys.stderr = cu


if __name__ == "__main__":
    unittest.main()
