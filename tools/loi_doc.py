"""Lời đọc v2, dùng chung cho CLI TTS và renderer (không cần thư viện GPU)."""
import difflib
import hashlib
import json
import re
import warnings
import wave
from pathlib import Path

if __package__:
    from .chuan_hoa_vb import chuan_hoa
else:
    from chuan_hoa_vb import chuan_hoa


TIEU_DE = re.compile(r"^###\s+Khung\s+(\d+)")
DONG_VOICE = re.compile(r"^\*\*Voice:\*\*\s*(.+)$")


def project_folder(name, root):
    """CLI giọng và phụ đề nhận tên ngắn, mã video hoặc đường dẫn có kịch bản."""
    for path in (root / name, root / "projects" / name, root / "projects" / f"video_{name}"):
        if (path / "script.txt").is_file():
            return path
    raise SystemExit(f"Không tìm thấy script.txt cho {name}")


def doc_kich_ban(path):
    out, k = {}, None
    for dong in path.read_text(encoding="utf-8").splitlines():
        m = TIEU_DE.match(dong)
        if m:
            k = int(m.group(1))
            continue
        m = DONG_VOICE.match(dong.strip())
        if m and k is not None and k not in out:
            out[k] = m.group(1).strip()
    return out


def bam(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def doc(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def ghi(path, data):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1, allow_nan=False), encoding="utf8")
    tmp.replace(path)


def _cum(ten, value):
    am, *props = [s.strip() for s in value.split("|")]
    if not ten or not am or re.search(r"[{}|=\n]", ten + am):
        raise ValueError("Cần tên và cách đọc hợp lệ")
    d = dict(hien_thi=ten, doc=am)
    for prop in props:
        k, _, v = map(str.strip, prop.partition("="))
        if k not in ("toc", "loai", "ngon_ngu") or not v or k in d:
            raise ValueError("Thuộc tính phát âm sai " + prop)
        d[k] = float(v) if k == "toc" else v
    if not 1 <= d.setdefault("toc", 1.) <= 1.10:
        raise ValueError("Tốc độ ngoài [1, 1.10]")
    return d


