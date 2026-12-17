"""Migration invariants. All mutable inputs live under tmp_path."""
import sys
from pathlib import Path

import create_project
from core import pipeline, projects
from tools import loi_doc, thu_thap
from web import may_chu

ROOT = Path(__file__).resolve().parents[1]


def test_directory_packages_and_preflight(tmp_path):
    original = sys.path[:]
    modules = []
    for i in range(2):
        d = tmp_path / str(i) / "video_same"
        scene = d / "scenes" / "nested" / "scene_01.py"
        scene.parent.mkdir(parents=True)
        scene.write_text(f"VALUE = {i}\n")
        (d / "video.py").write_text("from .scenes.nested.scene_01 import VALUE\n")
        modules.append(projects.load_video(d))
        with projects.temporary_video(d) as preview:
            assert preview.VALUE == i
        assert sys.modules[modules[-1].__name__] is modules[-1]
    assert [m.VALUE for m in modules] == [0, 1]
    assert sys.path == original
    assert list(projects.project_scripts(d)) == [scene, d / "video.py"]


def test_source_hash(tmp_path, monkeypatch):
    root = tmp_path / "projects/video_test"
    monkeypatch.setattr(pipeline, "ROOT", root)
    monkeypatch.setattr(pipeline, "CORE_ROOT", tmp_path)
    digest = lambda: pipeline.source_hash().hexdigest()
    scene = root / "scenes/sub/scene_01.py"
    scene.parent.mkdir(parents=True)
    scene.write_text("v = 1")
    old = digest()
    scene.write_text("v = 2")
    assert digest() != old
    old = digest()
    scene.rename(scene.with_name("scene_02.py"))
    assert digest() != old
    old = digest()
    for name in ["build/preview/still.png", "build/clip_news/1.jpg", "build/mix.wav",
                 "scenes/__pycache__/x.pyc", "voice/.cache_voice.json"]:
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"generated")
    assert digest() == old
    for name in ["voice/moc_chu.json", "assets/sub/image.png", "../../core/ve_tay/anh.py",
                 "../../audio/design/dsp.py", "../../shaders/kit/a.frag"]:
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"source")
        assert digest() != old
        old = digest()


def test_voice_and_dashboard(tmp_path, monkeypatch):
    import shutil
    template = tmp_path / "projects/template"
    shutil.copytree(ROOT / "projects/template", template)
    monkeypatch.setattr(create_project, "ROOT", tmp_path)
    d = create_project.create("test")
    assert not (d / "build").exists()
    for name in ("test", "video_test", str(d)):
        assert loi_doc.project_folder(name, tmp_path) == d
    assert sorted(loi_doc.doc_kich_ban(d / "script.txt")) == [1, 2]
    monkeypatch.setattr(may_chu, "DU_AN", d.parent)
    monkeypatch.setattr(may_chu.da_dang, "THANH_PHAM", tmp_path / "outputs")
    monkeypatch.setattr(may_chu, "CHO", tmp_path / "data/requests/cho")
    monkeypatch.setattr(may_chu, "XONG", tmp_path / "data/requests/xong")
    monkeypatch.setattr(may_chu, "DE_XUAT", tmp_path / "data/proposals")
    may_chu.DE_XUAT.mkdir(parents=True)
    proposal = "de_xuat_chu_de_2026-12-17.md"
    (may_chu.DE_XUAT / proposal).write_text("test")
    assert may_chu.ds_de_xuat() == [proposal]
    assert may_chu.ds_video()[0]["so_khung"] == 2
    assert may_chu.ds_video()[0]["tieu_de_dang"].strip() == (d / "title.txt").read_text("utf8").strip()
    may_chu.ghi_yeu_cau({"loai": "duyet_kich_ban", "ten": d.name})
    assert may_chu.ds_video()[0]["da_bam_duyet"]


