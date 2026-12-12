"""Lấy mốc thời gian từng chữ trong voice để phụ đề khớp lời đọc thật.

Bước 1 (GPU, faster-whisper large-v3, môi trường omnivoice — script tự chạy lại bằng Python đúng):
    python cong_cu/moc_phu_de.py <ten>
    → video_<ten>/voice/moc_chu.json  {"01": [[chữ, giây bắt đầu, giây kết thúc], ...], ...}
Bước 2 (trong video.py, Python 3.9): cues_tu_moc(Path(voice), {khung: danh_sách_cụm}) → CUES
    danh_sách_cụm = [(chữ cụm, t0 hoạt hình, t1), ...] như the_gioi.cum() trả về.
"""
import difflib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENV_PY = ROOT / "tts_env" / "omnivoice" / ".venv" / "Scripts" / "python.exe"


def _chuan(w):
    return re.sub(r"[^\wÀ-ỹ]", "", w.lower())


def tach_chu(text):
    """Chữ đã đọc thành lời (số → chữ, phiên âm), tách theo khoảng trắng và gạch nối."""
    sys.path.insert(0, str(ROOT))
    try:
        from cong_cu.chuan_hoa_vb import chuan_hoa
        text = chuan_hoa(re.sub(r"[\[\]]", "", text))
    except Exception:
        text = re.sub(r"[\[\]]", "", text)
    return [w for w in (_chuan(x) for x in re.split(r"[\s\-–]+", text)) if w]


def cues_tu_moc(voice_dir, cum_theo_khung, lead=0.05):
    """{khung: [(giây audio, giây hoạt hình)]}: đầu mỗi cụm phụ đề rơi đúng lúc tiếng đầu của cụm được đọc."""
    p = Path(voice_dir) / "moc_chu.json"
    if not p.exists():
        return {}
    data = json.loads(p.read_text(encoding="utf-8"))
    out = {}
    for k, ds in cum_theo_khung.items():
        words = data.get("%02d" % k)
        if not words:
            continue
        heard, h_idx = [], []                        # chữ nghe được, đổi số → chữ như phía kịch bản
        for j, w in enumerate(words):
            for x in tach_chu(w[0]):
                heard.append(x)
                h_idx.append(j)
        expect, starts = [], []
        for c, t0, _ in ds:
            starts.append((len(expect), t0))
            expect += tach_chu(c)
        sm = difflib.SequenceMatcher(None, expect, heard, autojunk=False)
        map_e2h = {}
        for a, b, n in sm.get_matching_blocks():
            for j in range(n):
                map_e2h[a + j] = b + j
        pts, last_a, last_t = [], 0.0, 0.0
        for idx, t_anim in starts[1:]:
            j = next((map_e2h[i] for i in range(idx, min(idx + 3, len(expect))) if i in map_e2h), None)
            if j is None:
                continue
            t_audio = max(0.0, words[h_idx[j]][1] - lead)
            if t_audio > last_a + 0.2 and t_anim > last_t + 0.2:
                pts.append((round(t_audio, 3), round(t_anim, 3)))
                last_a, last_t = t_audio, t_anim
        out[k] = pts
    return out


def _nap_dll():
    import torch
    lib = Path(torch.__file__).parent / "lib"
    if hasattr(os, "add_dll_directory"):
        os.add_dll_directory(str(lib))
    os.environ["PATH"] = str(lib) + os.pathsep + os.environ.get("PATH", "")


def main():
    if Path(sys.executable).resolve() != VENV_PY.resolve() and VENV_PY.exists():
        sys.exit(subprocess.call([str(VENV_PY), __file__, *sys.argv[1:]]))
    ten = sys.argv[1]
    vd = ROOT / "du_an" / ("video_" + ten) / "voice"
    _nap_dll()
    from faster_whisper import WhisperModel
    model = WhisperModel("large-v3", device="cuda", compute_type="float16")
    out = {}
    for f in sorted(vd.glob("khung_[0-9][0-9].wav")):
        import librosa
        y, _ = librosa.load(str(f), sr=16000, mono=True)       # tự giải mã (bản av trong venv lệch faster-whisper)
        segs, _ = model.transcribe(y, language="vi", beam_size=5, word_timestamps=True, vad_filter=False)
        ws = [[w.word.strip(), round(w.start, 3), round(w.end, 3)] for s in segs for w in s.words]
        out[f.stem[-2:]] = ws
        print(f.name, len(ws), "chữ:", " ".join(w[0] for w in ws))
    (vd / "moc_chu.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    print("Đã ghi", vd / "moc_chu.json")


if __name__ == "__main__":
    main()
