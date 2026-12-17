"""Tư liệu cục bộ, không cần video đã xuất bản, mạng, giọng hoặc GPU."""
from pathlib import Path
import re
import subprocess

import pytest
from PIL import Image

from core.engine import Layer, W, H
from core.tu_lieu import anh, clip, chuan_bi_clip, tu_lieu
from examples.visual03b import binary

ROOT = Path(__file__).resolve().parents[1]


def test_photo_independent_and_credits(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    layer = Layer()
    binary.photo(layer, None, 0, 1)
    photo, tag = binary.photo_assets()
    assert photo.size == (1920, 1920) and layer.groups[-1][0] is tag
    with pytest.raises(ValueError):
        tu_lieu(Layer(), photo, "  ")


def test_portrait_focus_pan_and_fade(tmp_path):
    src = tmp_path / "wide.png"
    im = Image.new("RGB", (160, 90), "red")
    im.paste("blue", (80, 0, 160, 90))
    im.save(src)
    for x, rgb in [(0, (255, 0, 0)), (1, (0, 0, 255))]:
        layer = Layer()
        a = anh(layer, src, .1, 0, 1, credit="Test", focus=(x, .5), zoom=(1, 1.2),
                pan=(900, -900), fade=.2)
        (photo, (frame,)), (_, (tag,)) = layer.groups
        assert a == frame[7] == tag[7] == .5
        assert photo.size == (W, H) and photo.getpixel((W//2, H//2))[:3] == rgb
        px, py, rx, ry = frame[:4]
        assert rx > W/2 and abs(px-W/2) <= rx-W/2 + 1e-6
        assert abs(py-H/2) <= ry-H/2 + 1e-6
    with pytest.raises(ValueError):
        anh(Layer(), src, 0, 0, 1, credit="Test", focus=(1.1, .5))


def test_clip_time_reverse_and_missing(tmp_path):
    folder = tmp_path / "clip_test"
    assert clip(Layer(), folder, 1, 0, 1, credit="Test") == 0
    folder.mkdir()
    with pytest.raises(FileNotFoundError):
        clip(Layer(), folder, .5, 0, 1, credit="Test")
    for n, color in enumerate(("red", "blue"), 1):
        Image.new("RGB", (9, 16), color).save(folder / f"{n:04d}.jpg")
    for t, channel in [(.1, 0), (.2, 2), (.9, 2), (.1, 0)]:
        layer = Layer()
        assert clip(layer, folder, t, 0, 1, credit="Test", fps=10, toc=.5, fade=0) == 1
        assert layer.groups[0][0].getpixel((1, 1))[channel] > 240
    with pytest.raises(ValueError):
        clip(Layer(), folder, 0, 0, 1, credit="Test", fps=0)


def test_prepare_and_overlay(tmp_path):
    src = tmp_path / "test.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i",
                    "testsrc2=size=320x180:rate=10:duration=1", str(src)], check=True)
    for crop in (False, True):
        folder = tmp_path / f"clip_{crop}"
        chuan_bi_clip(src, folder, .2, .3, fps=10, crop=crop)
        assert len(list(folder.glob("*.jpg"))) == 3
        with pytest.raises(FileExistsError):
            chuan_bi_clip(src, folder, 0, 1)
        layer = Layer()
        clip(layer, folder, .15, 0, .3, fps=10, credit="Test")
        photo = layer.groups[0][0]
        assert photo.size == (W, H)
        assert (max(photo.getpixel((W//2, 45))[:3]) > 50) == crop
    with pytest.raises(ValueError):
        chuan_bi_clip(src, tmp_path / "clip_empty", 9, .2)
    assert not (tmp_path / "clip_empty").exists()


def test_workflow_links():
    paths = [ROOT/"CLAUDE.md", ROOT/"projects/template/shot_plan.md",
             ROOT/"examples/visual03b/shot_plan.md", ROOT/"docs/workflow/ranking.md",
             ROOT/"docs/workflow/script.md"]
    paths.extend((ROOT/".claude/skills").glob("visual-*/SKILL.md"))
    for path in paths:
        text = path.read_text(encoding="utf8")
        for target in re.findall(r"\]\((?!https?://)([^)]+)\)", text):
            assert (path.parent / target.split("#")[0]).is_file(), (path, target)
        assert not re.search(r"projects[/\\]video_(?!<)[a-z0-9_]+", text), path
