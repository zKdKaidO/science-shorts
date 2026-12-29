"""Design before drawing. A review belongs to the specific inputs it inspected."""
from hashlib import sha256
from pathlib import Path
import re


BRIEF = {
    "idea": "Điều cần thấy",
    "motif": "Mốc xuyên bài",
    "look": "Chất liệu và ánh sáng",
    "type": "Quan hệ chữ và hình",
}
SHOT = {
    "subject": "Chủ thể",
    "opening": "Hình đầu",
    "trigger": "Cụm lời đổi hình",
    "motion": "Chuyển động",
    "payoff": "Hình chốt",
    "composition": "Bố cục",
    "media": "Tư liệu",
    "qa": "Kiểm tra",
}
REVIEW = "## Soát hình "


def caption_box(card, pieces):
    """Use the very same positions as the compositor, including typeface and diacritics."""
    from core.engine import size_of
    boxes = []
    for im, x, y, scale, at, _ in pieces:
        w, h = size_of(im)
        w, h = w * scale / 2, h * scale / 2
        boxes.append((x-w, y-h, x+w, y+h))
    bounds = [round(op(b[i] for b in boxes)) for i, op in enumerate((min, min, max, max))]
    return dict(text=card.text, start=card.start, end=card.end, xyxy=bounds, onsets=card.onsets)


def phrase_start(words, phrase):
    """Return the first matching display group's onset. No duration-based timing guess."""
    from tools.loi_doc import tokens
    match = tokens(phrase)
    values = [(token, a) for word, a, b in words for token in tokens(word)]
    if match:
        for i, (_, a) in enumerate(values):
            if [s for s, _ in values[i:i+len(match)]] == match:
                return a
    return None


def filled(value):
    return (isinstance(value, str) and value.strip().casefold() not in
            {"", "-", "—", "...", "…", "todo", "tbd", "ok", "pass", "đạt"}
            and not value.lstrip().startswith("<"))


def validate(brief, shots, display):
    """Shared by the manual plan and the worker, including the first planning turn."""
    if not isinstance(shots, list) or not shots or len(shots) != len(display):
        raise ValueError("Thiếu thiết kế theo từng khung")
    for where, values, labels in [("Toàn bài", brief, BRIEF)] + [
            (f"Khung {k:02}", row, SHOT) for k, row in enumerate(shots, 1)]:
        for name, label in labels.items():
            if not isinstance(values, dict) or not filled(values.get(name)):
                raise ValueError(f"{where} thiếu {label}")
    seen = set()
    for k, row in enumerate(shots, 1):
        key = tuple(" ".join(row[name].casefold().split()) for name in ("opening", "motion", "payoff"))
        if key[0] == key[2] or key in seen:
            raise ValueError(f"Khung {k:02} chưa thể hiện thay đổi theo ý mới")
        seen.add(key)
        if not re.search(r"(?<!\w)" + re.escape(row["trigger"].strip()) + r"(?!\w)", display.get(k, ""), re.I):
            raise ValueError(f"Khung {k:02} cần cụm nguyên văn để đổi hình theo lời")


def _fields(text, names):
    pairs = {}
    for name, label in names.items():
        found = re.findall(r"(?m)^- " + re.escape(label) + r" — (.+)$", text)
        if len(found) == 1:
            pairs[name] = found[0].strip()
    return pairs


def parse_plan(text, display):
    parts = re.split(r"(?m)^## Khung (\d+)\b[^\n]*$", text.partition(REVIEW)[0])
    if [int(k) for k in parts[1::2]] != list(display):
        raise ValueError("Số khung trong shot_plan.md khác lời đã duyệt")
    rows = [_fields(section, SHOT) for section in parts[2::2]]
    validate(_fields(parts[0], BRIEF), rows, display)
    return rows


def _digest(h, label, path):
    h.update(label.encode() + b"\0")
    h.update(path.stat().st_size.to_bytes(8, "big"))
    with path.open("rb") as stream:
        for data in iter(lambda: stream.read(1024*1024), b""):
            h.update(data)


def design_id(project, plan):
    # Completion notes are written *after* looking at the PNGs. They never invalidate the design.
    from core.projects import inputs
    h = sha256(plan.partition(REVIEW)[0].rstrip().encode("utf8"))
    for name, path in inputs(project, Path(__file__).resolve().parents[1]):
        if name != "project/shot_plan.md" and (name.startswith("project/") or
                name.startswith(("core/", "geometry/", "shaders/", "assets/"))):
            _digest(h, name, path)
    for wav in sorted((project / "voice").glob("khung_*.wav")):
        _digest(h, wav.name, wav)
    return h.hexdigest()


def review_id(folder, indices, design):
    from PIL import Image
    h = sha256(design.encode())
    for k in indices:
        for pct in (15, 45, 75, 97):
            path = folder / f"khung_{k:02d}_{pct}.png"
            if not path.is_file():
                raise ValueError(f"Thiếu {path.name}. Chạy preview đủ các cảnh trước khi xuất.")
            with Image.open(path) as im:
                if im.info.get("ss-design") != design or im.info.get("ss-sample") != path.stem:
                    raise ValueError(f"{path.name} khác bản dựng hiện tại. Cần xem lại preview.")
                im.verify()
            _digest(h, path.name, path)
    return h.hexdigest()[:20]


