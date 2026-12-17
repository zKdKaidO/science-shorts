"""Thư viện âm thanh thật (SFX + nhạc nền) có quản lý giấy phép.

Dữ liệu: audio/library/{sfx/<nhóm>, nhac/<tâm trạng>, muc_luc.json, giay_phep.csv, giay_phep/}.
Nhập file: tools/am_thanh_nhap.py · tải CC0 từ Freesound: tools/am_thanh_tai_freesound.py.

Dùng trong video.py:
    SFX = {2: [(1.0, "lib:hat_nhan_phong_xa/geiger_03"), (3.2, "lib?:dien_tu_truong")]}
    NHAC = {"tam_trang": "kham_pha", "file": None, "muc": -20, "duck_khi_co_voice": -10, "fade": 1.5}
"lib?:<nhóm>" chọn một âm trong nhóm, ngẫu nhiên nhưng tất định (theo tên video, khung, thời điểm).
"""
import csv
import hashlib
import json
import math
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np

SR = 48000
GOC = Path(__file__).resolve().parent / "library"
MUC_LUC = GOC / "muc_luc.json"
GIAY_PHEP = GOC / "giay_phep.csv"
COT_GIAY_PHEP = ("id", "ten_file", "nguon", "url_goc", "tac_gia", "giay_phep", "ngay_tai",
                 "can_ghi_nguon", "cau_ghi_nguon", "nen_tang")

# 12 nhóm SFX phổ thông cho video ngắn đa chủ đề -> từ khoá tìm (Freesound) và đoán nhóm từ tên file gốc
NHOM_SFX = {
    "chuyen_canh": ["whoosh", "swoosh", "swipe", "transition", "fast pass"],
    "riser_drop": ["riser", "build up", "downlifter", "reverse cymbal", "tension rise"],
    "nhan_manh": ["impact", "boom", "hit", "punch", "cinematic hit", "bass drop"],
    "chu_ui": ["pop", "click", "tick", "bubble pop", "notification", "typing", "keyboard", "swipe ui"],
    "dung_sai": ["ding", "correct", "success chime", "wrong buzzer", "error"],
    "hoi_hop": ["suspense", "tension drone", "heartbeat", "clock ticking", "dark ambience"],
    "hai_huoc_nhe": ["boing", "cartoon pop", "slide whistle", "record scratch", "cartoon fail"],
    "cong_nghe": ["glitch", "digital", "data", "scan", "interface", "beep"],
    "tin_tuc_tai_lieu": ["camera shutter", "paper", "page flip", "stamp", "news sting", "broadcast sting"],
    "tien_bac_kinh_te": ["cash register", "coins", "money count", "cha ching"],
    "moi_truong_thanh_pho": ["city ambience", "traffic", "crowd murmur", "rain", "wind", "ocean"],
    "khoa_hoc_vu_tru": ["sci-fi", "space ambience", "laser", "electric spark", "geiger counter"],
}
# độ dài tối đa (giây) mỗi nhóm; mọi nhóm tối thiểu 0,1 s
DO_DAI_MAX = dict({k: 3.0 for k in NHOM_SFX}, riser_drop=8.0, hoi_hop=8.0, moi_truong_thanh_pho=20.0)
# tên nhóm cũ (17 nhóm, trước 15/12/2026) -> nhóm mới; video cũ gọi "lib?:y_te" vẫn chạy
NHOM_CU = {"chu_the": "chu_ui", "giao_dien": "chu_ui", "dien_tu_truong": "khoa_hoc_vu_tru",
           "hat_nhan_phong_xa": "khoa_hoc_vu_tru", "quang_hoc_tia": "khoa_hoc_vu_tru", "phong_thi_nghiem": "khoa_hoc_vu_tru",
           "vu_tru": "khoa_hoc_vu_tru", "co_hoc_va_cham": "nhan_manh", "nhiet_khi": "moi_truong_thanh_pho",
           "chat_long": "moi_truong_thanh_pho", "thien_nhien": "moi_truong_thanh_pho", "y_te": "hoi_hop",
           "dong_ho_dem": "hoi_hop", "may_moc": "cong_nghe"}
