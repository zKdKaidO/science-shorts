"""Production preflight (Phase 02B). Project giả lập tạo trong thư mục tạm NGOÀI repo; không đụng asset thật.

GPU/NVENC hỏng được mô phỏng bằng lớp MoiTruong giả (không đổi driver/môi trường). T11–T13 chạy CLI thật
trong tiến trình con (dùng GPU thật ở chế độ preview, không cần NVENC).
"""
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from validation import preflight as pf  # noqa: E402

VIDEO_PY = '''
from pathlib import Path
from PIL import Image
ASSETS = Path(__file__).resolve().parent / "assets"
TEN = "Fixture"
{extra}
def khung1(img, add, u, D):
{k1}
def khung2(img, add, u, D):
{k2}
KHUNG = [(1, "Mot", khung1, 2.0, True, False), (2, "Hai", khung2, 2.0, 0.5, True)]
'''


def wav(path, seconds=1.0, rate=48000):
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(b"\0\0" * int(seconds * rate))


def tao(root, k1="    return None", k2="    return None", extra="", voice=(1, 2), tieu_de=True, kich_ban=True,
        video_py=None):
    d = Path(root) / "video_fx"
    d.mkdir()
    (d / "video.py").write_text(video_py if video_py is not None else
                                VIDEO_PY.format(k1=k1, k2=k2, extra=extra), encoding="utf-8")
    if tieu_de:
        (d / "title.txt").write_text("Fixture\nNguồn: thử nghiệm", encoding="utf-8")
    if kich_ban:
        (d / "script.txt").write_text("### Khung 01\n**Voice:** thử", encoding="utf-8")
    for k in voice:
        wav(d / "voice" / "khung_{:02d}.wav".format(k))
    return d


class MoiTruongGia(pf.MoiTruong):
    def __init__(self, gpu="NVIDIA GeForce Gia", nvenc=(True, None)):
        self._gpu, self._nvenc = gpu, nvenc

    def nvenc(self):
        return self._nvenc

    def gpu(self):
        if isinstance(self._gpu, Exception):
            raise self._gpu
        return self._gpu


def codes(kq, status=None):
    return {m["code"] for m in kq.muc if status is None or m["status"] == status}


