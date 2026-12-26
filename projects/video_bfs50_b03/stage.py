from pathlib import Path
from core.minh_hoa import Diagram
from tools import visual_direction as vd, loi_doc
from . import art

ROOT = Path(__file__).parent
plan, story = vd.read_plan(ROOT)
shots = vd.parse_plan(plan, story)
# Mốc hiển thị theo WAV. Từ ASR chưa chắc dùng chung nhịp với nhóm kề, không đoán giờ riêng.
marks = loi_doc.nhip_chu(ROOT / "voice") or {}
def at(k, phrase):
    return vd.phrase_start(marks.get(f"{k:02}", ()), phrase)

cue = {k: at(k, shots[k-1]["trigger"]) for k in story}

def show(k, img, add, u, D):
    position = cue[k] if cue[k] is not None else D/2
    d = Diagram(img, add, k, u, D, position, D, ROOT, art.THEME)
    d.when = lambda phrase: at(k, phrase)
    return art.draw(d)