def test_feeds_and_routes():
    import yaml
    assert thu_thap.NGUON == ROOT / "references/feeds.yaml"
    assert yaml.safe_load(thu_thap.NGUON.read_text("utf8"))["phat_hien"]
    assert thu_thap.OUT == may_chu.TIN == ROOT / "data/news"
    assert may_chu.HANG == ROOT / "data/requests"
    assert may_chu.DE_XUAT == ROOT / "data/proposals"
    for file in ("web/app.js", "web/may_chu.py"):
        assert "/api/de_xuat/" in (ROOT / file).read_text("utf8")


def test_shared_assets(tmp_path, monkeypatch):
    from core import the_chu
    local, shared = tmp_path / "video_test/assets", tmp_path / "assets"
    for d in [local, shared]:
        d.mkdir(parents=True)
    monkeypatch.setattr(the_chu, "VIDEO_DIR", local.parent)
    monkeypatch.setattr(the_chu, "ASSETS", shared)
    (shared / "sample.png").write_bytes(b"shared")
    assert the_chu.find_asset("sample") == shared / "sample.png"
    (local / "sample.png").write_bytes(b"local")
    assert the_chu.find_asset("sample") == local / "sample.png"


def test_visual_fixtures():
    import numpy as np
    from examples.visual03a.verify import LOCAL, CASES
    with np.load(LOCAL / "samples.npz") as samples:
        assert len(samples.files) == 25
        for name, (_, seconds, _, stills) in CASES.items():
            for path in stills.values():
                assert (LOCAL / path).is_file()
            for i in {0, 30, 90, 165, 171, 240, seconds*60-1, *stills}:
                assert samples[f"{name}-mp4-{i}"].shape == (240, 135, 3)


def test_reference_is_read_only(tmp_path, monkeypatch):
    from datetime import datetime
    from web import da_dang
    name = "video_kinh_roman_v2"
    output = tmp_path / "outputs" / (name + ".mp4")
    reference = tmp_path / "references/roman_v2.mp4"
    output.parent.mkdir()
    reference.parent.mkdir()
    reference.write_bytes(b"reference")
    monkeypatch.setattr(da_dang, "THANH_PHAM", output.parent)
    project = tmp_path / "projects" / name
    project.mkdir(parents=True)
    assert projects.viewing_path(output) == reference
    assert may_chu.thong_tin_video(project, {})["reference"]
    assert da_dang.mp4_cua(name) == output
    output.write_bytes(b"other")
    assert projects.viewing_path(output) == output
    da_dang.danh_dau(name, bay_gio=datetime.now())
    assert output.read_bytes() == b"other" and reference.read_bytes() == b"reference"
    output.rename(tmp_path / "other.mp4")
    assert projects.viewing_path(output) == reference


def test_shared_primitives():
    import numpy as np
    from core import the_chu, visual
    from core.engine import Layer
    from geometry import hinh_hoc as geo
    for axis in [(0, -1, 0), (1, 0, 0), (1, 2, 3)]:
        np.testing.assert_allclose(geo.align_y(axis)[:3, 1],
                                   np.asarray(axis)/np.linalg.norm(axis), atol=1e-6)
    for mesh in [geo.arc_mesh(), geo.stars_mesh(5)]:
        assert len(mesh.vertices) and np.isfinite(mesh.vertices).all()
    assert geo.thien_ha_xoan(30)[0].shape == (30, 3)
    layer = Layer()
    the_chu.gauge(layer, 400, 400, 90, .5, label="A")
    the_chu.thanh_do(layer, 200, 800, 400, .6, [(.3, "B")])
    assert layer.groups
    pen = visual.Pen((1080, 1920))
    def icon(p):
        visual.dots(p, "ffaa00", [0, 10], [0, 10], 3)
    visual.stamp(pen, icon, 60, 70, a=.5)
    visual.stamp(pen, icon, 80, 70)
    np.testing.assert_allclose(pen.batch[1][:, 0] - pen.batch[0][:, 0], 20, atol=1e-5)
    np.testing.assert_allclose(pen.batch[0][:, 13] * 2, pen.batch[1][:, 13])
