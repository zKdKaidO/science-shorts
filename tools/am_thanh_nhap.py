"""Nhập file âm thanh thô từ audio/library/_nhap/ vào thư viện, CHỈ khi đủ thông tin giấy phép.

    python tools/am_thanh_nhap.py               # nhập file mới
    python tools/am_thanh_nhap.py --cho-cc-by   # nhận cả CC-BY (tự sinh câu ghi nguồn); mặc định TẮT
    python tools/am_thanh_nhap.py --lam-lai     # xử lý lại cả file đã có trong mục lục

Cấu trúc _nhap/ (mỗi nguồn một thư mục):
  freesound/<nhóm>/<id>_<tên>.<ext> + <cùng tên>.json   (do am_thanh_tai_freesound.py ghi)
  sonniss/nguon.json + các gói tải về                     nguon.json: {"url", "ngay_tai", "goi"}
  kenney/<gói>/License.txt (CC0) + nguon.json             nguon.json: {"url", "ngay_tai"}
  youtube/<bài>.mp3 + <bài>.png|jpg (ảnh chụp dòng giấy phép) + <bài>.json
          <bài>.json: {"tac_gia", "ngay_tai", "dong_giay_phep": "chép nguyên dòng giấy phép", "tam_trang"?}
  pixabay/<file> + <file>.json + chứng nhận (<file>_chung_nhan.pdf|png|jpg)
          <file>.json: {"url", "tac_gia", "ngay_tai", "tam_trang"?}
  freepd/<file> + <file>.json: {"url": "https://freepd.com/...", "tac_gia", "ngay_tai", "tam_trang"?}  (FreePD: CC0)
  opengameart/<file> + <file>.json: {"url": "https://opengameart.org/content/...", "tac_gia", "ngay_tai",
          "giay_phep": "CC0"}   (chỉ nhận trang ghi CC0; OGA-BY/CC-BY cần --cho-cc-by; GPL/NC/ND loại)
  cc_by/<file> + <file>.json: {"url", "tac_gia", "ngay_tai", "giay_phep": "CC BY 4.0"}  (chỉ khi --cho-cc-by)
Khoá tuỳ chọn ở mọi .json: "loai": "sfx"|"nhac", "nhom"/"tam_trang", "ten_goc", "the" (danh sách nhãn).
Loại thêm: giọng nói/lời, âm meme / thương hiệu / phim / game, súng thật, âm chói > 8 kHz kéo dài, tiếng cào;
SFX dài hơn giới hạn nhóm (tv.DO_DAI_MAX). Tên nhóm / tâm trạng cũ trong .json tự đổi sang tên mới.
Kết quả: sfx/<nhóm>/, nhac/<tâm trạng>/, muc_luc.json, giay_phep.csv, bi_loai.csv, giay_phep/<nguồn>/.
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audio import thu_vien_am as tv  # noqa: E402

NHAP = tv.GOC / "_nhap"
DUOI = (".wav", ".mp3", ".ogg", ".flac", ".m4a", ".aac", ".aif", ".aiff")
SFX_LUFS, NHAC_LUFS, TRAN_DINH = -14.0, -23.0, -1.0
CAM = re.compile(r"(\bnc\b|non-?commercial|noncommercial|\bnd\b|no-?deriv|sampling\+|by-nc|by-nd)", re.I)
TIEN_TO = {"freesound": "fs", "sonniss": "sn", "kenney": "kn", "youtube": "yt", "pixabay": "px", "cc_by": "cb", "freepd": "fp", "opengameart": "og"}


# ======================================================================  giấy phép
def _json(p):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _nguon_thu_muc(f, goc_nguon):
    """Gộp mọi nguon.json từ thư mục nguồn xuống thư mục chứa file (gần hơn thắng)."""
    d = {}
    cap = [p for p in [f.parent, *f.parent.parents] if p == goc_nguon or goc_nguon in p.parents]
    for p in reversed(cap):
        d.update(_json(p / "nguon.json") or {})
    return d


def _tep_kem(f, *duoi):
    for hau in ("", "_chung_nhan", "_giay_phep"):
        for e in duoi:
            p = f.with_name(f.stem + hau + e)
            if p.exists():
                return p
    return None


def giay_phep_cua(f, cho_cc_by):
    """-> (dict giấy phép + siêu dữ liệu, None) hoặc (None, lý do loại)."""
    nguon = f.relative_to(NHAP).parts[0]
    goc_nguon = NHAP / nguon
    meta = dict(_nguon_thu_muc(f, goc_nguon))
    meta.update(_json(f.with_suffix(f.suffix + ".json")) or _json(f.with_suffix(".json")) or {})
    hom_nay = dt.date.today().isoformat()

    def thieu(*khoa):
        return [k for k in khoa if not str(meta.get(k, "")).strip()]

    if nguon == "freesound":
        if thieu("url", "tac_gia", "giay_phep", "ngay_tai"):
            return None, "thiếu " + ", ".join(thieu("url", "tac_gia", "giay_phep", "ngay_tai")) + " trong .json"
        lic = meta["giay_phep"]
        if "publicdomain/zero" in lic:
            gp = dict(giay_phep="CC0 1.0", can_ghi_nguon="không", cau_ghi_nguon="", nen_tang="tat_ca")
        elif CAM.search(lic):
            return None, "giấy phép bị cấm: " + lic
        elif "licenses/by/" in lic:
            if not cho_cc_by:
                return None, "CC-BY (chưa bật --cho-cc-by)"
            gp = dict(giay_phep="CC BY " + (re.search(r"by/([\d.]+)", lic) or [None, "4.0"])[1], can_ghi_nguon="có",
                      cau_ghi_nguon='"{}" của {} (Freesound), {}, giấy phép CC BY'.format(meta.get("ten_goc", f.stem), meta["tac_gia"], meta["url"]),
                      nen_tang="tat_ca")
        else:
            return None, "giấy phép không rõ: " + lic
        return dict(meta, nguon="Freesound", **gp), None

    if nguon == "sonniss":
        if thieu("url", "ngay_tai"):
            return None, "thiếu sonniss/nguon.json (url, ngay_tai)"
        phan = f.relative_to(goc_nguon).parts
        tg = meta.get("tac_gia") or (phan[0] if len(phan) > 1 else "")
        if not tg:
            return None, "không xác định được nhà sản xuất (đặt file trong thư mục tên gói hoặc thêm tac_gia)"
        ban = "v2.0" if meta["ngay_tai"] >= "2026-08-27" else "bản theo ngày tải " + meta["ngay_tai"]
        return dict(meta, tac_gia=tg, nguon="Sonniss GDC Bundle", giay_phep="Sonniss GDC Bundle License " + ban,
                    can_ghi_nguon="không", cau_ghi_nguon="", nen_tang="tat_ca"), None

    if nguon == "kenney":
        lic = next((p for p in [f.parent, *f.parent.parents] if (p / "License.txt").exists() and goc_nguon in [p, *p.parents]), None)
        txt = (lic / "License.txt").read_text(encoding="utf-8", errors="ignore") if lic else ""
        if not re.search(r"CC0|Creative Commons Zero|public domain", txt, re.I):
            return None, "không thấy License.txt ghi CC0 trong gói Kenney"
        if thieu("url", "ngay_tai"):
            return None, "thiếu kenney/nguon.json (url, ngay_tai)"
        return dict(meta, tac_gia=meta.get("tac_gia", "Kenney"), nguon="Kenney", giay_phep="CC0 1.0",
                    can_ghi_nguon="không", cau_ghi_nguon="", nen_tang="tat_ca", _ban_sao=lic / "License.txt"), None

    if nguon == "youtube":
        anh = _tep_kem(f, ".png", ".jpg", ".jpeg")
        if anh is None:
            return None, "thiếu ảnh chụp dòng giấy phép (<tên>.png/.jpg)"
        if thieu("tac_gia", "ngay_tai", "dong_giay_phep"):
            return None, "thiếu " + ", ".join(thieu("tac_gia", "ngay_tai", "dong_giay_phep")) + " trong .json"
        dong = meta["dong_giay_phep"]
        if CAM.search(dong):
            return None, "giấy phép bị cấm: " + dong
        if re.search(r"attribution|ghi công|ghi nguồn|creative commons", dong, re.I):
            if not cho_cc_by:
                return None, "YouTube Audio Library yêu cầu ghi công (chưa bật --cho-cc-by)"
            gp = dict(giay_phep="YouTube Audio Library (CC BY)", can_ghi_nguon="có", cau_ghi_nguon=meta.get("cau_ghi_nguon") or dong)
        else:
            gp = dict(giay_phep="YouTube Audio Library", can_ghi_nguon="không", cau_ghi_nguon="")
        return dict(meta, url=meta.get("url", "https://studio.youtube.com (Thư viện âm thanh)"), nguon="YouTube Audio Library",
                    nen_tang="youtube", _ban_sao=anh, **gp), None

    if nguon == "pixabay":
        cn = _tep_kem(f, ".pdf", ".png", ".jpg", ".jpeg")
        if cn is None:
            return None, "thiếu chứng nhận Pixabay (<tên>_chung_nhan.pdf/png/jpg)"
        if thieu("url", "tac_gia", "ngay_tai"):
            return None, "thiếu " + ", ".join(thieu("url", "tac_gia", "ngay_tai")) + " trong .json"
        return dict(meta, nguon="Pixabay", giay_phep="Pixabay Content License", can_ghi_nguon="không", cau_ghi_nguon="",
                    nen_tang="tat_ca", _ban_sao=cn), None

    if nguon == "freepd":
        if thieu("url", "tac_gia", "ngay_tai"):
            return None, "thiếu " + ", ".join(thieu("url", "tac_gia", "ngay_tai")) + " trong .json"
        if "freepd.com" not in meta["url"]:
            return None, "url không thuộc freepd.com: " + meta["url"]
        return dict(meta, nguon="FreePD", giay_phep="CC0 1.0", can_ghi_nguon="không", cau_ghi_nguon="", nen_tang="tat_ca"), None

    if nguon == "opengameart":
        if thieu("url", "tac_gia", "ngay_tai", "giay_phep"):
            return None, "thiếu " + ", ".join(thieu("url", "tac_gia", "ngay_tai", "giay_phep")) + " trong .json"
        lic = meta["giay_phep"]
        if "opengameart.org" not in meta["url"]:
            return None, "url không thuộc opengameart.org: " + meta["url"]
        if CAM.search(lic) or re.search(r"GPL|copyright", lic, re.I):
            return None, "giấy phép bị cấm / không hợp lệ: " + lic
        if re.fullmatch(r"\s*CC0( 1\.0)?\s*", lic, re.I):
            gp = dict(giay_phep="CC0 1.0", can_ghi_nguon="không", cau_ghi_nguon="")
        elif re.search(r"\bBY\b", lic):
            if not cho_cc_by:
                return None, lic + " (chưa bật --cho-cc-by)"
            gp = dict(giay_phep=lic, can_ghi_nguon="có",
                      cau_ghi_nguon='"{}" của {} (OpenGameArt), {}, giấy phép {}'.format(meta.get("ten_goc", f.stem), meta["tac_gia"], meta["url"], lic))
        else:
            return None, "giấy phép không rõ: " + lic
        return dict(meta, nguon="OpenGameArt", nen_tang="tat_ca", **gp), None

    if nguon == "cc_by":
        if not cho_cc_by:
            return None, "CC-BY (chưa bật --cho-cc-by)"
        if thieu("url", "tac_gia", "ngay_tai", "giay_phep"):
            return None, "thiếu " + ", ".join(thieu("url", "tac_gia", "ngay_tai", "giay_phep")) + " trong .json"
        if CAM.search(meta["giay_phep"]) or not re.search(r"\bBY\b", meta["giay_phep"]):
            return None, "giấy phép không phải CC-BY thuần: " + meta["giay_phep"]
        return dict(meta, nguon=meta.get("nguon_web", "CC-BY"), can_ghi_nguon="có", nen_tang="tat_ca",
                    cau_ghi_nguon='"{}" của {}, {}, giấy phép {}'.format(meta.get("ten_goc", f.stem), meta["tac_gia"], meta["url"], meta["giay_phep"])), None

    return None, "thư mục nguồn '{}' không nằm trong danh sách cho phép".format(nguon)


# ======================================================================  xử lý âm thanh
def cat_lang(x):
    e = np.abs(x).max(1)
    w = int(0.005 * tv.SR)
    e = np.convolve(e, np.ones(w) / w, "same")
    nguong = max(e.max() * 10 ** (-50 / 20), 10 ** (-70 / 20))
    i = np.nonzero(e > nguong)[0]
    if not len(i):
        return x[:0]
    return x[max(0, i[0] - w):min(len(x), i[-1] + 2 * w)]


def mo_dan(x, vao=0.005, ra=0.010):
    x = x.copy()
    a, b = min(len(x), int(vao * tv.SR)), min(len(x), int(ra * tv.SR))
    if a:
        x[:a] *= np.linspace(0, 1, a)[:, None]
    if b:
        x[-b:] *= np.linspace(1, 0, b)[:, None]
    return x


def chuan_hoa(x, do_to, dich):
    """Đưa độ to về đích, nhưng không để đỉnh vượt -1 dBFS (khi đó ghi độ to thật đạt được)."""
    g = dich - do_to
    g = min(g, TRAN_DINH - tv.dinh_db(x))
    return (x * 10 ** (g / 20)).astype(np.float32)


def do_sang(x):
    m = x.mean(1)[: tv.SR * 30]
    if len(m) < 256:
        return 0.0
    n = 4096
    khung = np.lib.stride_tricks.sliding_window_view(m, n)[:: n // 2] if len(m) >= n else m[None]
    S = np.abs(np.fft.rfft(khung * np.hanning(khung.shape[1]), axis=1)).mean(0)
    f = np.fft.rfftfreq(khung.shape[1], 1 / tv.SR)
    return float((S * f).sum() / max(S.sum(), 1e-12))


def _dac_trung(x, hop=512, n=2048):
    m = x.mean(1)
    if len(m) < n:
        return None, None
    khung = np.lib.stride_tricks.sliding_window_view(m, n)[::hop] * np.hanning(n)
    S = np.abs(np.fft.rfft(khung, axis=1))
    f = np.fft.rfftfreq(n, 1 / tv.SR)
    canh = np.geomspace(40, 16000, 25)
    B = np.stack([S[:, (f >= a) & (f < b)].sum(1) for a, b in zip(canh, canh[1:])], 1)
    return np.log1p(B * 10), tv.SR / hop


def bpm_va_lap(x):
    """(BPM, độ tin cậy 0..1, [giây đầu lặp, giây cuối lặp] hoặc None)."""
    F, fps = _dac_trung(x)
    if F is None or len(F) < fps * 8:
        return None, 0.0, None
    flux = np.maximum(np.diff(F, axis=0), 0).sum(1)
    flux = flux - np.convolve(flux, np.ones(16) / 16, "same")
    flux = np.maximum(flux, 0)
    ac = np.correlate(flux, flux, "full")[len(flux) - 1:]
    lags = np.arange(int(fps * 60 / 180), int(fps * 60 / 60) + 1)
    bpm_l = 60 * fps / lags
    w = np.exp(-0.5 * (np.log2(bpm_l / 120) / 0.9) ** 2)
    diem = ac[lags] * w
    k = int(np.argmax(diem))
    bpm = float(bpm_l[k])
    tin = float(ac[lags[k]] / max(ac[0], 1e-9))
    # điểm lặp: cửa sổ 2 s sau giây đầu tiên giống hệt cửa sổ ở một chỗ muộn hơn >= 8 s
    Fn = F / np.maximum(np.linalg.norm(F, axis=1, keepdims=True), 1e-9)
    a, W = int(fps * 1.0), int(fps * 2.0)
    if len(Fn) < a + W + int(fps * 8):
        return round(bpm, 1), round(tin, 2), None
    L = np.arange(a + int(fps * 8), len(Fn) - W)
    s = np.zeros(len(L))
    for j in range(W):
        s += Fn[L + j] @ Fn[a + j]
    s /= W
    i = int(np.argmax(s))
    lap = [round(a / fps, 3), round(L[i] / fps, 3)] if s[i] > 0.95 else None
    return round(bpm, 1), round(min(1.0, tin), 2), lap


def _slug(s, n=3):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    w = [t for t in re.split(r"[^a-z0-9]+", s) if t and not t.isdigit()][:n]
    return "_".join(w) or "am"


def choi_keo_dai(x, nguong=0.5, toi_da=0.4):
    """Giây liên tục mà > `nguong` năng lượng nằm trên 8 kHz (khung có tiếng); > `toi_da` s coi là chói."""
    m = x.mean(1)
    n, hop = 2048, 512
    if len(m) < n:
        return 0.0
    khung = np.lib.stride_tricks.sliding_window_view(m, n)[::hop] * np.hanning(n)
    P = np.abs(np.fft.rfft(khung, axis=1)) ** 2
    f = np.fft.rfftfreq(n, 1 / tv.SR)
    tong = P.sum(1) + 1e-20
    co_tieng = tong > tong.max() * 1e-4
    cao = (P[:, f > 8000].sum(1) / tong > nguong) & co_tieng
    dai = cur = 0
    for c in cao:
        cur = cur + 1 if c else 0
        dai = max(dai, cur)
    return dai * hop / tv.SR


def goi_y_nhom(chu, bang, meta_nhom=None):
    """-> (nhóm, căn cứ). Ưu tiên nhóm khai trong .json, rồi tới từ khoá xuất hiện nhiều nhất."""
    if meta_nhom in bang:
        return meta_nhom, "khai báo"
    chu = " " + chu.lower().replace("_", " ").replace("-", " ") + " "
    diem = {k: sum(chu.count(" " + t + " ") + chu.count(" " + t + "s ") for t in v) for k, v in bang.items()}
    k = max(diem, key=diem.get)
    return (k, "từ khoá") if diem[k] else ("_chua_phan_loai", "không khớp")


# ======================================================================  chạy
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cho-cc-by", action="store_true", help="nhận CC-BY và sinh câu ghi nguồn")
    ap.add_argument("--lam-lai", action="store_true", help="xử lý lại cả file đã có")
    a = ap.parse_args()
    NHAP.mkdir(parents=True, exist_ok=True)
    tv.muc_luc.cache_clear()
    ml = tv.muc_luc()
    ml = {"sfx": dict(ml.get("sfx", {})), "nhac": dict(ml.get("nhac", {}))}
    gp = tv.giay_phep()
    loai, moi = [], 0
    files = sorted(p for p in NHAP.rglob("*") if p.suffix.lower() in DUOI and p.is_file())
    for f in files:
        rel = f.relative_to(NHAP).as_posix()
        g, ly_do = giay_phep_cua(f, a.cho_cc_by)
        if g is None:
            loai.append((rel, ly_do)); continue
        nguon = f.relative_to(NHAP).parts[0]
        so = re.match(r"(\d+)_", f.name)
        id_ = "fs{}".format(so.group(1)) if nguon == "freesound" and so else \
            "{}_{}".format(TIEN_TO[nguon], hashlib.sha1(f.read_bytes()).hexdigest()[:10])
        cu = ml["sfx"].get(id_) or ml["nhac"].get(id_)
        if cu and not a.lam_lai:
            continue
        try:
            x = tv.doc(f)
        except Exception as e:                       # noqa: BLE001 - file hỏng: loại, không dừng cả lượt
            loai.append((rel, "không giải mã được: {}".format(str(e)[:80]))); continue
        dai = len(x) / tv.SR
        la_nhac = g.get("loai") == "nhac" or (g.get("loai") != "sfx" and (
            nguon == "youtube" or any(t in ("nhac", "music") for t in f.relative_to(NHAP).parts) or dai > 30))
        ten_goc = g.get("ten_goc") or f.stem
        chu = " ".join([ten_goc, " ".join(g.get("the", [])), f.parent.name, str(g.get("mo_ta", ""))])
        if la_nhac:
            nhom, can_cu = goi_y_nhom(chu, tv.TAM_TRANG, tv.tam_trang_moi(g.get("tam_trang") or ""))
            if nhom == "_chua_phan_loai":
                nhom, can_cu = "tai_lieu_kham_pha", "không khớp, tạm xếp"
            x = mo_dan(x, 0.005, 0.010)
            do_to = tv.lufs_tich_hop(x)
            x = chuan_hoa(x, do_to, NHAC_LUFS)
            bpm, tin, lap = bpm_va_lap(x)
        else:
            nhom, can_cu = goi_y_nhom(chu, tv.NHOM_SFX, tv.nhom_moi(g.get("nhom") or f.parent.name))
            ly = tv.ly_do_loai(" ".join([ten_goc, " ".join(g.get("the", [])), f.parent.name]), nhom)
            if ly:
                loai.append((rel, ly)); continue
            x = cat_lang(x)
            if len(x) < 0.03 * tv.SR:
                loai.append((rel, "gần như im lặng")); continue
            gioi_han = tv.DO_DAI_MAX.get(nhom, 3.0)
            if len(x) / tv.SR > gioi_han + 0.25:
                loai.append((rel, "dài {:.1f} s, quá giới hạn nhóm {} ({:g} s)".format(len(x) / tv.SR, nhom, gioi_han))); continue
            choi = choi_keo_dai(x, 0.65 if nhom == "moi_truong_thanh_pho" else 0.5)
            if choi > 0.4:
                loai.append((rel, "chói > 8 kHz kéo dài {:.1f} s".format(choi))); continue
            x = mo_dan(x, 0.005, 0.010)
            x = chuan_hoa(x, tv.lufs_tuc_thoi_max(x), SFX_LUFS)
        loai_ml = "nhac" if la_nhac else "sfx"
        if cu and cu["nhom"] == nhom:
            ten = cu["ten"]
        else:
            goc_ten = _slug(ten_goc)
            dung = {m["ten"] for m in ml[loai_ml].values() if m["nhom"] == nhom}
            k = 1
            while "{}_{:02d}".format(goc_ten, k) in dung:
                k += 1
            ten = "{}_{:02d}".format(goc_ten, k)
        file = "{}/{}/{}.wav".format(loai_ml, nhom, ten)
        if cu and cu["file"] != file:
            (tv.GOC / cu["file"]).unlink(missing_ok=True)
        tv.ghi_wav(tv.GOC / file, x)
        muc = dict(id=id_, ten=ten, nhom=nhom, file=file, do_dai=round(len(x) / tv.SR, 3),
                   lufs=round(tv.lufs_tich_hop(x) if la_nhac else tv.lufs_tuc_thoi_max(x), 1),
                   dinh_db=round(tv.dinh_db(x), 1), do_sang_hz=round(do_sang(x)), nguon=g["nguon"], ten_goc=ten_goc,
                   nhom_can_cu=can_cu, can_soat=can_cu != "khai báo")
        if la_nhac:
            muc.update(bpm=bpm, bpm_tin_cay=tin, lap=lap)
        ml[loai_ml][id_] = muc
        ml["nhac" if loai_ml == "sfx" else "sfx"].pop(id_, None)
        if g.get("_ban_sao"):
            dich = tv.GOC / "giay_phep" / nguon / ("{}{}".format(id_, Path(g["_ban_sao"]).suffix) if nguon != "kenney"
                                                   else "{}_License.txt".format(_slug(Path(g["_ban_sao"]).parent.name, 4)))
            dich.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(g["_ban_sao"], dich)
        gp[id_] = dict(id=id_, ten_file=file, nguon=g["nguon"], url_goc=g["url"], tac_gia=g["tac_gia"],
                       giay_phep=g["giay_phep"], ngay_tai=g["ngay_tai"], can_ghi_nguon=g["can_ghi_nguon"],
                       cau_ghi_nguon=g["cau_ghi_nguon"], nen_tang=g["nen_tang"])
        moi += 1
        print("+ {:<40} -> {} ({:.1f} s{})".format(rel[:40], file, muc["do_dai"], ", " + can_cu))
    tv.MUC_LUC.parent.mkdir(parents=True, exist_ok=True)
    tv.MUC_LUC.write_text(json.dumps(ml, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    with tv.GIAY_PHEP.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=tv.COT_GIAY_PHEP)
        w.writeheader()
        for k in sorted(gp):
            if k in ml["sfx"] or k in ml["nhac"]:
                w.writerow({c: gp[k].get(c, "") for c in tv.COT_GIAY_PHEP})
    with (tv.GOC / "bi_loai.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["file", "ly_do"])
        w.writerows(loai)
    print("\nMới nhập: {} | trong thư viện: {} SFX, {} bài nhạc | bị loại: {} (xem bi_loai.csv)".format(
        moi, len(ml["sfx"]), len(ml["nhac"]), len(loai)))
    for rel, ly in loai[:30]:
        print("  - {}: {}".format(rel, ly))


if __name__ == "__main__":
    main()
