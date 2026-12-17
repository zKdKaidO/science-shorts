"""Vòng đời project. Mặc định chỉ đọc. Không có lệnh xóa hay chuyển file."""
import argparse
import csv
from datetime import date
import os
from pathlib import Path
import re
import stat
import sys
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("project_id title angle primary_source completed_on status marked_at "
          "youtube_url created_on confirmed_on protected").split()
STATES = ("in_progress", "pending_review", "completed", "published", "cleaned", "unknown")
FINISHED = {"completed", "published"}
PERMANENT = {"video_kinh_roman_v2", "video_demo", "video_mau", "video_template", "video_doodle_demo"}


def valid(name):
    return bool(re.fullmatch(r"video_\w+", name))


def linked(path):
    try:
        s = path.lstat()
    except FileNotFoundError:
        return False
    return stat.S_ISLNK(s.st_mode) or bool(getattr(s, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def history(root):
    path = root / "data/history.csv"
    if linked(path.parent) or linked(path):
        raise ValueError("Sổ lịch sử là liên kết")
    rows = {}
    if path.exists():
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            keys = reader.fieldnames or []
            if not {"project_id", "status"} <= set(keys) or len(set(keys)) != len(keys):
                raise ValueError("Sai tiêu đề history.csv")
            seen = set()
            for row in reader:
                name = row["project_id"]
                if None in row or None in row.values() or not valid(name) or name.casefold() in seen:
                    raise ValueError("Dòng lỗi hoặc trùng ID trong history.csv")
                seen.add(name.casefold())
                rows[name] = dict.fromkeys(FIELDS, "")
                rows[name].update(row)
    return rows


def save(root, rows, original):
    path = root / "data/history.csv"
    path.parent.mkdir(exist_ok=True)
    # Dùng một file tạm duy nhất, không ghi đè bản tạm chưa xử lý.
    tmp = path.with_suffix(".csv.tmp")
    fields = list(dict.fromkeys(FIELDS + [key for row in rows.values() for key in row]))
    with tmp.open("x", encoding="utf-8", newline="") as f:
        if (path.read_bytes() if path.exists() else None) != original:
            raise ValueError("Lịch sử vừa thay đổi. Kiểm tra lại trước khi ghi.")
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows.values())
    os.replace(tmp, path)


def update(root, name, *, status=None, topic=None, title=None, created_on=None,
           completed_on=None, confirm=False, protect=None, youtube_url=None,
           primary_source=None, today=None, new=False):
    """Ghi khi có thao tác rõ ràng. Dấu đăng nội bộ không phải xác nhận."""
    today = today or date.today()
    if not valid(name):
        raise ValueError("ID phải có dạng video_<tên>")
    path = root / "projects" / name
    if linked(path.parent) or linked(path):
        raise ValueError("Không dùng liên kết cho project")
    ledger = root / "data/history.csv"
    original = ledger.read_bytes() if ledger.exists() else None
    rows = history(root)
    if name not in rows and name.casefold() in {k.casefold() for k in rows}:
        raise ValueError("ID khác chữ hoa/thường với lịch sử")
    if new and name in rows:
        raise ValueError("ID đã có trong lịch sử")
    row = rows.setdefault(name, dict.fromkeys(FIELDS, ""))
    old = row["status"]
    state = status or old or "unknown"
    fixed = name.casefold() in PERMANENT
    if fixed and (protect is False or state == "cleaned"):
        raise ValueError("Project được bảo vệ vĩnh viễn")
    if state not in STATES:
        raise ValueError("Cần xác định trạng thái")
    if state == "cleaned":
        if path.exists() or old not in FINISHED | {"cleaned"} or (old != "cleaned" and row["protected"] != "0"):
            raise ValueError("Chỉ ghi cleaned khi source hoàn thành đã được dọn thủ công")
    elif not path.is_dir():
        raise ValueError("Không thấy thư mục project")
    row.update(project_id=name, status=state)
    if new or protect is not None or fixed:
        row["protected"] = "1" if fixed or protect else "0"
    elif not row["protected"]:
        row["protected"] = "1"
    for key, val in (("title", title), ("angle", topic), ("primary_source", primary_source),
                     ("youtube_url", youtube_url), ("created_on", created_on)):
        if val is not None:
            row[key] = val.strip()
    if not row["title"]:
        row["title"] = name[6:].replace("_", " ")
    if not row["angle"]:
        row["angle"] = row["title"]
    if youtube_url:
        u = urlparse(youtube_url)
        if u.scheme != "https" or u.hostname not in {"youtu.be", "youtube.com", "www.youtube.com", "m.youtube.com"}:
            raise ValueError("URL YouTube không hợp lệ")
    if new:
        row["created_on"] = today.isoformat()
    if state in FINISHED:
        if old not in FINISHED or completed_on is not None:
            value = completed_on or row["completed_on"] or today.isoformat()
            if value != row["completed_on"] or old not in FINISHED:
                row["confirmed_on"] = ""
            row["completed_on"] = value
        if confirm:
            if not row["completed_on"]:
                raise ValueError("Thiếu ngày hoàn thành")
            row["confirmed_on"] = today.isoformat()
    elif confirm or completed_on:
        raise ValueError("Chưa hoàn thành")
    elif state != "cleaned" and state != old:
        row["completed_on"] = row["confirmed_on"] = ""
    dates = [date.fromisoformat(row[k]) for k in ("created_on", "completed_on", "confirmed_on") if row[k]]
    if dates != sorted(dates) or any(d > today for d in dates):
        raise ValueError("Ngày không hợp lệ hoặc sai thứ tự")
    save(root, rows, original)
    return row


def blocked(row, today):
    if not row or row.get("status") not in FINISHED:
        return "chưa hoàn thành hoặc chưa rõ trạng thái"
    if row.get("protected") != "0":
        return "được bảo vệ hoặc chưa rõ cờ"
    if not row.get("angle", "").strip():
        return "thiếu chủ đề"
    if not row.get("completed_on"):
        return "thiếu ngày hoàn thành"
    if not row.get("confirmed_on"):
        return "chưa có xác nhận hoàn thành"
    try:
        done = date.fromisoformat(row["completed_on"])
        confirmed = date.fromisoformat(row["confirmed_on"])
        created = date.fromisoformat(row["created_on"])
    except (KeyError, TypeError, ValueError):
        return "thiếu hoặc sai ngày tạo, hoàn thành hoặc xác nhận"
    if not created <= done <= confirmed <= today:
        return "ngày không hợp lệ"
    if (today - confirmed).days < 7:
        return "chưa đủ 7 ngày sau xác nhận"
    return ""


def processes():
    """Dấu hiệu sử dụng nhìn thấy được trong phiên hiện tại."""
    import psutil
    for proc in psutil.process_iter(["name", "cmdline", "cwd"]):
        if proc.pid == os.getpid():
            continue
        info = proc.info
        if info["cmdline"] is None and re.match(r"(?i)^(python|ffmpeg|ffprobe|blender)", info["name"] or ""):
            raise OSError("Không đọc được tiến trình dựng")
        yield " ".join([info["cwd"] or ""] + (info["cmdline"] or []))
        if os.name != "nt" and (info["cwd"] or info["cmdline"]):
            try:
                for f in proc.open_files():
                    yield f.path
            except psutil.NoSuchProcess:
                continue
            except psutil.AccessDenied:
                if re.match(r"(?i)^(python|ffmpeg|ffprobe|blender)", info["name"] or ""):
                    raise OSError("Không kiểm tra được file đang mở")


def walk(folder, skip=()):
    if linked(folder):
        raise ValueError("thư mục là liên kết")
    for path in folder.iterdir():
        if path in skip:
            continue
        if linked(path):
            raise ValueError("có liên kết tại " + str(path))
        if path.is_dir():
            yield from walk(path, skip)
        elif path.is_file():
            yield path
        else:
            raise ValueError("không đọc được " + str(path))


def inspect_file(path):
    if os.name == "nt":
        # Chỉ thử mở để đọc độc quyền, không tạo hay thay đổi file.
        import _winapi as win
        handle = win.CreateFile(str(path), win.GENERIC_READ, 0, 0, win.OPEN_EXISTING, 0, 0)
        win.CloseHandle(handle)
    return path.stat()


def dependency(root, folder, pattern):
    ignore = {folder, *(root / k for k in (".git", "tts_env", "giong_mau", "outputs", "data"))}
    # Hàng đợi còn việc cần xử lý. Bỏ qua lịch sử, hàng đợi đã xong và kho riêng.
    queue = root / "data/requests/cho"
    for base in (queue, root):
        if not base.exists():
            continue
        for p in walk(base, ignore):
            if p.suffix.lower() in {".py", ".ps1", ".js", ".html", ".json", ".toml", ".yaml",
                                    ".yml", ".ini", ".cfg", ".txt", ".bat", ".cmd", ".glsl"}:
                text = p.read_text(encoding="utf-8-sig")
                if pattern.search(text):
                    return "tham chiếu tại " + str(p.relative_to(root))
    return ""


def pending_script(folder):
    script = folder / "script.txt"
    if linked(script):
        raise ValueError("kịch bản là liên kết")
    if script.is_file():
        with script.open(encoding="utf-8-sig") as f:
            return "chờ duyệt" in f.readline().casefold()
    return False


def report(root, today=None, activity=None):
    rows = history(root)
    base = root / "projects"
    if linked(base):
        raise ValueError("projects là liên kết")
    disk = {p.name for p in base.iterdir() if p.name.casefold().startswith("video_")}
    busy = None
    for name in sorted(disk | rows.keys()):
        folder = base / name
        row = rows.get(name)
        reason, size = "", 0
        try:
            if name.casefold() in PERMANENT or not valid(name):
                reason = "bảo vệ cố định"
            elif name not in disk:
                reason = "đã dọn source" if row["status"] == "cleaned" else "không thấy source, giữ lịch sử"
            elif linked(folder) or not folder.is_dir():
                reason = "đường dẫn không an toàn"
            elif pending_script(folder):
                reason = "kịch bản còn ghi chờ duyệt"
            else:
                reason = blocked(row, today or date.today())
            if not reason:
                if busy is None:
                    busy = list(processes() if activity is None else activity)
                pattern = re.compile(r"(?<!\w)" + re.escape(name) + r"(?!\w)", re.I)
                if any(pattern.search(x) for x in busy):
                    reason = "đang sử dụng"
                else:
                    reason = dependency(root, folder, pattern)
                if not reason:
                    stats = [inspect_file(p) for p in walk(folder)]
                    if any(s.st_nlink > 1 for s in stats):
                        reason = "có file liên kết cứng"
                    else:
                        size = sum(s.st_size for s in stats)
        except (OSError, ValueError, ImportError) as e:
            reason = "chưa kiểm tra đủ: " + str(e)
        yield name, reason, size


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action")
    edit = sub.add_parser("update", help="chỉ cập nhật sổ data/history.csv")
    edit.add_argument("name")
    edit.add_argument("--status", choices=STATES)
    for key in ("title", "topic", "primary-source", "created-on", "completed-on", "youtube-url"):
        edit.add_argument("--" + key)
    edit.add_argument("--confirm", action="store_true", help="người dùng đã xác nhận hoàn thành hôm nay")
    flags = edit.add_mutually_exclusive_group()
    flags.add_argument("--protect", dest="protect", action="store_true", default=None)
    flags.add_argument("--unprotect", dest="protect", action="store_false")
    args = vars(parser.parse_args())
    try:
        if args.pop("action") == "update":
            row = update(ROOT, **args)
            print(row["project_id"], row["status"], "đã cập nhật lịch sử")
            return
        total = count = 0
        for name, reason, size in report(ROOT):
            if reason:
                print("GIỮ", name, "-", reason)
            else:
                count += 1
                total += size
                print("CẦN XÁC NHẬN", ROOT / "projects" / name, size, "byte")
        print(f"{count} project cần xác nhận, {total:,} byte source. Chỉ báo cáo, không xóa.")
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