def check_notes(plan, key, times):
    section = plan.partition(REVIEW)[2]
    if not section or section.splitlines()[0].strip() != key:
        raise ValueError(f"Chưa soát đúng bản. Xem preview rồi ghi {REVIEW}{key} trong shot_plan.md")
    checked = set()
    for idx, second, note in re.findall(r"(?m)^- (\d+) @ (\d+(?:\.\d+)?) s — (.+)$", section):
        i = int(idx)
        if i not in times or not 0 <= float(second) < times[i] or not filled(note):
            raise ValueError("Mốc kiểm hình chưa hợp lệ ở khung " + idx)
        checked.add(i)
    if (min(times) not in checked or max(times) not in checked
            or len(checked) < min(3, len(times))):
        raise ValueError("Thiếu nhận xét có mốc ở mở bài, cơ chế và kết luận")


def check_rhythm(module, display, marks=None):
    """Catch whole spoken sentences displayed on a single cue before encoding."""
    from core.chu_dong import _words, _check_breaks
    for k, voice in display.items():
        lines, beats, blocks = [], [], []
        if k in getattr(module, "BEATS", {}):
            for _, _, _, _, words, times in module.BEATS[k][-1]:
                lines.extend(s.lstrip("*") for s in words)
                block = [t if isinstance(t, tuple) else (t,) for t in times]
                beats.extend(block)
                blocks.append((" ".join(words), block))
        else:
            for card in getattr(module, "cards", {}).get(k, ()):
                lines.extend(s.lstrip("*").replace("~", " ") for s in card.lines)
                beats.extend(card.onsets)
                blocks.append((card.text, card.onsets))
        if not lines or " ".join(" ".join(lines).split()) != " ".join(voice.split()):
            raise ValueError(f"Khung {k:02} cần dàn đủ lời gốc và giữ nguyên đơn vị")
        keep = getattr(module, "GIU_CUM", {}).get(k, ())
        _check_breaks(lines, keep)
        atomic = {_term(term) for term in keep}
        known = marks.get(f"{k:02d}", ()) if marks is not None else ()
        for line, groups in blocks + [(line,[ts]) for line,ts in zip(lines, beats)]:
            if len(_words(line)) >= 5 and len({t for ts in groups for t in ts}) < 2 and _term(line) not in atomic:
                raise ValueError(f"Khung {k:02} hiện cả dòng dài một lúc. Kiểm mốc WAV của «{line}»")
        if marks is not None and not known and len(_words(voice)) >= 5:
            raise ValueError(f"Khung {k:02} chưa có mốc chữ đối chiếu được với WAV")
        if known and k in getattr(module, "BEATS", {}):
            compare_onsets(k, lines, beats, known)


def _term(line):
    from tools.loi_doc import tokens
    return tuple(tokens(line))


def compare_onsets(k, lines, beats, known):
    """Check the start of each *authored* reveal against the corresponding display group."""
    expected = [(token, a) for group, a, b in known for token in _term(group)]
    actual = []
    for line, starts in zip(lines, beats):
        words = line.split()
        if len(starts) == 1:
            starts = starts * len(words)
        if len(starts) != len(words):
            raise ValueError(f"Khung {k:02} thiếu mốc chữ")
        for word, at in zip(words, starts):
            actual.extend((token, at) for token in _term(word))
    if [w for w,_ in expected] != [w for w,_ in actual]:
        raise ValueError(f"Khung {k:02} lời căn theo WAV khác bản hiển thị")
    for j, ((word, at), (_, target)) in enumerate(zip(actual, expected)):
        if j and (actual[j-1][1] == at or expected[j-1][1] == target):
            continue  # An explicitly grouped phrase shares its first beat.
        if abs(at-target) > .20:
            raise ValueError(f"Khung {k:02} cần nghe lại «{word}» ở {target:.2f} s, chữ vào {at:.2f} s")


def read_plan(project):
    from tools import loi_doc as ld
    script = ld.doc_kich_ban(project / "script.txt")
    glossary = ld.tu_dien(project.parents[1] / "pronunciation.txt", project / "pronunciation.txt")
    display = {k: ld.tach(s, glossary)["hien_thi"] for k, s in script.items()}
    plan = (project / "shot_plan.md").read_text("utf-8")
    parse_plan(plan, display)
    return plan, display


def prepare(project, module, rows, folder, preview):
    from tools import loi_doc as ld
    plan, display = read_plan(project)
    if not set(display).issubset({r["k"] for r in rows}):
        raise ValueError("Bản dựng thiếu cảnh đã có lời")
    if not preview:
        check_rhythm(module, display, ld.nhip_chu(project / "voice"))
    design = design_id(project, plan)
    if not preview:
        times = {r["k"]: r["D"] for r in rows}
        check_notes(plan, review_id(folder, times, design), times)
    return design


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Kiểm kế hoạch trước khi viết cảnh. Chỉ đọc.")
    parser.add_argument("project")
    args = parser.parse_args()
    base = Path(__file__).resolve().parents[1] / "projects"
    project = (base / args.project).resolve()
    if project.parent != base:
        parser.error("Cần tên project trong projects/")
    try:
        _, display = read_plan(project)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Đủ thiết kế cho {len(display)} khung. Chưa kiểm hình hoặc âm thanh.")


if __name__ == "__main__":
    main()
