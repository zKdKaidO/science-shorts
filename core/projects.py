"""Nạp video.py như một package riêng, dùng chung cho render và preflight."""
import hashlib
import importlib.util
import json
import os
import sys
from contextlib import contextmanager
from pathlib import Path


def _namespace(directory):
    return "_shorts_" + hashlib.sha256(str(directory).encode()).hexdigest()


def _clear(name):
    for key in tuple(sys.modules):
        if key == name or key.startswith(name + "."):
            sys.modules.pop(key, None)


def _foley(module, directory):
    """Optional project-only, voice and recorded effects mix for a V2 script."""
    sheet = directory / "assets" / "foley.json"
    if not sheet.is_file():
        return
    if sheet.is_symlink() or sheet.stat().st_size > 65536:
        raise ValueError("Bảng âm hiện trường không hợp lệ")
    data = json.loads(sheet.read_text("utf-8"))
    cfg = module.AM_THANH
    if (cfg.get("phien_ban") != 2 or data.get("script") !=
            hashlib.sha256((directory / "script.txt").read_bytes()).hexdigest()):
        raise ValueError("Bảng âm hiện trường không khớp kịch bản V2")
    cues = data["cue"]
    for row in cues:
        if (set(row) != {"khung", "t", "am", "muc", "ly_do"}
                or not row["am"].startswith("mau:") or not row["ly_do"].strip()
                or not -40 <= row["muc"] <= -20 or not 0 <= row["t"] <= 90):
            raise ValueError("Kiểm tra mẫu âm thanh và mốc trong foley.json")
    module.AM_THANH = dict(cfg, nhac=None, ambience=None,
                           sfx=dict(cue=cues, duck_db=-3))


def load_video(directory):
    directory = Path(directory).resolve()
    name = _namespace(directory)
    _clear(name)
    spec = importlib.util.spec_from_file_location(
        name, directory / "video.py", submodule_search_locations=[str(directory)])
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    # Loading a reviewed project must never add untracked code to its source tree.
    bytecode = sys.dont_write_bytecode
    try:
        sys.dont_write_bytecode = True
        spec.loader.exec_module(module)
        _foley(module, directory)
    except BaseException:
        _clear(name)
        raise
    finally:
        sys.dont_write_bytecode = bytecode
    return module


@contextmanager
def temporary_video(directory):
    name = _namespace(Path(directory).resolve())
    previous = {k: v for k, v in sys.modules.items()
                if k == name or k.startswith(name + ".")}
    try:
        yield load_video(directory)
    finally:
        _clear(name)
        sys.modules.update(previous)


def project_scripts(directory):
    return sorted(p for p in _files(directory) if p.suffix == ".py")


def _files(folder):
    for base, dirs, names in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".")
                         and d not in {"build", "__pycache__"})
        for filename in sorted(names):
            if not filename.startswith("."):
                yield Path(base) / filename


def inputs(project, root):
    """Băm cả đường dẫn tương đối. WAV giọng được kiểm tra riêng theo cảnh."""
    for label, folder in [("project", project)] + [
            (name, root / name) for name in
            ("core", "audio", "geometry", "tools", "shaders", "assets")]:
        for path in _files(folder):
            rel = path.relative_to(folder)
            if path.suffix in (".pyc", ".pyo"):
                continue
            # signature() đã băm cả voice và bản phối theo khung.
            if label == "project" and rel.parts[0] == "voice" and path.suffix != ".json":
                continue
            if label == "audio" and rel.parts[0] == "library" and path.suffix not in (".json", ".csv"):
                continue
            yield label + "/" + rel.as_posix(), path


def viewing_path(output):
    """Chỉ dùng để xem. Ghi bản dựng và dọn theo lịch luôn giới hạn ở outputs."""
    output = Path(output)
    if output.name == "video_kinh_roman_v2.mp4" and not output.is_file():
        reference = output.parent.parent / "references" / "roman_v2.mp4"
        if reference.is_file():
            return reference
    return output
