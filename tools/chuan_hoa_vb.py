"""Chuẩn hoá văn bản voice trước khi đưa vào TTS (thuần Python, chạy được cả 3.9).

- Áp bảng pronunciation.txt (thư mục gốc project) (`từ gốc = cách đọc`).
- Đổi số, luỹ thừa, đơn vị, kí hiệu sang chữ tiếng Việt.
  "2,45" -> "hai phẩy bốn lăm"; "1.000" -> "một nghìn"; "10⁻¹¹" -> "mười mũ trừ mười một";
  "30 kV" -> "ba mươi ki-lô vôn"; "99 %" -> "chín mươi chín phần trăm".
Dùng thử:  python tools/chuan_hoa_vb.py "Điện áp 2,45 kV, λ cỡ 10⁻¹¹ m."
"""
import re
from pathlib import Path

SO = "không một hai ba bốn năm sáu bảy tám chín".split()
NHOM = ["", "nghìn", "triệu", "tỷ"]

# Đơn vị chỉ đổi khi đứng sau một số (tránh "tia X", "chữ m"...).
DON_VI_SAU_SO = {
    "kV": "ki-lô vôn", "MV": "mê-ga vôn", "mV": "mi-li vôn", "V": "vôn",
    "GHz": "gi-ga héc", "MHz": "mê-ga héc", "kHz": "ki-lô héc", "Hz": "héc",
    "MeV": "mê-ga e-lếch-trôn vôn", "keV": "ki-lô e-lếch-trôn vôn", "eV": "e-lếch-trôn vôn",
    "nm": "na-nô mét", "µm": "mi-crô mét", "μm": "mi-crô mét", "mm": "mi-li-mét",
    "cm": "xen-ti-mét", "km": "ki-lô-mét", "m": "mét",
    "kg": "ki-lô-gam", "g": "gam", "ms": "mi-li giây", "s": "giây", "h": "giờ",
    "mA": "mi-li am-pe", "A": "am-pe", "kW": "ki-lô oát", "W": "oát", "kJ": "ki-lô jun", "J": "jun",
    "T": "tét-la", "K": "ken-vin", "Ω": "ôm", "°C": "độ xê", "%": "phần trăm",
}
# Đơn vị nhiều chữ cái: đổi cả khi đứng một mình ("vài chục kV").
DON_VI_DOC_LAP = {k: v for k, v in DON_VI_SAU_SO.items()
                  if len(k) >= 2 and k not in ("ms", "°C")}
KI_HIEU = {"≈": " khoảng ", "~": " khoảng ", "→": ", ", "×": " nhân ", "&": " và ", "%": " phần trăm"}
MU = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")


def ba_so(n, day_du):
    """Đọc số 0..999; day_du=True khi không phải nhóm đầu (đọc cả 'không trăm', 'linh')."""
    tram, chuc, dv = n // 100, (n // 10) % 10, n % 10
    t = []
    if day_du or tram:
        t += [SO[tram], "trăm"]
    if chuc == 0:
        if dv:
            if t:
                t.append("linh")
            t.append(SO[dv])
    elif chuc == 1:
        t.append("mười")
        if dv:
            t.append("lăm" if dv == 5 else SO[dv])
    else:
        t += [SO[chuc], "mươi"]
        if dv:
            t.append({1: "mốt", 4: "tư", 5: "lăm"}.get(dv, SO[dv]))
    return t


def doc_so(n):
    n = int(n)
    if n == 0:
        return "không"
    if n >= 10 ** 12:
        return " ".join(SO[int(c)] for c in str(n))
    nhom = []
    while n:
        nhom.append(n % 1000)
        n //= 1000
    t = []
    for i in range(len(nhom) - 1, -1, -1):
        if nhom[i] == 0:
            continue
        t += ba_so(nhom[i], day_du=bool(t))
        if NHOM[i]:
            t.append(NHOM[i])
    return " ".join(t)