def tu_dien(*paths):
    bang = {}
    for path in paths:
        if path is None or not Path(path).is_file():
            continue
        lines = Path(path).read_text(encoding="utf-8-sig").splitlines()
        # Chỉ khuôn mới chọn C. Không đoán ngôn ngữ của tên hay đổi cache dự án cũ.
        if any(line.strip() == "@nguyen_ban" for line in lines):
            bang = {k: v for k, v in bang.items()
                    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9 .'-]*", k)}
        for line in lines:
            if line.strip() == "@nguyen_ban":
                continue
            if line.strip() and not line.lstrip().startswith("#"):
                ten, _, value = line.partition("=")
                bang[ten.strip()] = _cum(ten.strip(), value)
    return bang


def tokens(s):
    return re.findall(r"\w+", s.casefold())


def tach(text, bang=None):
    """Cụm dài trước. Lệnh trong ngoặc thắng cả từ điển project."""
    bang = bang or {}
    pat = r"\{[^{}\n]*\}"
    if bang:
        pat += r"|(?<!\w)(?:" + "|".join(map(re.escape, sorted(bang, key=len, reverse=True))) + r")(?!\w)"
    parts, cum, i = [], [], 0
    for m in re.finditer(pat, text):
        whole = m.group()
        if whole.startswith("{"):
            name, _, value = whole[1:-1].partition("|")
            entry = _cum(name.strip(), value)
        else:
            entry = dict(bang[whole])
        parts.extend([text[i:m.start()], entry])
        cum.append(entry)
        i = m.end()
    parts.append(text[i:])
    if any(re.search(r"[{}|]|\b(?:toc|loai|ngon_ngu)\s*=", s) for s in parts if isinstance(s, str)):
        raise ValueError("Đánh dấu lời đọc không hợp lệ")
    display = "".join(s if isinstance(s, str) else s["hien_thi"] for s in parts)
    spoken = chuan_hoa("".join(s if isinstance(s, str) else s["doc"] for s in parts))
    # Một nhóm hiển thị có thể gồm nhiều token TTS, kể cả số và đơn vị.
    groups = []
    for s in parts:
        if isinstance(s, dict):
            groups.append([s["hien_thi"], tokens(chuan_hoa(s["doc"]))])
            s["nhom"] = len(groups)-1
            continue
        raw = re.findall(r"\S+", s)
        raw = [w for w in raw if tokens(w)]
        src = ["".join(tokens(w)) for w in raw]
        dst = tokens(chuan_hoa(s))
        for op, i, j, a, b in difflib.SequenceMatcher(None, src, dst, autojunk=False).get_opcodes():
            if op == "equal":
                groups.extend([[w, [t]] for w, t in zip(raw[i:j], dst[a:b])])
            elif i < j or a < b:
                groups.append([" ".join(raw[i:j]), dst[a:b]])
    ok = all(w and ts for w, ts in groups) and [t for _, ts in groups for t in ts] == tokens(spoken)
    return dict(hien_thi=display, tts=spoken, cum=cum, nhom=groups, tach_ok=ok)


def kiem_chu(text, loi):
    text = re.sub(r"[\[\]]", "", text)
    if re.search(r"[{}|]", text):
        raise ValueError("Phụ đề còn ký hiệu TTS")
    for c in loi["cum"]:
        am = c["doc"].casefold()
        if am != c["hien_thi"].casefold() and re.search(r"(?<!\w)" + re.escape(am) + r"(?!\w)", text.casefold()):
            raise ValueError("Dùng chữ hiển thị " + c["hien_thi"] + " trên phụ đề")


def bam_chu(words):
    raw = json.dumps([list(w[:3]) for w in words], ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


def can(loi, words, wav):
    """Chỉ xuất nhóm khớp liên tục, có biên ASR hợp lệ. Giữ nguyên khoảng của cả cụm."""
    sha = bam(wav)
    if loi["wav"] != sha:
        raise ValueError("WAV khác bản khai lời đọc")
    with wave.open(str(wav), "rb") as f:
        end = f.getnframes()/f.getframerate()
    nghe, index = [], []
    for i, w in enumerate(words):
        ts = tokens(chuan_hoa(w[0]))
        nghe.extend(ts)
        index.extend([i] * len(ts))
    exp = [t for _, ts in loi["nhom"] for t in ts]
    anchors = {}
    for i, j, n in difflib.SequenceMatcher(None, exp, nghe, autojunk=False).get_matching_blocks():
        anchors.update((i+k, j+k) for k in range(n))
    ds, low, start = [], [], 0
    for g, (ten, ts) in enumerate(loi["nhom"]):
        pos = [anchors.get(i) for i in range(start, start + len(ts))]
        start += len(ts)
        if not loi["tach_ok"] or None in pos or not pos or pos[-1]-pos[0]+1 != len(pos):
            low.append(g)
            continue
        l, r = index[pos[0]], index[pos[-1]]
        block = words[l:r+1]
        if ((l and words[l-1][2] > block[0][1]) or
                any(not 0 <= w[1] < w[2] <= end or len(w) < 4 or not .75 <= w[3] <= 1 for w in block)
                or any(x[2] > y[1] for x, y in zip(block, block[1:]))):
            low.append(g)
            continue
        if ds and ds[-1][2] > block[0][1]:
            low.append(g)
            continue
        ds.append([ten, block[0][1], block[-1][2]])
    return dict(wav=sha, chu_sha256=bam_chu(words), tts=loi["tts"], cum=loi["cum"], hien_thi=ds, thap=low,
                tin_cay="thap" if low or len(anchors) != len(nghe) or not ds else "cao",
                nguon="whisper-large-v3")


def moc(vd):
    """Không trộn timestamp v1 chưa xác minh vào một project có mốc v2."""
    vd = Path(vd)
    if not (vd / "moc_loi.json").is_file():
        path = vd / "loi_doc.json"
        if path.exists() and doc(path).get("bat_moc"):
            warnings.warn("Chưa căn lời v2, bỏ qua timestamp cũ")
            return {}
        return None
    m = doc(vd / "moc_loi.json")
    loi = doc(vd / "loi_doc.json")
    if m["phien_ban"] != 2 or loi["phien_ban"] != 2:
        raise ValueError("Sai phiên bản mốc")
    out = {}
    for k, row in m["khung"].items():
        info = loi["khung"].get(k)
        if not info or row["wav"] != bam(vd / ("khung_" + k + ".wav")) or any(
                row[key] != info[key] for key in ("wav", "tts", "cum")):
            raise ValueError("Mốc cũ khung " + k + ", cần căn lại")
        if row["tin_cay"] != "cao" or row["thap"]:
            warnings.warn("Bỏ mốc tự động khung " + k + " vì thiếu neo chắc chắn")
            continue
        with wave.open(str(vd / ("khung_" + k + ".wav")), "rb") as f:
            duration = f.getnframes() / f.getframerate()
        last = 0
        if [w[0] for w in row["hien_thi"]] != [g[0] for g in info["nhom"]]:
            raise ValueError("Mốc không khớp chữ hiển thị")
        for text, a, b in row["hien_thi"]:
            if not last <= a < b <= duration:
                raise ValueError("Biên mốc không hợp lệ")
            last = b
        out[k] = row["hien_thi"]
    return out


def nhip_chu(vd):
    """Display only. Use intact groups even when one uncertain word disables CUES.

    A run without anchors shares one display beat in the gap between verified
    neighbours. Never infer separate word times or promote the row to trusted.
    """
    vd = Path(vd)
    result = moc(vd) or {}
    if not (vd / "moc_loi.json").is_file():
        return result
    meta = doc(vd / "loi_doc.json")["khung"]
    raw = doc(vd / "moc_chu.json") if (vd / "moc_chu.json").is_file() else {}
    for k, row in doc(vd / "moc_loi.json")["khung"].items():
        if k in raw and row.get("chu_sha256") != bam_chu(raw[k]):
            raise ValueError("Mốc chữ đã đổi ở khung " + k)
        if k in result or not row["hien_thi"] or not meta[k].get("tach_ok"):
            continue
        groups = meta[k]["nhom"]
        low = set(row["thap"])
        known = [g[0] for i, g in enumerate(groups) if i not in low]
        if known != [mark[0] for mark in row["hien_thi"]]:
            raise ValueError("Mốc không khớp nhóm đã xác minh ở khung " + k)
        with wave.open(str(vd / ("khung_" + k + ".wav")), "rb") as f:
            end = f.getnframes()/f.getframerate()
        marks, pending = [], []
        seq = iter(row["hien_thi"])
        last = 0.
        for i, (word, _) in enumerate(groups):
            if i in low:
                pending.append(word)
                continue
            _, a, b = next(seq)
            if not last <= a < b <= end:
                raise ValueError("Mốc chữ ngoài WAV ở khung " + k)
            if pending and a > last:
                marks.append([" ".join(pending), last, a])
                pending.clear()
            marks.append([" ".join(pending + [word]), a, b])
            pending.clear()
            last = b
        if pending:
            if last < end:
                marks.append([" ".join(pending), last, end])
            else:
                marks[-1][0] += " " + " ".join(pending)
        result[k] = marks
    return result

