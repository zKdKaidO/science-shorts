"""Build caption rows from the approved display text, keeping the director's accents."""
import re
from functools import lru_cache

from tools.loi_doc import tokens

TERMS = ("nhiệt độ|độ C|đầu đo|loại nhựa|ô cửa|thang đo|áp suất|Thái Bình Dương|âm thanh|"
         "độ cao|thính giác|tín hiệu|điện thế|tế bào|lông cảm giác|nước ngầm|vệ tinh|"
         "khối lượng|Ấn Độ|khối nước|mét khối|phương hướng|khoảng cách|tốc độ|vận tốc|"
         "đường hầm|tinh bột|hạt ngô|vết nứt|ứng suất|thủy tinh|cà phê|mặt thoáng|"
         "hình dạng|điểm mù|võng mạc|tắc kè|bề mặt|khúc uốn|hình ảnh|ánh sáng|"
         "hành tinh|ngôi sao|quỹ đạo|sinh vật|đáy biển|lưu lượng|mặt cắt|diện tích|"
         "bể bơi|mực nước|tần số|dao động|đồng hồ|thạch anh|phân cực|thời tiết|"
         "hợp kim|kim loại|tinh thể|xơ giấy|bọt khí|tái chế|mưa đá|đường kính|"
         "dung môi|sắc ký|không thể|có thể|ít nhất|chưa đủ|không phải").split("|")


def cue_options(text):
    """Only offer unique, contiguous cues, so later occurrences keep their own timing."""
    words = list(re.finditer(r"\w+", text))
    result = {}
    for i in range(len(words)):
        for j in range(min(len(words), i + 4), min(len(words), i + 8) + 1):
            phrase = text[words[i].start():words[j - 1].end()]
            if len(tokens(phrase)) >= 2 and text.casefold().count(phrase.casefold()) == 1:
                result[str(i + 1)] = phrase
                break
    return result


def resolve(text, phrase):
    """Restore original case and punctuation only. Never infer missing or changed words."""
    if not isinstance(phrase, str) or not tokens(phrase):
        raise ValueError("Cần cụm chữ có trong bản lời.")
    pattern = r"(?<!\w)" + r"\W+".join(map(re.escape, tokens(phrase))) + r"(?!\w)"
    match = re.search(pattern, text, re.I)
    if not match:
        raise ValueError("Cụm không có trong lời gốc: " + phrase[:90])
    return match[0]