class TestPreflight(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.out = Path(self.tmp.name) / "ra"
        self.out.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def run_pf(self, d, mode="production", env=None):
        return pf.chay(str(d), mode, env=env or MoiTruongGia(), mau=7, output_root=self.out)

    def test_T01_project_hop_le(self):
        d = tao(self.tmp.name)
        (d / "assets").mkdir()
        from PIL import Image
        Image.new("RGB", (8, 8)).save(d / "assets" / "anh.png")
        (d / "assets" / "CREDIT.txt").write_text("anh.png: thử", encoding="utf-8")
        d.joinpath("video.py").write_text(VIDEO_PY.format(
            k1="    Image.open(ASSETS / 'anh.png').close()", k2="    return None", extra=""), encoding="utf-8")
        kq = self.run_pf(d)
        self.assertEqual(kq.status, pf.PASS, [m for m in kq.muc if m["status"] != pf.PASS])
        self.assertIn("ASSET_IMAGES_OK", codes(kq))
        self.assertIn("SCENE_OK", codes(kq))

    def test_T02_project_khong_ton_tai(self):
        kq = pf.chay("video_khong_ton_tai_02b", env=MoiTruongGia(), mau=3, output_root=self.out)
        self.assertEqual(kq.status, pf.ERROR)
        self.assertIn("PROJECT_NOT_FOUND", codes(kq, pf.ERROR))

    def test_T03_thieu_anh_bat_buoc(self):
        d = tao(self.tmp.name, k2="    if u > 1.0:\n        Image.open(ASSETS / 'thieu.jpg')")
        kq = self.run_pf(d)
        m = [x for x in kq.muc if x["code"] == "ASSET_MISSING"]
        self.assertEqual(len(m), 1, kq.muc)
        self.assertEqual(m[0]["status"], pf.ERROR)
        self.assertEqual(m[0]["scene"], 2)
        self.assertTrue(m[0]["path"].endswith("thieu.jpg"))
        self.assertNotIn("SCENE_EXCEPTION", codes(kq))       # không báo trùng thành lỗi cảnh chung

    def test_T03b_anh_rong_va_hong(self):
        d = tao(self.tmp.name, k1="    Image.open(ASSETS / 'rong.png')", k2="    Image.open(ASSETS / 'hong.png')")
        (d / "assets").mkdir()
        (d / "assets" / "rong.png").write_bytes(b"")
        (d / "assets" / "hong.png").write_bytes(b"khong phai png")
        kq = self.run_pf(d)
        self.assertIn("ASSET_EMPTY", codes(kq, pf.ERROR))
        self.assertIn("ASSET_UNREADABLE", codes(kq, pf.ERROR))

    def test_T04_thieu_thu_muc_clip(self):
        extra = "def clip(ten):\n    return len(list((ASSETS / ('clip_' + ten)).glob('*.jpg')))"
        d = tao(self.tmp.name, k1="    if 0.5 <= u <= 1.5:\n        clip('song')", extra=extra)
        kq = self.run_pf(d)
        m = [x for x in kq.muc if x["code"] == "ASSET_CLIP_MISSING"]
        self.assertEqual(len(m), 1, kq.muc)
        self.assertEqual(m[0]["scene"], 1)
        # có thư mục nhưng rỗng -> lỗi khác
        (d / "assets" / "clip_song").mkdir(parents=True)
        self.assertIn("ASSET_CLIP_EMPTY", codes(self.run_pf(d), pf.ERROR))

    def test_clip_chung(self):
        from PIL import Image
        d = tao(self.tmp.name, extra="from core.tu_lieu import clip",
                k1="    clip(img, ASSETS / 'clip_song', u, 0, D, credit='Test')")
        self.assertIn("ASSET_CLIP_MISSING", codes(self.run_pf(d), pf.ERROR))
        folder = d / "assets" / "clip_song"
        folder.mkdir(parents=True)
        self.assertIn("ASSET_CLIP_EMPTY", codes(self.run_pf(d), pf.ERROR))
        Image.new("RGB", (9, 16)).save(folder / "0001.jpg")
        kq = self.run_pf(d)
        self.assertIn("ASSET_CLIP_OK", codes(kq, pf.PASS))
        self.assertIn("CREDIT_MISSING", codes(kq, pf.WARNING))
        self.assertFalse(codes(kq, pf.ERROR))

    def test_T05_thieu_voice_mot_khung(self):
        d = tao(self.tmp.name, voice=(1,))
        kq = self.run_pf(d)
        m = [x for x in kq.muc if x["code"] == "VOICE_MISSING"]
        self.assertEqual([(x["status"], x["scene"]) for x in m], [(pf.ERROR, 2)])
        self.assertEqual(kq.status, pf.ERROR)
        kq = self.run_pf(d, mode="preview")                  # preview: được phép, chỉ cảnh báo
        self.assertEqual([x["status"] for x in kq.muc if x["code"] == "VOICE_MISSING"], [pf.WARNING])
        self.assertEqual(kq.status, pf.WARNING)

    def test_T06_file_am_thanh_rong(self):
        d = tao(self.tmp.name)
        (d / "voice" / "khung_02.wav").write_bytes(b"")
        kq = self.run_pf(d)
        self.assertEqual([(x["code"], x["scene"]) for x in kq.muc if x["status"] == pf.ERROR], [("VOICE_EMPTY", 2)])
        (d / "voice" / "khung_02.wav").write_bytes(b"RIFF....khong phai wav" * 10)
        self.assertIn("VOICE_UNREADABLE", codes(self.run_pf(d), pf.ERROR))

    def test_T07_thieu_tai_nguyen_tuy_chon(self):
        d = tao(self.tmp.name, k1="    from core.the_chu import photo_card\n    photo_card('anh_khong_co')", kich_ban=False)
        kq = self.run_pf(d)
        self.assertEqual(kq.status, pf.WARNING, [m for m in kq.muc if m["status"] == pf.ERROR])
        self.assertIn("ASSET_PHOTO_FALLBACK", codes(kq, pf.WARNING))
        self.assertIn("PROJECT_KICH_BAN_MISSING", codes(kq, pf.WARNING))

    def test_T08_project_thuan_code(self):
        k = ("    from core.engine import circle\n    circle(img, (540, 960), 100 + 50 * u, (1, 1, 1))")
        d = tao(self.tmp.name, k1=k, k2=k)
        kq = self.run_pf(d)
        self.assertEqual(kq.status, pf.PASS, [m for m in kq.muc if m["status"] != pf.PASS])
        self.assertFalse({c for c in codes(kq) if c.startswith("ASSET_")})   # không đòi asset nào

    def test_T09_gpu_khong_dap_ung(self):
        d = tao(self.tmp.name)
        for gpu, code in ((RuntimeError("glfw: no display"), "ENV_GPU_UNAVAILABLE"),
                          ("llvmpipe (LLVM 15.0)", "ENV_GPU_NOT_NVIDIA")):
            for mode in pf.MODES:                            # render chỉ bằng GPU ở mọi chế độ
                kq = self.run_pf(d, mode, MoiTruongGia(gpu=gpu))
                self.assertIn(code, codes(kq, pf.ERROR), (gpu, mode))
                self.assertEqual(kq.status, pf.ERROR)

    def test_T10_nvenc(self):
        d = tao(self.tmp.name)
        kq = self.run_pf(d, "production", MoiTruongGia(nvenc=(False, None)))
        self.assertIn("ENV_NVENC_MISSING", codes(kq, pf.ERROR))
        kq = self.run_pf(d, "production", MoiTruongGia(nvenc=(True, "OpenEncodeSessionEx failed")))
        self.assertIn("ENV_NVENC_FAILED", codes(kq, pf.ERROR))
        kq = self.run_pf(d, "preview", MoiTruongGia(nvenc=(False, None)))    # preview không cần NVENC
        self.assertIn("ENV_NVENC_NOT_REQUIRED", codes(kq, pf.PASS))
        self.assertEqual(kq.status, pf.PASS)

    def test_T14_cau_hinh_project_loi(self):
        cases = [("TEN = 'x'\nKHUNG = [(1, 'a', None,", "PROJECT_CONFIG_INVALID"),                  # cú pháp
                 ("import khong_co_module_nay\n", "PROJECT_CONFIG_INVALID"),                         # import
                 ("TEN = 'x'\n", "PROJECT_FIELD_MISSING"),                                          # thiếu KHUNG
                 ("TEN = 'x'\nKHUNG = [(1, 'a', None, -1, True, False)]\n", "PROJECT_KHUNG_INVALID"),
                 ("TEN = 'x'\nKHUNG = []\n", "PROJECT_KHUNG_INVALID")]
        for i, (src, code) in enumerate(cases):
            sub = Path(self.tmp.name) / str(i)
            sub.mkdir()
            d = tao(sub, video_py=src)
            kq = self.run_pf(d)
            self.assertIn(code, codes(kq, pf.ERROR), src)

    def test_moc_chu_thieu_sfx_sai(self):
        d = tao(self.tmp.name, extra="def cues_tu_moc(*a):\n    return {}\nCUES = cues_tu_moc()\n"
                                     "SFX = {1: [(0.1, 'khong_co_am_nay'), (0.2, 'pop')], 9: [(0.1, 'pop')]}")
        kq = self.run_pf(d)
        self.assertIn("CUES_MOC_MISSING", codes(kq, pf.ERROR))
        self.assertIn("SFX_UNKNOWN", codes(kq, pf.ERROR))
        self.assertIn("SFX_SCENE_UNKNOWN", codes(kq, pf.WARNING))

    def test_loi_canh_va_khoi_phuc_ham(self):
        from PIL import Image
        import pathlib
        from core import the_chu
        goc = (Image.open, pathlib.Path.glob, the_chu.find_asset)
        d = tao(self.tmp.name, k2="    if u > 1:\n        raise KeyError('nhan_vat')")
        kq = self.run_pf(d)
        m = [x for x in kq.muc if x["code"] == "SCENE_EXCEPTION"]
        self.assertEqual(m[0]["scene"], 2)
        self.assertEqual(m[0]["details"]["where"].split(":")[0], "video.py")
        self.assertEqual(goc, (Image.open, pathlib.Path.glob, the_chu.find_asset))   # đã trả lại hàm gốc

    def test_T13_cli_loi_noi_bo_va_cu_phap(self):
        goc = pf.chay
        pf.chay = lambda *a, **k: 1 / 0
        try:
            err = io.StringIO()
            sys_err, sys.stderr = sys.stderr, err
            try:
                self.assertEqual(pf.cli(["template"]), 3)
            finally:
                sys.stderr = sys_err
        finally:
            pf.chay = goc
        with self.assertRaises(SystemExit) as c:
            sys_err, sys.stderr = sys.stderr, io.StringIO()
            try:
                pf.cli(["video_x", "--mode", "khong_co"])
            finally:
                sys.stderr = sys_err
        self.assertEqual(c.exception.code, 2)


def chay_cli(*args):
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONIOENCODING", "PYTHONUTF8", "PYTHONLEGACYWINDOWSSTDIO")}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    p = subprocess.run([sys.executable, str(ROOT / "preflight.py"), *args], cwd=str(ROOT), env=env,
                       capture_output=True, timeout=600)
    return p.returncode, p.stdout.decode("utf-8"), p.stderr.decode("utf-8")     # strict UTF-8


