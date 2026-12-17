"""Thu thập tin mỗi ngày cho quy trình đề xuất chủ đề (giai đoạn 1, chỉ script, không gọi Claude).

Đọc nguồn tầng 1 trong references/feeds.yaml (RSS/Atom/GeoJSON công khai), lọc thô bằng từ khoá
(loai_bo / uu_tien), bỏ tin đã thấy những ngày trước, rồi ghi:
  data/news/tin_<ngày>.md     — bản tổng hợp để đọc nhanh và làm đầu vào cho bước chấm điểm (giai đoạn 2)
  data/news/tin_<ngày>.jsonl  — dữ liệu thô
  data/news/da_thay.json      — link đã thấy (giữ 21 ngày) để hôm sau chỉ còn tin mới
  data/news/nhat_ky.txt       — nhật ký mỗi lần chạy
Có tin mới rồi thì xoá tin_<ngày> của các ngày trước (bản đề xuất trong data/proposals/ vẫn giữ).

Chạy:  python tools/thu_thap.py                 (chạy ngay, ghi đè bản hôm nay)
       python tools/thu_thap.py --neu-chua-chay  (bỏ qua nếu hôm nay đã chạy — dùng cho lịch mở máy)
       python tools/thu_thap.py --mo             (mở bản tổng hợp khi xong)
Lịch tự chạy: tools/dat_lich_thu_thap.ps1 (Task Scheduler, lúc đăng nhập).
"""
import itertools
import urllib.error
import urllib.parse
import argparse
import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
NGUON = ROOT / "references" / "feeds.yaml"
OUT = ROOT / "data/news"
UA = "science-shorts-reader/1.0 (+rss)"
GIU_NGAY = 21
TOI_DA_TUOI = 3      # chỉ lấy tin trong 3 ngày gần nhất
TOI_DA_DONG = 40     # mỗi mục trong bản tổng hợp hiện tối đa ngần này tin (jsonl giữ đủ)


def log(msg):
    OUT.mkdir(parents=True, exist_ok=True)
    line = "{} {}".format(dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), msg)
    print(line)
    with open(OUT / "nhat_ky.txt", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def tai(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def don_ngay_cu(hom_nay, thu_muc=OUT, cho=ROOT / "data/requests" / "cho"):
    """Xoá tin các ngày trước. Giữ ngày đang có yêu cầu chấm điểm chờ xử lí trên web.

    Không đụng da_thay.json: file này chỉ chứa link, để hôm sau không lấy lại tin cũ.
    """
    giu = {hom_nay}
    for f in cho.glob("*.json"):
        try:
            giu.add(json.loads(f.read_text(encoding="utf-8")).get("ngay"))
        except (OSError, ValueError, AttributeError):
            pass
    da_xoa = []
    for f in sorted(thu_muc.glob("tin_*")):
        m = re.fullmatch(r"tin_(\d{4}-\d{2}-\d{2})\.(md|jsonl)", f.name)
        if m and m.group(1) < hom_nay and m.group(1) not in giu:
            try:
                f.unlink()
                da_xoa.append(f.name)
            except OSError:
                pass  # Đang mở ở chương trình khác: hôm sau xoá tiếp.
    nk = thu_muc / "nhat_ky.txt"
    if nk.exists():
        dong = nk.read_text(encoding="utf-8").splitlines()
        if len(dong) > 200:
            nk.write_text("\n".join(dong[-200:]) + "\n", encoding="utf-8")
    return da_xoa


def cho_mang(urls, toi_da=180):
    """Lúc vừa đăng nhập mạng có thể chưa lên: thử lại tới `toi_da` giây.

    Mỗi lần thử một nguồn khác nhau, để một trang hỏng không chặn cả buổi thu thập.
    """
    urls = itertools.cycle(urls)
    t0 = time.time()
    while True:
        try:
            tai(next(urls), timeout=10)
            return True
        except urllib.error.HTTPError:
            return True  # Máy chủ có trả lời (dù báo lỗi) nghĩa là đã có mạng.
        except Exception:
            if time.time() - t0 > toi_da:
                return False
            time.sleep(5)


def sach(s, n=280):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s or ""))
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "…"


