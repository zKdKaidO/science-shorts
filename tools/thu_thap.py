"""Thu RSS, rút gọn ứng viên và yêu cầu Codex chấm đề xuất khoa học trong ngày."""
from concurrent.futures import ThreadPoolExecutor
import itertools
import urllib.error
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

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.discovery import candidates, canonical, summary, write
from tools.ranking import publish

ROOT = Path(__file__).resolve().parent.parent
NGUON = ROOT / "references" / "feeds.yaml"
OUT = ROOT / "data/news"
UA = "science-shorts-reader/1.0 (+rss)"
GIU_NGAY = 21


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
        try:
            return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).strftime("%Y-%m-%d %H:%M")
        except ValueError:
            return ""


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
        out.append({"tieu_de": sach(g("title"), 200), "link": link.strip(),
                     "ngay": ngay(g("pubDate") or g("published") or g("updated") or g("date")),
                     "tom_tat": sach(tom)})
    return out


def collect(day, feeds, seen):
    """Lấy bài mới. Lỗi một nguồn không làm mất kết quả từ các nguồn khác."""
    earliest = (day - dt.timedelta(days=13)).isoformat()
    today = day.isoformat()
    found, errors, scanned = {}, [], 0

    def fetch(feed):
        try:
            return doc_rss(tai(feed["url"], timeout=12)), None
        except (OSError, ValueError, ET.ParseError, LookupError) as e:
            return [], type(e).__name__

    with ThreadPoolExecutor(max_workers=5) as pool:
        for feed, (batch, error) in zip(feeds, pool.map(fetch, feeds)):
            if not batch:
                errors.append(feed["ten"] + " " + (error or "RSS rỗng"))
            for item in batch:
                scanned += 1
                url = canonical(item["link"])
                published = item["ngay"][:10]
                if not url or not item["tieu_de"] or url in found:
                    continue
                if published and not earliest <= published <= today:
                    continue
                if url in seen and seen[url] < today:
                    continue
                found[url] = dict(item, link=url, nguon=feed["ten"], nhom=feed["nhom"], vung=feed["vung"])
    return list(found.values()), errors, scanned


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--neu-chua-chay", action="store_true")
    ap.add_argument("--mo", action="store_true", help="mở dashboard sau khi chạy")
    ap.add_argument("--chi-loc", action="store_true", help="không gọi Codex")
    a = ap.parse_args(argv)
    if sys.stdout is None:
        sys.stdout = sys.stderr = open(os.devnull, "w", encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    today = dt.date.today()
    day = today.isoformat()
    OUT.mkdir(parents=True, exist_ok=True)
    md = OUT / f"tin_{day}.md"
    if a.neu_chua_chay and md.exists():
        print("Hôm nay đã thu thập:", md)
        return 0
    feeds = yaml.safe_load(NGUON.read_text(encoding="utf-8"))["phat_hien"]
    if not cho_mang([n["url"] for n in feeds]):
        log("Không có mạng, chưa quét.")
        return 2
    seen_path = OUT / "da_thay.json"
    seen = json.loads(seen_path.read_text(encoding="utf-8")) if seen_path.exists() else {}
    limit = (today - dt.timedelta(days=GIU_NGAY)).isoformat()
    seen = {k: v for k, v in seen.items() if v >= limit}
    batch, errors, scanned = collect(today, feeds, seen)
    for error in errors:
        log("RSS: " + error)
    if not scanned:
        log("Không đọc được nguồn nào, giữ nguyên dữ liệu và chờ thử lại.")
        return 2

    raw = md.with_suffix(".jsonl")
    combined = {}
    if raw.exists():
        for line in raw.read_text(encoding="utf-8").splitlines():
            if line.strip():
                old = json.loads(line)
                combined[canonical(old["link"])] = old
    for item in batch:
        combined[item["link"]] = item
        seen[item["link"]] = day
    write(raw, "".join(json.dumps(item, ensure_ascii=False) + "\n" for item in combined.values()))
    write(seen_path, json.dumps(seen, ensure_ascii=False))
    _, items = candidates(day, OUT)
    write(md, summary(day, scanned, items))
    log(f"{scanned} mục RSS, {len(combined)} bài mới, {len(items)} ứng viên, {len(errors)} nguồn lỗi.")
    if batch:
        # Chừa 14 ngày để tìm lại bài tốt, kể cả lúc hôm nay không có tin mới.
        don_ngay_cu((today - dt.timedelta(days=13)).isoformat(), OUT)
    if not a.chi_loc:
        try:
            log(publish(day))
        except Exception as exc:
            reason = str(exc) if isinstance(exc, RuntimeError) else type(exc).__name__
            log("Chờ chấm điểm AI. " + reason[:120])
    if a.mo:
        os.startfile("http://127.0.0.1:8765/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