class TestPreflightCli(unittest.TestCase):
    """Tiến trình con thật, stdout/stderr bị bắt (không phải console), không PYTHONIOENCODING."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        (Path(cls.tmp.name) / "ok").mkdir()
        (Path(cls.tmp.name) / "loi").mkdir()
        cls.ok = tao(Path(cls.tmp.name) / "ok")
        cls.loi = tao(Path(cls.tmp.name) / "loi", voice=(1,))
        cls.out = Path(cls.tmp.name) / "ra"
        cls.out.mkdir()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_T11_unicode_khi_bi_bat_output(self):
        rc, out, err = chay_cli(str(self.ok), "--mode", "preview", "--mau", "5", "--output-root", str(self.out))
        self.assertEqual(rc, 0, out + err)
        self.assertIn("KIỂM TRA TRƯỚC KHI DỰNG", out)
        self.assertIn("✔", out)
        self.assertNotIn("UnicodeEncodeError", out + err)

    def test_T12_json_parse_duoc(self):
        rc, out, err = chay_cli(str(self.loi), "--mode", "preview", "--json", "--mau", "5", "--output-root", str(self.out))
        data = json.loads(out)                       # TOÀN BỘ stdout là một JSON, không lẫn log
        self.assertEqual(data["schema"], pf.SCHEMA)
        self.assertEqual(data["status"], "WARNING")
        self.assertEqual(rc, 0)
        m = [c for c in data["checks"] if c["code"] == "VOICE_MISSING"][0]
        self.assertEqual((m["status"], m["scene"]), ("WARNING", 2))
        for c in data["checks"]:
            self.assertEqual(set(c), {"status", "code", "category", "message", "hint", "scene", "path", "details"})

    def test_T13_exit_code(self):
        self.assertEqual(chay_cli(str(self.ok), "--mode", "preview", "--mau", "3", "--output-root", str(self.out))[0], 0)
        rc, out, err = chay_cli(str(self.loi), "--mau", "3", "--output-root", str(self.out))   # production thiếu voice
        self.assertEqual(rc, 1, out + err)
        self.assertIn("VOICE_MISSING", out)
        self.assertEqual(chay_cli("video_khong_ton_tai_02b", "--mode", "preview", "--output-root", str(self.out))[0], 1)
        self.assertEqual(chay_cli("video_x", "--mode", "sai")[0], 2)


if __name__ == "__main__":
    unittest.main()