def ngay(s):
    if not s:
        return ""
    try:
        return parsedate_to_datetime(s).strftime("%Y-%m-%d %H:%M")
    except Exception:
        return s[:16].replace("T", " ")


def tag(el):
    return el.tag.rsplit("}", 1)[-1]


def con(el, name):
    for c in el:
        if tag(c) == name:
            return c
    return None


def doc_rss(data):
    root = ET.fromstring(data)
    out = []
    for it in root.iter():
        t = tag(it)
        if t not in ("item", "entry"):
            continue
        g = lambda n: (con(it, n).text or "") if con(it, n) is not None else ""
        link = g("link")
        if not link and con(it, "link") is not None:
            link = con(it, "link").get("href", "")
        tom = g("description") or g("summary") or g("content")
        # Google Trends: tóm tắt nằm trong ht:news_item
        if not tom:
            tin = [sach(x.text) for x in it.iter() if tag(x) == "news_item_title" and x.text]
            tom = " · ".join(tin[:2])
        out.append({"tieu_de": sach(g("title"), 200), "link": link.strip(),
                     "ngay": ngay(g("pubDate") or g("published") or g("updated")),
                     "tom_tat": sach(tom)})
    return out


def doc_geojson(data):
    out = []
    for f in json.loads(data).get("features", []):
        p = f.get("properties", {})
        t = dt.datetime.utcfromtimestamp((p.get("time") or 0) / 1000).strftime("%Y-%m-%d %H:%M")
        out.append({"tieu_de": p.get("title", ""), "link": p.get("url", ""), "ngay": t + " UTC",
                    "tom_tat": "M{} · {} · sóng thần: {}".format(p.get("mag"), p.get("place"),
                                                                    "có cảnh báo" if p.get("tsunami") else "không")})
    return out


def bo_khop(tu):
    """Từ viết HOA toàn bộ (AI, NASA) khớp phân biệt hoa thường để 'AI' không khớp chữ 'ai' tiếng Việt."""
    mau = []
    for w in tu:
        w = str(w).strip()
        if not w:
            continue
        flags = 0 if (w.isascii() and w.isupper()) else re.IGNORECASE
        mau.append((w, re.compile(r"(?<!\w)" + re.escape(w) + r"(?!\w)", flags)))
    return mau