# Tâm trạng nhạc nền -> từ khoá (tên file, thể loại / mood của YouTube Audio Library, FreePD, OpenGameArt)
TAM_TRANG = {
    "upbeat_tre_trung": ["upbeat", "happy", "fun", "energetic", "pop", "funky", "bright", "playful"],
    "lofi_chill": ["lofi", "lo-fi", "chill", "calm", "relax", "study", "chillhop", "soft"],
    "cinematic_hung_trang": ["epic", "cinematic", "heroic", "orchestral", "trailer", "triumph", "inspirational"],
    "cang_thang_dieu_tra": ["tense", "tension", "suspense", "mystery", "dark", "investigation", "thriller", "dramatic"],
    "tai_lieu_kham_pha": ["documentary", "discovery", "explore", "wonder", "curious", "ambient", "nature"],
    "cong_nghe_tuong_lai": ["tech", "technology", "electronic", "synth", "future", "futuristic", "digital", "corporate"],
    "cam_xuc_nhe_nhang": ["emotional", "sad", "gentle", "piano", "heartfelt", "tender", "romantic", "peaceful"],
}
TAM_TRANG_CU = {"kham_pha": "tai_lieu_kham_pha", "bi_an": "cang_thang_dieu_tra", "cang_thang": "cang_thang_dieu_tra",
                "nhe_nhang_hoc_tap": "lofi_chill", "hung_trang": "cinematic_hung_trang", "cong_nghe": "cong_nghe_tuong_lai",
                "vui_tuoi": "upbeat_tre_trung"}

# Loại âm theo tên / nhãn / mô tả (dùng khi tìm Freesound và khi nhập mọi nguồn)
_GIONG = (r"voice|voices|speech|spoken|talk|talking|vocal|vocals|laugh|laughing|laughter|scream|screaming|sigh|singing|sing|words|"
          r"speaking|speaks|whisper|shout|yell|narrat\w*|gasp|gasping|breath|breathing|cough|sneeze|grunt|moan|groan")
_MEME = (r"vine boom|bruh|meme|warner|disney|pixar|marvel|star wars|goku|dragon ball|mario|nintendo|pokemon|pikachu|sonic|zelda|"
         r"minecraft|fortnite|roblox|among us|halo|call of duty|tiktok|tik tok|windows xp|skype|whatsapp|iphone|netflix|looney|"
         r"spongebob|simpsons|anime|naruto|metal gear|undertale|fnaf")
_SUNG = r"gun|guns|gunshot|gunfire|rifle|pistol|shotgun|firearm|bullet|ak-?47|m4a1|revolver|ammo|reload|machine ?gun|sniper"
_SUNG_OK = r"laser|sci-?fi|blaster|plasma|toy|nerf|ray ?gun|space|flash|camera"
_BAO_LUC = r"gore|gory|blood|bloody|flesh|corpse|injury|injured|body ?fall|getting hit|punch in the face|torture|kill|killing"
_KHO_CHIU = (r"scrape|scraping|screech|squeal|nails|chalkboard|audio feedback|feedback loop|tinnitus|high[- ]pitch|ear ?rape|earrape|"
             r"scratch|scratching|siren|censor|censored|annoying|1k|test tone|sine tone")
_LAC_DE = r"piano|keyboard note|keyboard notes|musical note|cucaracha|do re mi"
_DAM_DONG = r"crowd|murmur|walla|ambience|ambient|city|street|market|station|restaurant|cafe|room tone"


def ly_do_loai(chu, nhom):
    """Lý do loại một âm theo chữ mô tả (None = giữ)."""
    import re
    c = " " + re.sub(r"[_\-/.,()\[\]]+", " ", chu.lower()) + " "
    co = lambda p: re.search(r"(?<![a-z])(" + p + r")(?![a-z])", c)
    if co(_MEME):
        return "âm meme / tên thương hiệu, phim, game: " + co(_MEME).group(1)
    if co(_LAC_DE):
        return "nốt nhạc / giai điệu, lạc đề: " + co(_LAC_DE).group(1)
    if co(_BAO_LUC):
        return "bạo lực / gây khó chịu cho tin tức: " + co(_BAO_LUC).group(1)
    if co(_SUNG) and not co(_SUNG_OK):
        return "súng thật: " + co(_SUNG).group(1)
    g = co(_GIONG)
    if g and not (nhom == "moi_truong_thanh_pho" and co(_DAM_DONG) and g.group(1) in ("voice", "voices", "talk", "talking")):
        return "giọng nói / lời: " + g.group(1)
    k = co(_KHO_CHIU)
    if k and not (nhom == "hai_huoc_nhe" and "record scratch" in c):
        return "âm gây khó chịu: " + k.group(1)
    return None


def nhom_moi(nhom):
    return NHOM_CU.get(nhom, nhom)


def tam_trang_moi(t):
    return TAM_TRANG_CU.get(t, t)