def make_rows(text, keep, accents, anchors, color, *, onsets=None):
    from core.chu_dong import _metrics, _check_breaks
    if (not isinstance(anchors, list) or not 1 <= len(anchors) <= 3 or
            any(not isinstance(s, str) or not re.fullmatch("[tmb][lcr]", s) for s in anchors)):
        raise ValueError("Cần 1–3 vị trí chữ theo góc máy.")
    if not isinstance(color, str) or not re.fullmatch("[0-9a-fA-F]{6}", color):
        raise ValueError("Cần màu RGB sáu ký tự.")
    words = text.split()
    n = len(words)
    offsets = [0]
    for word in words:
        offsets.append(offsets[-1] + len(tokens(word)))
    blocked = set()
    emphasis = set()
    for term in keep + accents:
        for match in re.finditer(r"(?<!\w)" + re.escape(term) + r"(?!\w)", text, re.I):
            start = len(text[:match.start()].rstrip("“‘(\"").split())
            end = start + len(term.split())
            blocked.update(range(start + 1, end))
            if term in accents:
                emphasis.add((start, end))
    for i in range(1, n):
        try:
            _check_breaks(words[i-1:i+1], [])
        except ValueError:
            blocked.add(i)

    @lru_cache(None)
    def best(i):
        if i == n:
            return 0., []
        candidates = []
        for j in range(i + 1, min(i + 12, n) + 1):
            if j in blocked:
                continue
            phrase = " ".join(words[i:j])
            strong = (i, j) in emphasis
            line = ("*" if strong else "") + phrase
            score = 2 + .5 * (j - i - 5)**2
            if strong:
                score = -9
            if onsets is not None:
                start, stop = offsets[i], offsets[j]
                if stop == start:
                    continue
                if (stop-start >= 5 and onsets[start] == onsets[stop-1]
                        and tokens(phrase) not in [tokens(term) for term in keep]):
                    continue
                if stop < len(onsets) and onsets[stop-1] == onsets[stop]:
                    score += 12
            if re.search(r'[.!?,…]["”)]?$', phrase):
                score -= 3
            if re.search(r'[.!?…]["”)]?\s', phrase):
                score += 13
            # “Bạn được | *xoay quả trứng” is a continuous phrase on two lines.
            # Don't penalize the lead-in when the following line carries the accent.
            if (not any(start == j for start, _ in emphasis) and
                    words[j-1].lower() in ("của", "các", "những", "một", "đã", "đang", "sẽ",
                                           "không", "được", "ở", "và", "với", "từ", "đến",
                                           "vừa", "lại", "cũng", "để", "khi", "rất")):
                score += 5
            if j < n and words[j].lower().strip(".,?!") in ("ấy", "này", "kia", "đó"):
                score += 3
            if j < n and words[j].lower() in ("khi", "vì", "nếu", "nhưng", "mà", "để", "rồi", "thì"):
                score -= 1.5
            cost, rest = best(j)
            if cost < float("inf"):
                candidates.append((score + cost, line, rest))
        for score, line, rest in sorted(candidates, key=lambda item: item[0]):
            try:
                _metrics(line, line.startswith("*"), False)
            except ValueError:
                continue
            return score, [line] + rest
        return float("inf"), []

    lines = best(0)[1]
    if not lines:
        raise ValueError("Cụm cần giữ quá rộng. Chọn thuật ngữ ngắn hơn trong câu " + text[:45])
    rows = []
    at = 0
    while at < len(lines):
        take = 1
        if (at + 1 < len(lines) and not re.search(r'[.!?…]["”)]?$', lines[at]) and
                not (lines[at].startswith("*") and lines[at+1].startswith("*"))):
            take = 2
        anchor = anchors[at * len(anchors) // len(lines)]
        rows.append([anchor, "word", color, "|".join(lines[at:at+take])])
        at += take
    return rows


def compose(display, scenes, options):
    if not isinstance(scenes, list) or len(scenes) != len(display):
        raise ValueError("Thiếu thiết kế theo từng khung")
    for k, scene in enumerate(scenes, 1):
        try:
            if not isinstance(scene, dict):
                raise ValueError("Cần mô tả cảnh")
            text = display[k]
            cue = str(scene.get("trigger", ""))
            if cue in options[k]:
                scene["trigger"] = options[k][cue]
            else:
                scene["trigger"] = resolve(text, cue)
            for key in ("keep", "accents"):
                if not isinstance(scene.get(key, []), list):
                    raise ValueError("Cần danh sách " + key)
                scene[key] = [resolve(text, term) for term in scene.get(key, [])]
            for term in TERMS:
                if term.lower() in text.lower() and re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", text, re.I):
                    if term not in scene["keep"]:
                        scene["keep"].append(term)
            scene["typography"] = make_rows(text, scene["keep"], scene["accents"],
                                            scene.get("anchors"), scene.get("color"))
        except ValueError as exc:
            raise ValueError(f"Khung {k:02} · {exc}") from exc


def regroup(text, scene, marks, duration, *, reflow=True):
    """Move card boundaries around indivisible ASR groups without guessing word times."""
    from core.chu_dong import _times, plain, _check_breaks
    starts = _times(text, duration, marks)
    lines, total = [], 0
    keep = [tokens(s) for s in scene["keep"]]
    for row, (anchor, _, color, content) in enumerate(scene["typography"]):
        for line in content.split("|"):
            size = len(tokens(line))
            times = starts[total:total+size]
            parts = line.split()
            if size >= 5 and len(set(times)) == 1 and tokens(line) not in keep:
                choices = sorted(range(1, len(parts)), key=lambda n: (parts[n-1] not in ("trăm", "nghìn", "triệu", "tỷ"), abs(2*n-len(parts))))
                for n in choices:
                    left, right = " ".join(parts[:n]), " ".join(parts[n:])
                    try:
                        trial = [plain(x[3].lstrip("*")) for x in lines] + [plain(left.lstrip("*")), plain(right)]
                        trial.append(" ".join(text.split()[sum(len(x.split()) for x in trial):]))
                        _check_breaks(trial, scene["keep"])
                    except ValueError:
                        continue
                    count = len(tokens(left))
                    lines.append((row, anchor, color, left, times[:count]))
                    line, times = right, times[count:]
                    break
            lines.append((row, anchor, color, line, times))
            total += size
    if total != len(starts) or not marks:
        raise ValueError("Cần mốc lời thật để điều chỉnh chữ.")

    @lru_cache(None)
    def group(i):
        if i == len(lines):
            return 0, []
        options = []
        for j in range(i+1, min(i+3, len(lines))+1):
            if j < len(lines) and lines[j-1][4][-1] == lines[j][4][0]:
                continue
            block = lines[i:j]
            if sum(line[3].startswith("*") for line in block) > 1:
                continue
            words = [token for line in block for token in tokens(plain(line[3]))]
            if len(words) >= 5 and block[0][4][0] == block[-1][4][-1] and words not in keep:
                continue
            cost, tail = group(j)
            if cost == float("inf"):
                continue
            _, anchor, color, _, _ = lines[i]
            cost += sum(line[0] != lines[i][0] for line in block)
            if j < len(lines) and lines[j-1][0] == lines[j][0]:
                cost += 3
            options.append((cost, [[anchor, "word", color, "|".join(line[3] for line in block)]] + tail))
        return min(options, key=lambda x: x[0], default=(float("inf"), []))

    rows = group(0)[1]
    if not rows and reflow:
        # Two long aligned groups (e.g. adjacent years) can link more than
        # three lines. Reconsider line breaks without moving any audio cue.
        prior = scene["typography"]
        revised = make_rows(text, scene["keep"], scene.get("accents", []),
                            scene.get("anchors") or [prior[0][0]], prior[0][2],
                            onsets=starts)
        return regroup(text, dict(scene, typography=revised), marks, duration, reflow=False)
    if not rows:
        raise ValueError("Không thể giữ trọn cụm có chung mốc WAV trên một thẻ.")
    return rows


def fit_recording(p):
    from copy import deepcopy
    from types import SimpleNamespace
    from tools import loi_doc as ld, visual_direction as art
    from core.chu_dong import layout
    plan = deepcopy(p.job["plan"])
    marks = ld.nhip_chu(p.project / "voice")
    display = p.data("voice/loi_doc.json")["khung"]
    for k, scene in enumerate(plan, 1):
        text = display[f"{k:02d}"]["hien_thi"]
        timing = marks.get(f"{k:02d}", ())
        duration = p.job["durations"][k-1]
        for attempt in range(2):
            try:
                cards = layout(text, scene["typography"], duration, timing, keep=scene["keep"])
                obj = SimpleNamespace(cards={k: cards}, GIU_CUM={k: scene["keep"]})
                art.check_rhythm(obj, {k: text}, marks)
                break
            except ValueError as exc:
                if attempt or f"scenes/scene_{k:02d}.py" in p.job["files"]:
                    raise ValueError(f"Khung {k:02} · {exc}") from exc
                scene["typography"] = regroup(text, scene, timing, duration)
    return plan
