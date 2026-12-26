"""Tách hình từ đoạn phim trống xoay đã bỏ âm thanh."""
from pathlib import Path
import sys
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[1]))
from core.tu_lieu import chuan_bi_clip
if __name__ == "__main__":
    folder=here/'build/clip_drum'
    if not folder.exists():
        chuan_bi_clip(here/'assets/drum.ogv',folder,0,4.9,fps=25)
