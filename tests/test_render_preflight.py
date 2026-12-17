"""render.py --preflight (Phase 02C). Project giả lập trong thư mục tạm; pipeline.main được thay bằng bản ghi
lại lời gọi (không render) để kiểm "dựng tiếp / dừng trước renderer". Render GPU thật: xem regression 02C.
"""
import hashlib
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render  # noqa: E402
from core import pipeline  # noqa: E402
from validation import preflight as pf  # noqa: E402
from test_preflight import MoiTruongGia, tao  # noqa: E402


def anh_chup(*dirs):
    """{đường dẫn: (kích thước, sha256)} của mọi file — để chứng minh không file nào bị đổi/thêm."""
    out = {}
    for d in dirs:
        for p in Path(d).rglob("*"):
            if p.is_file():
                out[str(p)] = (p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest())
    return out


class TestRenderPreflight(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        self.du_an, self.tp, self.ra = t / "projects", t / "outputs", t / "ra"
        for d in (self.du_an, self.tp, self.ra):
            d.mkdir()
        self.goc = (render.DU_AN, pipeline.main, pipeline.THANH_PHAM, pf.MoiTruong, pf.chay, list(sys.path))
        render.DU_AN = self.du_an
        pipeline.THANH_PHAM = self.tp
        self.env = MoiTruongGia()
        pf.MoiTruong = lambda: self.env
        self.goi_pipeline, self.goi_pf = [], []
        pipeline.main = lambda argv=None: self.goi_pipeline.append(list(argv))
        chay_goc = self.goc[4]

        def dem(*a, **k):
            self.goi_pf.append((a, k))
            return chay_goc(*a, mau=7, **{x: y for x, y in k.items() if x != "mau"})
        pf.chay = dem

    def tearDown(self):
        render.DU_AN, pipeline.main, pipeline.THANH_PHAM, pf.MoiTruong, pf.chay, path = self.goc
        sys.path[:] = path
        self.tmp.cleanup()

    def du_an_fx(self, **kw):
        return tao(self.du_an, **kw)

    def render(self, *args):
        # gom stdout/stderr: không phụ thuộc mã hoá console (unittest trên Windows là cp1252; CLI thật đã
        # tự chuyển UTF-8 bằng render.utf8_cli_streams — kiểm riêng ở T11)
        import contextlib
        import io
        self.out, self.err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(self.out), contextlib.redirect_stderr(self.err):
            return render.main(["video_fx", *args])

    # ------------------------------------------------------------------ T01–T14
    def test_T01_khong_co_co_preflight_giu_nguyen(self):
        self.du_an_fx(voice=())                       # thiếu voice nhưng không bật preflight -> như cũ
        pf.chay = lambda *a, **k: self.fail("preflight không được chạy khi thiếu cờ")
        self.assertEqual(self.render("3-4", "--only"), 0)   # tham số chuyển nguyên cho pipeline
        self.assertEqual(self.goi_pipeline, [["3-4", "--only"]])

    def test_T02_hop_le_dung_tiep(self):
        self.du_an_fx()
        self.assertEqual(self.render("--preflight", "--mb", "2"), 0)
        self.assertEqual(self.goi_pipeline, [["--mb", "2"]])          # '--preflight' không lọt vào pipeline
        self.assertEqual(len(self.goi_pf), 1)

    def test_T03_thieu_voice_dung_truoc_render(self):
        self.du_an_fx(voice=(1,))
        self.assertEqual(self.render("--preflight"), 1)
        self.assertEqual(self.goi_pipeline, [])

    def test_T04_thieu_clip_dung(self):
        extra = "def clip(ten):\n    return len(list((ASSETS / ('clip_' + ten)).glob('*.jpg')))"
        self.du_an_fx(k1="    if 0.5 <= u <= 1.5:\n        clip('song')", extra=extra)
        self.assertEqual(self.render("--preflight"), 1)
        self.assertEqual(self.goi_pipeline, [])

    def test_T05_gpu_encoder_khong_dap_ung(self):
        self.du_an_fx()
        self.env = MoiTruongGia(gpu=RuntimeError("no GL context"))
        self.assertEqual(self.render("--preflight"), 1)
        self.env = MoiTruongGia(nvenc=(False, None))
        self.assertEqual(self.render("--preflight"), 1)
        self.assertEqual(self.goi_pipeline, [])
        self.assertEqual(self.render("--preview", "--preflight"), 0)   # preview không cần NVENC
        self.assertEqual(self.goi_pipeline, [["--preview"]])

    def test_T06_tuy_chon_thieu_canh_bao_va_dung_tiep(self):
        self.du_an_fx(k1="    from core.the_chu import photo_card\n    photo_card('khong_co')", kich_ban=False)
        self.assertEqual(self.render("--preflight"), 0)
        self.assertEqual(len(self.goi_pipeline), 1)

    def test_T07_preview_project_chua_co_voice(self):
        self.du_an_fx(voice=(), tieu_de=False)
        self.assertEqual(self.render("--preview", "--preflight"), 0)      # WARNING, vẫn xem trước được
        self.assertEqual(self.render("--preflight"), 1)                    # production: ERROR
        self.assertEqual(len(self.goi_pipeline), 1)

    def test_T08_output_root_va_dich(self):
        self.du_an_fx()
        cases = [([], self.tp / "video_fx.mp4", True),
                 (["--draft"], self.du_an / "video_fx" / "build" / "video_fx.mp4", False),
                 (["--output-root", str(self.ra / "a" / "b")], self.ra / "a" / "b" / "build" / "video_fx.mp4", False)]
        for extra, dich, ban_giao in cases:
            self.goi_pf.clear()
            self.assertEqual(self.render("--preflight", *extra), 0, extra)
            k = self.goi_pf[0][1]
            self.assertEqual(Path(k["dich"]).resolve(), dich.resolve(), extra)
            self.assertEqual(k["ban_giao"], ban_giao, extra)
        self.assertFalse((self.ra / "a").exists())             # preflight không tạo thư mục output

    def test_T08b_dich_dang_bi_khoa_thi_dung(self):
        self.du_an_fx()
        (self.tp / "video_fx.mp4").write_bytes(b"x")
        import builtins
        mo = builtins.open

        def khoa(f, mode="r", *a, **k):
            if str(f).endswith("video_fx.mp4") and "+" in mode:
                raise PermissionError(13, "đang mở trong Camtasia", str(f))
            return mo(f, mode, *a, **k)
        builtins.open = khoa
        try:
            self.assertEqual(self.render("--preflight"), 1)
        finally:
            builtins.open = mo
        self.assertEqual(self.goi_pipeline, [])

    def test_T09_dung_mot_phan(self):
        self.du_an_fx(voice=(1,))                             # thiếu voice khung 2
        self.assertEqual(self.render("1", "--only", "--preflight"), 0)      # chỉ clip khung 1
        self.assertEqual(self.goi_pf[-1][1]["pham_vi"], {1})
        self.assertIsNone(self.goi_pf[-1][1]["dich"])
        self.assertEqual(self.render("1-1", "--preflight"), 0)              # ghép đoạn 1-1
        self.assertTrue(str(self.goi_pf[-1][1]["dich"]).endswith("video_khung_1-1.mp4"))
        self.assertEqual(self.render("2", "--only", "--preflight"), 1)      # khung 2 thiếu voice
        self.assertEqual(self.render("1", "--preflight"), 1)                # '1' không '-' = ghép CẢ video
        self.assertEqual(self.goi_pf[-1][1]["pham_vi"], {1, 2})
        self.assertEqual(len(self.goi_pipeline), 2)

    def test_T09b_voice_hong_ngoai_pham_vi_van_loi(self):
        self.du_an_fx()
        (self.du_an / "video_fx" / "voice" / "khung_02.wav").write_bytes(b"")
        # pipeline.plan() đọc voice mọi khung -> rỗng ở khung 2 làm hỏng cả lần dựng khung 1
        self.assertEqual(self.render("1", "--only", "--preflight"), 1)

    def test_T10_preflight_loi_thuc_thi_khong_dung_tiep(self):
        self.du_an_fx()
        pf.chay = lambda *a, **k: 1 / 0
        self.assertEqual(self.render("--preflight"), 3)
        self.assertIn("ZeroDivisionError", self.err.getvalue())
        self.assertIn("preflight gặp lỗi thực thi", self.err.getvalue())
        self.assertEqual(self.goi_pipeline, [])
        self.assertEqual(self.render("--preflight", "--khong-co-co-nay"), 2)
        self.assertEqual(self.render("--preflight", "--mb", "99"), 2)      # cùng choices với pipeline
        self.assertEqual(self.goi_pipeline, [])

    def test_T12_khong_ghi_de_outputs_khi_fail(self):
        self.du_an_fx(voice=(1,))
        tp = self.tp / "video_fx.mp4"
        tp.write_bytes(b"ban hoan chinh cu")
        truoc = (tp.stat().st_mtime_ns, tp.read_bytes())
        self.assertEqual(self.render("--preflight"), 1)
        self.assertEqual((tp.stat().st_mtime_ns, tp.read_bytes()), truoc)
        self.assertFalse((self.du_an / "video_fx" / "build").exists())

    def test_T13_khong_doi_project_khong_de_file_tam(self):
        d = self.du_an_fx(voice=(1,))
        truoc = anh_chup(d, self.tp, self.ra)
        self.render("--preflight")
        self.render("--preflight", "--output-root", str(self.ra))
        self.render("1", "--only", "--preflight")
        self.assertEqual(anh_chup(d, self.tp, self.ra), truoc)

    def test_T14_khong_chay_trung(self):
        self.du_an_fx()
        self.render("--preflight")
        self.assertEqual(len(self.goi_pf), 1)
        src = Path(pipeline.__file__).read_text(encoding="utf-8")
        self.assertNotIn("preflight", src)            # tầng pipeline không tự gọi preflight lần hai


def chay_render(*args):
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONIOENCODING", "PYTHONUTF8", "PYTHONLEGACYWINDOWSSTDIO")}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    p = subprocess.run([sys.executable, str(ROOT / "render.py"), *args], cwd=str(ROOT), env=env,
                       capture_output=True, timeout=600)
    return p.returncode, p.stdout.decode("utf-8"), p.stderr.decode("utf-8")


