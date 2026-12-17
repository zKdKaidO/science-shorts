"""Giữ lệnh của ScienceShorts-ThuThapTin cho đến khi đổi lịch sang tools/thu_thap.py."""
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from tools.thu_thap import main
    sys.exit(main())
