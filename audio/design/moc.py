"""Mốc thời gian dùng chung cho cue nhạc / SFX / khoảng lặng: quy mọi cách ghi mốc về GIÂY VIDEO thực.

Cách ghi mốc (dict, mọi trường thêm "lech": giây cộng thêm):
  {"t": 12.3}                               giây video tuyệt đối
  {"khung": 4, "t": 6.49}                   giây thực tính từ đầu khung 4
  {"khung": 4, "t_hh": 6.0}                 giây HOẠT HÌNH gốc của khung 4 (đổi qua CUES như SFX cũ)
  {"khung": 2, "tu": "160", "lan": 1, "cuoi": False}
                                            đầu (hoặc cuối) lần thứ `lan` của từ trong lời đọc thật
  {"ranh_gioi": 3}                          chỗ bắt đầu khung 3 (chuyển từ khung 2 sang 3)
  {"cuoi_video": True}                      cuối video

Từ được tìm trong mốc lời đọc thật: ưu tiên voice/moc_loi.json (chữ HIỂN THỊ, vd "James Webb"),
không có thì voice/moc_chu.json (chữ whisper nghe được). Không có mốc lời -> mốc dạng "tu" báo lỗi rõ ràng.
"""
import json
import re
from pathlib import Path

_DAU = ".,!?…;:\"'“”()[]"


def chuan_tu(w):
    return w.strip(_DAU).lower()


class BoMoc:
    def __init__(self, rows, voice_dir=None, real_time=None):
        self.rows = {r["k"]: r for r in rows}
        self.thu_tu = [r["k"] for r in rows]
        t = 0.0
        self.bat_dau = {}
        for r in rows:
            self.bat_dau[r["k"]] = t
            t += r["D"]
        self.tong = t
        self.real_time = real_time
        self.tu = {}
        self.nguon_tu = None
        if voice_dir is not None:
            self._doc_moc(Path(voice_dir))

    def _doc_moc(self, vd):
        p2, p1 = vd / "moc_loi.json", vd / "moc_chu.json"
        if p2.is_file() or (vd / "loi_doc.json").is_file():
            from tools.loi_doc import moc
            ds = moc(vd)
            if ds is not None:
                self.tu = {int(k): v for k, v in ds.items()}
                self.nguon_tu = "moc_loi.json"
                return
        if p1.is_file():
            d = json.loads(p1.read_text(encoding="utf-8"))
            self.tu = {int(k): [(w[0], w[1], w[2]) for w in v] for k, v in d.items()}
            self.nguon_tu = "moc_chu.json"

    def tim_tu(self, k, chu, lan=1, cuoi=False):
        """Giây video của từ/cụm `chu` (cụm nhiều chữ: khớp liên tiếp) ở khung k."""
        ds = self.tu.get(k)
        if not ds:
            raise ValueError("Khung {} chưa có mốc lời đọc (chạy tools/moc_phu_de.py)".format(k))
        can = [chuan_tu(x) for x in re.split(r"\s+", chu.strip()) if chuan_tu(x)]
        if not can:
            raise ValueError("Từ rỗng")
        if self.nguon_tu == "moc_loi.json":
            ds = [(w, a, b) for text, a, b in ds for w in text.split()]
        tu = [chuan_tu(w) for w, _, _ in ds]
        dem = 0
        for i in range(len(tu) - len(can) + 1):
            if tu[i:i + len(can)] == can:
                dem += 1
                if dem == lan:
                    j = i + len(can) - 1
                    return self.bat_dau[k] + (ds[j][2] if cuoi else ds[i][1])
        raise ValueError("Không thấy '{}' (lần {}) trong lời đọc khung {} ({})".format(chu, lan, k, self.nguon_tu))

    def giay(self, m):
        """Mốc (dict) -> giây video."""
        if isinstance(m, (int, float)):
            raise ValueError("Mốc phải là dict (vd {'t': 3.2} hoặc {'khung': 2, 'tu': 'Hubble'}), không phải số trần")
        lech = float(m.get("lech", 0.0))
        if "ranh_gioi" in m:
            k = m["ranh_gioi"]
            if k not in self.bat_dau or k == self.thu_tu[0]:
                raise ValueError("ranh_gioi {} không phải chỗ chuyển khung".format(k))
            return self.bat_dau[k] + lech
        if m.get("cuoi_video"):
            return self.tong + lech
        if "khung" not in m:
            if "t" in m:
                return float(m["t"]) + lech
            raise ValueError("Mốc không hợp lệ: {}".format(m))
        k = m["khung"]
        if k not in self.bat_dau:
            raise ValueError("Không có khung {}".format(k))
        if "tu" in m:
            return self.tim_tu(k, str(m["tu"]), int(m.get("lan", 1)), bool(m.get("cuoi", False))) + lech
        if "t_hh" in m:
            if self.real_time is None:
                raise ValueError("Mốc t_hh cần hàm real_time của pipeline")
            return self.bat_dau[k] + self.real_time(self.rows[k], float(m["t_hh"])) + lech
        if "t" in m:
            return self.bat_dau[k] + float(m["t"]) + lech
        raise ValueError("Mốc không hợp lệ: {}".format(m))

    def ranh_gioi(self):
        """Giây video của mọi chỗ chuyển khung."""
        return [self.bat_dau[k] for k in self.thu_tu[1:]]

    def khung_tai(self, t):
        k0 = self.thu_tu[0]
        for k in self.thu_tu:
            if self.bat_dau[k] <= t:
                k0 = k
        return k0

    def cho_ngat_cau(self, k, khoang_lang=0.30):
        """Giây video các chỗ ngắt câu trong khung k (từ kết thúc bằng . ? ! … hoặc khoảng lặng dài) -> đầu từ kế tiếp."""
        ds = self.tu.get(k) or []
        out = []
        for (w, a, b), (w2, a2, b2) in zip(ds, ds[1:]):
            if w.rstrip().endswith((".", "?", "!", "…", ":", ";")) or a2 - b >= khoang_lang:
                out.append(self.bat_dau[k] + a2)
        return out