def doc_phan_le(s):
    """Phần sau dấu phẩy: 2 chữ số đọc kiểu nói ('45' -> 'bốn lăm'), còn lại đọc từng số."""
    if len(s) == 2 and s[0] != "0":
        a, b = int(s[0]), int(s[1])
        if a == 1:
            return "mười" + ("" if b == 0 else " " + ("lăm" if b == 5 else SO[b]))
        return SO[a] + " " + {0: "mươi", 1: "mốt", 4: "tư", 5: "lăm"}.get(b, SO[b])
    return " ".join(SO[int(c)] for c in s)


def doc_so_chuoi(s):
    """'2,45' | '1.000' | '1.250,5' | '3.14' | '1895' -> chữ."""
    if re.fullmatch(r"\d+\.\d{1,2}", s):          # 3.14 kiểu Anh (không phải nhóm nghìn)
        nguyen, le = s.split(".")
    else:
        s = s.replace(".", "")
        nguyen, _, le = s.partition(",")
    t = doc_so(nguyen)
    if le:
        t += " phẩy " + doc_phan_le(le)
    return t


SO_RE = r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+[.,]\d+|\d+"


def doc_phien_am(path):
    bang = {}
    p = Path(path)
    if not p.is_file():
        return bang
    for dong in p.read_text(encoding="utf-8").splitlines():
        dong = dong.strip()
        if not dong or dong.startswith("#") or "=" not in dong:
            continue
        goc, doc = (x.strip() for x in dong.split("=", 1))
        if goc:
            bang[goc] = doc.split("|", 1)[0].strip()
    return bang


def ap_phien_am(text, bang):
    for goc in sorted(bang, key=len, reverse=True):
        text = re.sub(r"(?<![\w])" + re.escape(goc) + r"(?![\w])", bang[goc], text)
    return text


def chuan_hoa(text, bang=None):
    t = ap_phien_am(text, bang or {})
    t = t.replace("−", "-")                      # dấu trừ unicode
    # Luỹ thừa: 10⁻¹¹, 10^-11, 10^(-11)
    dv_re = "|".join(re.escape(k) for k in sorted(DON_VI_SAU_SO, key=len, reverse=True))

    def _mu(m):
        mu = (m.group(2) or m.group(3)).translate(MU)
        am = mu.startswith("-")
        dv = " " + DON_VI_SAU_SO[m.group(4)] if m.group(4) else ""
        return f"{doc_so_chuoi(m.group(1))} mũ {'trừ ' if am else ''}{doc_so(mu.lstrip('+-'))}{dv}"
    t = re.sub(r"(\d+)\s*(?:\^\(?([-+]?\d+)\)?|([⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+))(?:\s?(" + dv_re + r")(?![\w]))?",
               _mu, t)
    # Số âm: "-5" đứng đầu hoặc sau khoảng trắng / ngoặc
    t = re.sub(r"(?:(?<=^)|(?<=[\s(]))-(?=\d)", "trừ ", t)
    # Số + đơn vị
    t = re.sub(r"(" + SO_RE + r")\s?(" + dv_re + r")(?![\w])",
               lambda m: doc_so_chuoi(m.group(1)) + " " + DON_VI_SAU_SO[m.group(2)], t)
    # Số còn lại
    t = re.sub(SO_RE, lambda m: doc_so_chuoi(m.group(0)), t)
    # Đơn vị đứng một mình
    for k in sorted(DON_VI_DOC_LAP, key=len, reverse=True):
        t = re.sub(r"(?<![\w])" + re.escape(k) + r"(?![\w])", DON_VI_DOC_LAP[k], t)
    for k, v in KI_HIEU.items():
        t = t.replace(k, v)
    t = re.sub(r"\s+([,.;:!?])", r"\1", t)
    return re.sub(r"\s{2,}", " ", t).strip()


if __name__ == "__main__":
    import sys
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    bang = doc_phien_am(Path(__file__).resolve().parent.parent / "pronunciation.txt")
    for s in sys.argv[1:] or ["Điện áp 2,45 kV, λ cỡ 10⁻¹¹ m, khoảng 99 % thành nhiệt. Năm 1895, Röntgen; lực Lorentz; 1.250,5 kg; -5 °C."]:
        print(s, "\n→", chuan_hoa(s, bang))
