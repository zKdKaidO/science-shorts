"""Mốc vẽ theo TỪ KHOÁ trong lời đọc của khung.

    from core.ve_tay import moc_khung
    M = moc_khung(Path(__file__).parent, 1, 9.5)          # thư mục video, số khung, D gốc trong KHUNG
    b.ve_chu("1,5 triệu+", ..., t0=M("triệu"))           # bắt đầu vẽ đúng lúc đọc chữ "triệu"
    b.ve_svg("user", ..., t0=M("người", lech=-0.2, lan=2))

- Có voice/moc_chu.json (python tools/moc_phu_de.py <ten>): lấy giây đọc thật của từ, đổi sang giây
  hoạt hình theo cách pipeline co giãn (không CUES): u = giây audio × D gốc / (độ dài voice + PAD).
- Chưa có: ước theo số tiếng trong câu **Voice:** của script.txt, nhịp 3,5 tiếng/s (luật kênh).
Từ khoá không có trong lời -> ValueError (bắt lỗi sớm khi viết khung)."""
import difflib
import json
import re
import wave
from functools import lru_cache
from pathlib import Path

NHIP = 3.5
PAD = 0.35
_TIEU_DE = re.compile(r"^###\s+Khung\s+(\d+)")
_VOICE = re.compile(r"^\*\*Voice:\*\*\s*(.+)$")


def _chuan(w):
    return re.sub(r"[^\wÀ-ỹ]", "", w.lower())


def tach_chu(text):
    try:
        from tools.chuan_hoa_vb import chuan_hoa
        text = chuan_hoa(re.sub(r"[\[\]]", "", text))
    except Exception:
        text = re.sub(r"[\[\]]", "", text)
    return [w for w in (_chuan(x) for x in re.split(r"[\s\-–]+", text)) if w]


@lru_cache(maxsize=16)
def _loi(thu_muc):
    out, k = {}, None
    p = Path(thu_muc) / "script.txt"
    if not p.exists():
        return out
    for dong in p.read_text(encoding="utf-8").splitlines():
        m = _TIEU_DE.match(dong)
        if m:
            k = int(m.group(1))
            continue
        m = _VOICE.match(dong.strip())
        if m and k is not None and k not in out:
            out[k] = m.group(1).strip()
    return out


def _do_dai_wav(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / float(w.getframerate())


def _tim(day, khoa, lan):
    n, dem = len(khoa), 0
    for i in range(len(day) - n + 1):
        if day[i:i + n] == khoa:
            dem += 1
            if dem == lan:
                return i
    return None


def moc_khung(thu_muc, khung, D):
    """-> moc(tu_khoa, lech=0.0, lan=1): giây hoạt hình (u) lúc bắt đầu đọc từ khoá (lần thứ `lan`)."""
    thu_muc = Path(thu_muc)
    loi = _loi(str(thu_muc)).get(int(khung), "")
    mong = tach_chu(loi)
    nghe, gio = None, None
    f = thu_muc / "voice" / "moc_chu.json"
    wav = thu_muc / "voice" / "khung_{:02d}.wav".format(int(khung))
    if f.exists() and wav.exists():
        data = json.loads(f.read_text(encoding="utf-8")).get("%02d" % int(khung))
        if data:
            nghe, gio = [], []
            for w, t0, _ in data:
                for x in tach_chu(w):
                    nghe.append(x)
                    gio.append(float(t0))
            he_so = float(D) / (_do_dai_wav(wav) + PAD)

    def moc(tu_khoa, lech=0.0, lan=1):
        khoa = tach_chu(tu_khoa)
        i = _tim(mong, khoa, lan)
        if i is None:
            raise ValueError("khung {}: không thấy '{}' (lần {}) trong lời đọc".format(khung, tu_khoa, lan))
        if nghe:
            sm = difflib.SequenceMatcher(None, mong, nghe, autojunk=False)
            ban_do = {a + j: b + j for a, b, n in sm.get_matching_blocks() for j in range(n)}
            j = next((ban_do[x] for x in range(i, min(i + 3, len(mong))) if x in ban_do), None)
            if j is not None:
                return max(0.0, gio[j] * he_so + lech)
        return max(0.0, i / NHIP + lech)

    moc.loi = loi
    return moc