class TestRenderPreflightThat(unittest.TestCase):
    """Tiến trình con thật trên khuôn template (chỉ đọc; ra thư mục tạm)."""

    def test_T11_utf8_khi_chuyen_huong_va_dung_truoc_render(self):
        with tempfile.TemporaryDirectory() as d:
            rc, out, err = chay_render("template", "--preflight", "--output-root", d)
            self.assertEqual(rc, 1, out + err)                                 # production, chưa có voice
            self.assertIn("KIỂM TRA TRƯỚC KHI DỰNG", out)
            self.assertIn("VOICE_DIR_MISSING", out)
            self.assertIn("LỖI: preflight không đạt", err)
            self.assertNotIn("Backend: ModernGL", out.split("KẾT QUẢ")[-1])   # renderer chính không khởi tạo
            self.assertEqual(list(Path(d).iterdir()), [])                       # không ghi gì

    def test_T07_that_preview_khong_voice(self):
        with tempfile.TemporaryDirectory() as d:
            rc, out, err = chay_render("template", "1", "--preview", "--preflight", "--output-root", d)
            self.assertEqual(rc, 0, out + err)
            self.assertIn("KẾT QUẢ: WARNING", out)
            self.assertEqual(sorted(p.name for p in (Path(d) / "build" / "preview").glob("khung_01_*.png")),
                             ["khung_01_15.png", "khung_01_45.png", "khung_01_75.png", "khung_01_97.png"])


if __name__ == "__main__":
    unittest.main()
