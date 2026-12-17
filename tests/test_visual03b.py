"""Offline CPU regressions. Does not contact Claude, synthesize voice or write project output."""
import math
from pathlib import Path
import re
import shutil

import numpy as np
import pytest

from core.cong_thuc import draw_formula, formula
from core.engine import Layer, size_of
from examples.visual03b.binary import EQUATIONS, state

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("src", EQUATIONS)
def test_equations(src):
    image = formula(src, color="#123456")
    assert image.mode == "RGBA" and image is formula(src, color="#123456")
    assert image.info["scale"] == 2
    mask = np.array(image.getchannel("A"))
    assert mask.max() > 230 and np.any((mask > 0) & (mask < 255))
    assert not mask[[0, -1]].any() and not mask[:, [0, -1]].any()
    assert image.getpixel((0, 0)) == (18, 52, 86, 0)


@pytest.mark.parametrize("bad", [
    "", "$x$", r"\frac{1}", r"x^^2", r"\input{foo}", r"\includegraphics{file}",
    r"\write18{echo nope}", r"\openin", r"\hspace{99999999}", r"\unknown{x}",
    r"\def\x{2}", "x\nx", "x"*257, "x_{1", r"\sqrt{",
])
def test_reject(bad):
    layer = Layer()
    with pytest.raises(ValueError):
        draw_formula(layer, bad)
    assert not layer.groups


def test_cache_and_fit():
    base = formula("x")
    for opts in (dict(size=78),dict(color="#0e335a"),dict(scale=3),dict(padding=10),dict(font="cm")):
        assert formula("x", **opts) is not base
    with pytest.raises(ValueError):
        formula("x", font="../other")
    layer = Layer()
    box = (350, 400, 620, 560)
    l,t,r,b = draw_formula(layer, EQUATIONS[2], -10, 3000, box=box, size=144)
    assert 350 <= l < r <= 620 and 400 <= t < b <= 560
    w,h = size_of(layer.groups[0][0])
    assert math.isclose(w/h,(r-l)/(b-t))
    with pytest.raises(ValueError):
        draw_formula(layer, "x", box=(0,0,50,0))


def test_orbit():
    for i in range(361):
        _,a,b = state(i/60)
        assert math.isclose(math.dist(a,b),450)
        np.testing.assert_allclose(2*np.array(a)+b, [0,0], atol=1e-9)
    assert state(0)==state(6)


def test_skills():
    for name in ("planning","illustration","animation","composition","review"):
        src = ROOT/".claude"/"skills"/("visual-"+name)/"SKILL.md"
        content = src.read_text(encoding="utf8")
        header = content.split("---\n")[1]
        assert header.startswith(f"name: visual-{name}\ndescription: ")
        for link in re.findall(r"\]\((\.\./[^)]+)\)",content):
            assert (src.parent/link).is_file()
        if name != "review":
            assert "~~~python" in content


def test_new_project(tmp_path, monkeypatch):
    import create_project
    monkeypatch.setattr(create_project, "ROOT", tmp_path)
    template = ROOT/"projects"/"template"
    shutil.copytree(template,tmp_path/"projects"/"template",
                    ignore=shutil.ignore_patterns("build", "voice", "__pycache__"))
    new = create_project.create("test_hinh")
    for path in ("assets/CREDIT.txt","shot_plan.md","scenes/scene_01.py","scenes/scene_02.py","captions.py"):
        assert (new/path).read_bytes()==(template/path).read_bytes()
    assert "test_hinh".capitalize() not in (new/"video.py").read_text(encoding="utf8")
    assert "Test hinh" in (new/"video.py").read_text(encoding="utf8")
