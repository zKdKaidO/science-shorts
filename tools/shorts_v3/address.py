"""Check the same audience-facing copy in hand-written and generated Shorts."""
import re

from . import uses_classroom_address


def is_v3(script):
    return bool(re.search(r"(?im)^\*\*Quy trình:\*\*\s*Science Shorts V3\s*$", script))


def address_errors(directory, *, voice=None, module=None):
    """Yield file/field pairs. Leave old workflows and editorial notes alone."""
    path = directory / "script.txt"
    if not path.is_file():
        return
    script = path.read_text(encoding="utf-8-sig", errors="replace")
    if not is_v3(script):
        return
    for number, line in enumerate(script.splitlines(), 1):
        if re.match(r"^(?:# |### Khung |\*\*(?:Góc \d+|Mở \d+|Voice|Hình ảnh & chuyển động):\*\*)", line.strip()):
            if uses_classroom_address(line):
                yield path, f"dòng {number}"
    title = directory / "title.txt"
    if title.is_file():
        for number, line in enumerate(title.read_text("utf-8-sig").splitlines(), 1):
            if uses_classroom_address(re.sub(r"https?://\S+", "", line)):
                yield title, f"dòng {number}"
    if voice is not None:
        for k, row in voice.items():
            if any(uses_classroom_address(row[key]) for key in ("hien_thi", "tts")):
                yield path, f"lời sau chuẩn hóa khung {k}"
        return
    spoken = directory / "voice" / "van_ban_da_doc.txt"
    if spoken.is_file() and uses_classroom_address(spoken.read_text("utf-8-sig")):
        yield spoken, "lời đã thu"
    if module is not None:
        if uses_classroom_address(str(getattr(module, "TEN", ""))):
            yield directory / "video.py", "tiêu đề"
        for key in ("DAN_CHU", "CUM"):
            captions = getattr(module, key, None)
            if isinstance(captions, dict):
                for k, rows in captions.items():
                    if uses_classroom_address(str(rows)):
                        yield directory / "video.py", f"phụ đề {key} khung {k}"
