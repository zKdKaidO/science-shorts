"""Báo màu viết tay (tuple / hex) trong video MỚI — video có CHU_DE trong video.py — không lấy từ bảng màu.

    python tools/kiem_mau_cung.py                 # mọi projects/video_* có CHU_DE
    python tools/kiem_mau_cung.py video_ten ...   # chỉ các video này (kể cả chưa có CHU_DE)

Chỉ CẢNH BÁO (mã thoát 0). Video cũ (không CHU_DE) bị bỏ qua: chúng dùng bảng màu cũ, không sửa.
Bị coi là màu cứng:
  - chuỗi hex "#rgb" / "#rrggbb" / "#rrggbbaa";
  - tuple 3-4 số nguyên 0..255 (ít nhất một số > 1);
  - tuple 3 số thực 0..2 truyền vào tham số tên màu (color, c, bg, fg, fill, stroke, ink, paper, line_col, ...).
Cách sửa: mau("nhan_chinh"), mau3d("nhan_phu", 1.2), mau_du_lieu(i) trong core.bang_mau.
Bỏ qua một dòng có chủ ý: thêm chú thích "# mau-cung-ok" cuối dòng.
"""
import ast
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
DU_AN = GOC / "projects"
THAM_SO_MAU = {"color", "colour", "c", "c1", "c2", "bg", "fg", "fill", "stroke", "ink", "paper", "line_col", "sub_color",
               "unit_color", "side", "mau", "nen", "tint", "glow_color"}
HEX = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")


def _so(n):
    return isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool)


def _la_tuple_so(n, k=(3, 4)):
    return isinstance(n, ast.Tuple) and len(n.elts) in k and all(_so(e) for e in n.elts)


def kiem_file(path):
    """-> [(dòng, mô tả)] các màu cứng trong một file .py."""
    src = path.read_text(encoding="utf-8")
    dong = src.splitlines()
    try:
        cay = ast.parse(src)
    except SyntaxError as e:
        return [(e.lineno or 0, "không đọc được file: {}".format(e.msg))]
    ra, da = [], set()

    def them(n, mo_ta):
        if n.lineno in da or "mau-cung-ok" in dong[n.lineno - 1]:
            return
        da.add(n.lineno)
        ra.append((n.lineno, mo_ta))

    tham_so_mau = {}                                     # id(node tuple) -> tên tham số màu
    for n in ast.walk(cay):
        if isinstance(n, ast.Call):
            for kw in n.keywords:
                if kw.arg in THAM_SO_MAU:
                    tham_so_mau[id(kw.value)] = kw.arg
        if isinstance(n, (ast.FunctionDef, ast.Lambda)):
            a = n.args
            for arg, md in zip(a.args[len(a.args) - len(a.defaults):], a.defaults):
                if arg.arg in THAM_SO_MAU:
                    tham_so_mau[id(md)] = arg.arg
    for n in ast.walk(cay):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and HEX.match(n.value.strip()):
            them(n, "hex {}".format(n.value))
        elif _la_tuple_so(n):
            v = [e.value for e in n.elts]
            if all(isinstance(x, int) for x in v) and all(0 <= x <= 255 for x in v) and max(v) > 1:
                them(n, "tuple RGB {}".format(tuple(v)))
            elif id(n) in tham_so_mau and len(v) == 3 and all(0 <= x <= 2 for x in v):
                them(n, "màu 0..1 {} (tham số {})".format(tuple(v), tham_so_mau[id(n)]))
    return sorted(ra)


def co_chu_de(thu_muc):
    v = thu_muc / "video.py"
    return v.exists() and re.search(r"^\s*CHU_DE\s*=\s*['\"]", v.read_text(encoding="utf-8"), re.M) is not None


def kiem_video(thu_muc):
    """-> [(file tương đối, dòng, mô tả)]"""
    ra = []
    for f in sorted(thu_muc.rglob("*.py")):
        ra += [(f.relative_to(GOC).as_posix(), d, m) for d, m in kiem_file(f)]
    return ra


def kiem_tat_ca(ten=None):
    """-> {tên video: [cảnh báo]} cho video mới (có CHU_DE) hoặc danh sách tên chỉ định."""
    if ten:
        ds = [DU_AN / (t if (DU_AN / t).is_dir() else "video_" + t) for t in ten]
    else:
        ds = [p for p in sorted(DU_AN.iterdir()) if p.is_dir() and co_chu_de(p)]
    return {p.name: kiem_video(p) for p in ds}


def main():
    kq = kiem_tat_ca(sys.argv[1:])
    if not kq:
        print("Không có video mới (có CHU_DE) để kiểm; video cũ giữ bảng màu cũ.")
    for ten, ds in kq.items():
        print("{}: {} màu viết tay".format(ten, len(ds)))
        for f, d, m in ds:
            print("  CẢNH BÁO {}:{}  {}".format(f, d, m))


if __name__ == "__main__":
    main()