# ======================================================================  đọc / ghi âm thanh (FFmpeg)
def doc(path):
    """File bất kỳ -> mảng (n, 2) float32, 48 kHz."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def ghi_wav(path, x):
    """WAV 48 kHz stereo 24 bit."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-",
                    "-c:a", "pcm_s24le", str(path)], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


# ======================================================================  độ to (ITU-R BS.1770-4 / EBU R128)
def _k_weight(x):
    from scipy.signal import lfilter
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    return lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)


def _khoi(x, dai, buoc):
    y = _k_weight(np.asarray(x, np.float64)) ** 2
    s = np.concatenate([np.zeros((1, y.shape[1])), np.cumsum(y, axis=0)])
    n, b = int(dai * SR), int(buoc * SR)
    if len(y) < n:
        return np.array([y.sum(1).mean()]) if len(y) else np.array([0.0])
    dau = np.arange(0, len(y) - n + 1, b)
    return ((s[dau + n] - s[dau]) / n).sum(1)


def lufs_tuc_thoi_max(x):
    """Độ to tức thời (cửa sổ 400 ms) lớn nhất, LUFS."""
    z = _khoi(x, 0.4, 0.1).max()
    return -0.691 + 10 * math.log10(max(z, 1e-12))


def lufs_tich_hop(x):
    """Độ to tích hợp có cổng -70 LUFS tuyệt đối và -10 LU tương đối, LUFS."""
    z = _khoi(x, 0.4, 0.1)
    l = -0.691 + 10 * np.log10(np.maximum(z, 1e-12))
    z = z[l > -70]
    if not len(z):
        return -70.0
    nguong = -0.691 + 10 * math.log10(z.mean()) - 10
    z = z[-0.691 + 10 * np.log10(z) > nguong]
    return -0.691 + 10 * math.log10(z.mean())


def dinh_db(x):
    return 20 * math.log10(max(float(np.abs(x).max()), 1e-9))


# ======================================================================  mục lục
@lru_cache(maxsize=1)
def muc_luc():
    if not MUC_LUC.exists():
        return {"sfx": {}, "nhac": {}}
    return json.loads(MUC_LUC.read_text(encoding="utf-8"))


def giay_phep():
    """{id: dòng giấy phép}"""
    if not GIAY_PHEP.exists():
        return {}
    with GIAY_PHEP.open(encoding="utf-8", newline="") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def _chon(ds, *khoa):
    h = hashlib.sha256("|".join(str(k) for k in khoa).encode()).digest()
    return ds[int.from_bytes(h[:8], "little") % len(ds)]


DA_DUNG = {}   # id -> mục, mọi file thư viện đã trộn vào video đang dựng (để ghi nguồn, kiểm nền tảng)


def la_ten_lib(name):
    return isinstance(name, str) and (name.startswith("lib:") or name.startswith("lib?:"))


def tim_sfx(name, *khoa):
    """'lib:nhom/ten' hoặc 'lib?:nhom' -> mục trong mục lục."""
    sfx = muc_luc().get("sfx", {})
    if name.startswith("lib?:"):
        nhom = nhom_moi(name[5:].strip("/"))
        ds = sorted((m for m in sfx.values() if m["nhom"] == nhom), key=lambda m: m["ten"])
        if not ds:
            raise ValueError("Thư viện chưa có âm nào trong nhóm '{}' (xem audio/library/muc_luc.json)".format(nhom))
        return _chon(ds, *khoa)
    nhom, _, ten = name[4:].strip("/").partition("/")
    duong = "{}/{}".format(nhom_moi(nhom), ten)
    for m in sfx.values():
        if "{}/{}".format(m["nhom"], m["ten"]) == duong:
            return m
    raise ValueError("Không có âm '{}' trong thư viện (dạng đúng: lib:<nhóm>/<tên>)".format(name))


@lru_cache(maxsize=256)
def _doc_muc(file):
    return doc(GOC / file)


def am_sfx(name, *khoa):
    m = tim_sfx(name, *khoa)
    DA_DUNG[m["id"]] = m
    return _doc_muc(m["file"])


# ======================================================================  nhạc nền
NHAC_MAC_DINH = {"tam_trang": "tai_lieu_kham_pha", "file": None, "muc": -20, "duck_khi_co_voice": -10, "fade": 1.5,
                 "doi_khung_db": -3}


