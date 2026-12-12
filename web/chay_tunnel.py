"""Giữ Cloudflare Tunnel science-shorts luôn chạy, ẩn cửa sổ.

Chạy thẳng cloudflared từ Task Scheduler thì hiện cửa sổ đen; đóng cửa sổ là tunnel tắt với mã 0
nên Windows không bật lại. File này chạy bằng pythonw: không có cửa sổ, cloudflared dừng thì bật lại.
Log: %USERPROFILE%\\.cloudflared\\science-shorts.log (giữ bản trước ở .log.cu khi quá 2 MB).
"""
import subprocess
import time
from datetime import datetime
from pathlib import Path

CF = Path(r"C:\Program Files (x86)\cloudflared\cloudflared.exe")
THU_MUC = Path.home() / ".cloudflared"
CAU_HINH = THU_MUC / "science-shorts.yml"
LOG = THU_MUC / "science-shorts.log"


def ghi(f, noi_dung):
    f.write("--- %s %s\n" % (datetime.now().isoformat(timespec="seconds"), noi_dung))
    f.flush()


def main():
    cho = 5
    while True:
        if LOG.exists() and LOG.stat().st_size > 2_000_000:
            LOG.replace(LOG.with_suffix(".log.cu"))
        bat_dau = time.monotonic()
        with open(LOG, "a", encoding="utf-8") as f:
            ghi(f, "bat tunnel")
            ma = subprocess.call([str(CF), "tunnel", "--config", str(CAU_HINH), "run"],
                                 stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT,
                                 creationflags=subprocess.CREATE_NO_WINDOW)
            ghi(f, "tunnel dung, ma %s" % ma)
        cho = 5 if time.monotonic() - bat_dau > 60 else min(cho * 2, 120)   # lỗi liên tục thì chờ lâu dần
        time.sleep(cho)


if __name__ == "__main__":
    main()
