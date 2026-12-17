"""Đếm số tiếng (âm tiết) trong các dòng **Voice:** của một kịch bản markdown.

Dùng:  python tools/dem_tieng.py kich_ban_xxx.md
Thời lượng khung = số tiếng / 3,5 + 0,5 s (luật kênh, docs/workflow/script.md).

Quy tắc: tách theo khoảng trắng và dấu gạch nối, bỏ dấu câu; mỗi từ tiếng Việt
là 1 tiếng; từ phiên âm nước ngoài tra bảng NHIEU_TIENG bên dưới.
"""
import re
import sys

NHIP = 3.5
NGHI = 0.5

# từ (viết thường, không dấu câu) -> số tiếng khi đọc
NHIEU_TIENG = {
    "röntgen": 2, "electron": 3, "gamma": 2, "x": 1,       # theo yêu cầu
    "anpha": 2, "bêta": 2, "photon": 2, "catốt": 2, "anốt": 2,
    "vonfram": 2, "canxi": 2, "iôn": 2, "ct": 2, "milimét": 3,
    "centimet": 3, "wi": 1, "fi": 1,
    "etanol": 3, "hiđrocacbon": 4, "cacbon": 2, "hiđro": 2, "oxi": 2,
    "octan": 2, "monoxit": 3, "propan": 2, "butan": 2,
}

DONG_VOICE = re.compile(r"^\*\*Voice:\*\*\s*(.+)$")
TIEU_DE = re.compile(r"^###\s+Khung\s+(\d+)\s+—\s+(.+?)\s+`")


def dem(cau: str) -> int:
    tu = re.split(r"[\s\-–]+", cau)
    n = 0
    for w in tu:
        w = re.sub(r"[^\wÀ-ỹ]", "", w.lower())
        if not w:
            continue
        n += NHIEU_TIENG.get(w, 1)
    return n


def main(path):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    khung, ten = None, ""
    hang = []
    for dong in open(path, encoding="utf-8"):
        m = TIEU_DE.match(dong)
        if m:
            khung, ten = int(m.group(1)), m.group(2)
        m = DONG_VOICE.match(dong.strip())
        if m and khung is not None:
            n = dem(m.group(1))
            hang.append((khung, ten, n, round(n / NHIP + NGHI, 1)))
            khung = None
    tong_t = sum(h[2] for h in hang)
    tong_s = sum(h[3] for h in hang)
    print("| Khung | Tên | Số tiếng | Thời lượng (s) |")
    print("|---|---|---|---|")
    for k, t, n, s in hang:
        print(f"| {k:02d} | {t} | {n} | {s:.1f} |")
    print(f"| **Tổng** | {len(hang)} khung | **{tong_t}** | **{tong_s:.1f}** "
          f"(~{int(tong_s // 60)}:{int(round(tong_s % 60)):02d}) |")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "script.txt")