def chon_nhac(cfg, do_dai, seed):
    """Bài trong tâm trạng: ưu tiên bài dài đủ (ngắn nhất trong số đó), không có thì bài có điểm lặp / dài nhất."""
    nhac = muc_luc().get("nhac", {})
    if cfg.get("file"):
        ten = str(cfg["file"])
        for m in nhac.values():
            if ten in (m["file"], m["ten"], "{}/{}".format(m["nhom"], m["ten"])):
                return m
        raise ValueError("Không có bài nhạc '{}' trong thư viện".format(ten))
    ds = sorted((m for m in nhac.values() if m["nhom"] == tam_trang_moi(cfg["tam_trang"])), key=lambda m: m["ten"])
    if not ds:
        raise ValueError("Thư viện chưa có nhạc tâm trạng '{}'".format(cfg["tam_trang"]))
    du = [m for m in ds if m["do_dai"] >= do_dai]
    if du:
        ngan = min(m["do_dai"] for m in du)
        return _chon([m for m in du if m["do_dai"] <= ngan * 1.25], seed, "nhac")
    lap = [m for m in ds if m.get("lap")]
    return _chon(lap, seed, "nhac") if lap else max(ds, key=lambda m: m["do_dai"])


def _lap(x, n, m):
    """Kéo bài cho đủ n mẫu: lặp đoạn [lap_dau, lap_cuoi] (nếu có), nối bằng hoà tan 50 ms."""
    if len(x) >= n:
        return x[:n]
    lap = m.get("lap")
    a, b = (int(lap[0] * SR), int(lap[1] * SR)) if lap else (0, len(x))
    xf = int(0.05 * SR)
    out = x[:b].copy()
    doan = x[a:b]
    ram = np.linspace(0, 1, xf)[:, None]
    while len(out) < n:
        out[-xf:] = out[-xf:] * (1 - ram) + doan[:xf] * ram
        out = np.concatenate([out, doan[xf:]])
    return out[:n]


def nhac_nen(cfg, ranh_gioi, seed):
    """Dải nhạc nền cho CẢ video (n, 2) trước ducking. ranh_gioi: số mẫu đầu mỗi khung + tổng ở cuối."""
    cfg = dict(NHAC_MAC_DINH, **cfg)
    n = ranh_gioi[-1]
    m = chon_nhac(cfg, n / SR, seed)
    DA_DUNG[m["id"]] = m
    x = _lap(_doc_muc(m["file"]), n, m)
    x = x * 10 ** ((cfg["muc"] - m.get("lufs", -23.0)) / 20)       # thư viện chuẩn -23 LUFS; "muc" là LUFS đích
    t = np.arange(n) / SR
    g = np.clip(t / cfg["fade"], 0, 1) * np.clip((n / SR - t) / cfg["fade"], 0, 1)
    if cfg.get("doi_khung_db"):                                       # hạ nhẹ quanh mỗi chỗ đổi khung
        sau = 1 - 10 ** (cfg["doi_khung_db"] / 20)
        for b in ranh_gioi[1:-1]:
            g = g * (1 - sau * np.exp(-((t - b / SR) / 0.35) ** 2))
    return (x * g[:, None]).astype(np.float32), m


def do_duck(cfg):
    return 1 - 10 ** (dict(NHAC_MAC_DINH, **cfg)["duck_khi_co_voice"] / 20)


# ======================================================================  ghi nguồn
def dong_ghi_nguon(ids=None):
    """Các câu ghi nguồn cần có cho những file đã dùng (chỉ file can_ghi_nguon = có)."""
    gp = giay_phep()
    ra = []
    for i in (ids if ids is not None else DA_DUNG):
        r = gp.get(i)
        if r and r["can_ghi_nguon"] == "có" and r["cau_ghi_nguon"] not in ra:
            ra.append(r["cau_ghi_nguon"])
    return ra


def chi_youtube(ids=None):
    gp = giay_phep()
    return [i for i in (ids if ids is not None else DA_DUNG) if gp.get(i, {}).get("nen_tang") == "youtube"]


def them_ghi_nguon(tieu_de):
    """Thêm các câu ghi nguồn còn thiếu vào cuối title.txt (không lặp lại câu đã có)."""
    cau = dong_ghi_nguon()
    p = Path(tieu_de)
    cu = p.read_text(encoding="utf-8") if p.exists() else ""
    thieu = [c for c in cau if c not in cu]
    if thieu:
        p.write_text(cu.rstrip("\n") + "\n\nÂm thanh:\n" + "".join("- {}\n".format(c) for c in thieu), encoding="utf-8")
    return thieu