def khop(mau, s):
    return [w for w, r in mau if r.search(s)]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--neu-chua-chay", action="store_true")
    ap.add_argument("--mo", action="store_true")
    a = ap.parse_args(argv)
    if sys.stdout is None:  # chạy bằng pythonw (lịch, không cửa sổ)
        sys.stdout = sys.stderr = open(os.devnull, "w", encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")

    hom_nay = dt.date.today().isoformat()
    OUT.mkdir(parents=True, exist_ok=True)
    md = OUT / "tin_{}.md".format(hom_nay)
    if a.neu_chua_chay and md.exists():
        print("Hôm nay đã thu thập:", md)
        return 0

    cfg = yaml.safe_load(NGUON.read_text(encoding="utf-8"))
    nguon = cfg.get("phat_hien", [])
    loai = bo_khop(cfg.get("loc", {}).get("loai_bo", []))
    uu = bo_khop(cfg.get("loc", {}).get("uu_tien", []))

    # Một địa chỉ cho mỗi trang web, để thử mạng không gõ mãi một máy chủ.
    khac_trang = list({urllib.parse.urlsplit(n["url"]).netloc: n["url"] for n in nguon}.values())
    if not cho_mang(khac_trang):
        log("Không có mạng sau 3 phút, dừng.")
        return 2

    seen_path = OUT / "da_thay.json"
    try:
        seen = json.loads(seen_path.read_text(encoding="utf-8"))
    except Exception:
        seen = {}
    han = (dt.date.today() - dt.timedelta(days=GIU_NGAY)).isoformat()
    seen = {k: v for k, v in seen.items() if v >= han}

    moc_tuoi = (dt.date.today() - dt.timedelta(days=TOI_DA_TUOI)).isoformat()
    tat_ca, loi, so_cu, so_loai = [], [], 0, 0
    for n in nguon:
        try:
            data = tai(n["url"])
            items = doc_geojson(data) if n.get("loai") == "geojson" else doc_rss(data)
        except Exception as e:
            loi.append("{}: {}".format(n["ten"], str(e)[:120]))
            continue
        for it in items:
            if not it["tieu_de"]:
                continue
            if re.match(r"\d{4}-\d{2}-\d{2}", it["ngay"]) and it["ngay"][:10] < moc_tuoi:
                continue
            key = it["link"] or it["tieu_de"]
            if key in seen and seen[key] < hom_nay:
                so_cu += 1
                continue
            seen[key] = seen.get(key, hom_nay)
            s = it["tieu_de"] + " " + it["tom_tat"]
            bi_loai = khop(loai, s)
            if bi_loai:
                so_loai += 1
                continue
            it.update(nguon=n["ten"], vung=n.get("vung", ""), tu_khoa=khop(uu, s))
            tat_ca.append(it)

    seen_path.write_text(json.dumps(seen, ensure_ascii=False, indent=0), encoding="utf-8")
    with open(OUT / "tin_{}.jsonl".format(hom_nay), "w", encoding="utf-8") as f:
        for it in tat_ca:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")

    def dong(it):
        kw = " `{}`".format(", ".join(it["tu_khoa"][:4])) if it["tu_khoa"] else ""
        tom = "\n  {}".format(it["tom_tat"]) if it["tom_tat"] else ""
        return "- **{}** — {} · {}{}\n  {}{}".format(it["tieu_de"], it["nguon"], it["ngay"], kw, it["link"], tom)

    uu_tien = sorted([i for i in tat_ca if i["tu_khoa"]], key=lambda i: -len(i["tu_khoa"]))
    khac = [i for i in tat_ca if not i["tu_khoa"]]
    vn = [i for i in uu_tien if i["vung"] == "vn"]
    tg = [i for i in uu_tien if i["vung"] != "vn"]

    L = ["# Tin {} — đầu vào cho bước chấm điểm".format(hom_nay), "",
         "Quét lúc {} · {} nguồn · {} tin mới · {} có từ khoá ưu tiên · {} bị loại (tôn giáo/giải trí…) · {} tin đã thấy hôm trước".format(
             dt.datetime.now().strftime("%H:%M"), len(nguon) - len(loi), len(tat_ca), len(uu_tien), so_loai, so_cu), "",
         "Bước tiếp: mở Claude và nói *\"chấm điểm tin hôm nay\"* → Claude đọc file này, chấm theo docs/workflow/ranking.md, ghi `data/proposals/de_xuat_chu_de_{}.md`.".format(hom_nay), ""]
    if loi:
        L += ["> Nguồn lỗi: " + " · ".join(loi), ""]
    N = TOI_DA_DONG
    L += ["## Việt Nam — có từ khoá ưu tiên ({})".format(len(vn)), ""] + [dong(i) for i in vn[:N]] + [""]
    L += ["## Thế giới — có từ khoá ưu tiên ({})".format(len(tg)), ""] + [dong(i) for i in tg[:N]] + [""]
    L += ["## Khác ({}) — không khớp từ khoá, lướt nhanh".format(len(khac)), ""]
    L += ["- {} — {}".format(i["tieu_de"], i["nguon"]) for i in khac[:N]] + [""]
    if max(len(vn), len(tg), len(khac)) > N:
        L += ["_Mỗi mục chỉ hiện {} tin đầu; đủ cả ở tin_{}.jsonl._".format(N, hom_nay), ""]
    md.write_text("\n".join(L), encoding="utf-8")
    log("Xong: {} tin mới ({} ưu tiên), {} nguồn lỗi → {}".format(len(tat_ca), len(uu_tien), len(loi), md.name))
    if tat_ca:  # Chỉ xoá tin cũ khi đã có tin mới thay thế.
        cu = don_ngay_cu(hom_nay)
        if cu:
            log("Đã xoá {} file tin ngày cũ.".format(len(cu)))
    if a.mo:
        os.startfile(str(md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
