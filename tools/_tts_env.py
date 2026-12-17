"""Tiện ích chung cho công cụ voice AI: chạy bằng Python của môi trường TTS riêng.

Môi trường duy nhất: tts_env/omnivoice/.venv (G-OmniVoice — bản D đã chốt, faster-whisper, librosa).
Không dùng Python 3.9 render. Gọi `python tools/xxx.py` bằng Python nào cũng được:
script tự chạy lại bằng Python đúng.
"""
import os
import subprocess
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent          # thư mục project
TTS_PY = GOC / "tts_env" / "omnivoice" / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def dam_bao_tts_env():
    """Chạy lại script hiện tại bằng Python của tts_env/omnivoice nếu đang ở Python khác."""
    try:
        dang_dung = Path(sys.executable).resolve() == TTS_PY.resolve()
    except OSError:
        dang_dung = False
    if dang_dung:
        return
    if not TTS_PY.is_file():
        sys.exit(f"Chưa có môi trường TTS: {TTS_PY}\nXem mục Voice AI trong docs/api/video.md để cài lại.")
    r = subprocess.run([str(TTS_PY), "-X", "utf8", sys.argv[0], *sys.argv[1:]])
    sys.exit(r.returncode)


def utf8_stdout():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except AttributeError:
            pass
