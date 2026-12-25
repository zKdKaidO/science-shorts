"""Kiểm tra tài nguyên v2, không render và không ghi nguồn khi preflight."""
import math
from .. import thu_vien_am as tv


def xac_minh(m):
    p = tv.GOC / m["file"]
    if not p.is_file() or not p.stat().st_size:
        raise ValueError("Thiếu hoặc rỗng " + m["file"])
    row = tv.giay_phep().get(m["id"])
    if not row or not row.get("giay_phep") or row["ten_file"] != m["file"]:
        raise ValueError("Thiếu hoặc lệch giấy phép " + m["file"])
    return m


def kiem(cfg, rows, durs, directory):
    from core.pipeline import PAD, FPS
    from .. import am_thanh as at
    from . import giong, nhac, nen_khong_gian, sfx, tron
    from .moc import BoMoc
    tron.kiem_cau_hinh(cfg)
    giong.kiem_tra(giong.cau_hinh(cfg.get("giong", "ban_B")))
    plan = []
    for r in rows:
        k = r["k"]
        d = durs[k] + getattr(r.get("fn"), "hold_after", PAD) if k in durs else r["reference"]
        plan.append(dict(r, D=math.ceil(d*FPS-1e-9)/FPS))
    bo = BoMoc(plan, directory / "voice", lambda row, t: t)
    notes = []

    def check(m):
        xac_minh(m)
        if tv.chi_youtube([m["id"]]):
            notes.append("Chỉ YouTube " + m["file"])

    def lib(name):
        m = tv.tim_sfx(name)
        if name.startswith("lib?:"):
            for item in tv.muc_luc()["sfx"].values():
                if item["nhom"] == m["nhom"]:
                    check(item)
        else:
            check(m)

    fx = sfx.cau_hinh(cfg.get("sfx"))
    if fx:
        for _, cue in sfx.danh_sach_cue(fx, bo):
            name = cue["am"]
            if name.startswith("mau:"):
                sfx.mau_du_an(directory, name)
            elif tv.la_ten_lib(name):
                lib(name)
            else:
                name = name.removeprefix("tong_hop:")
                if name not in at.GEN and not any((at.SFX_DIR / (name + "." + ext)).is_file()
                                                  for ext in ("wav", "mp3", "ogg", "flac", "m4a", "aac")):
                    raise ValueError("Thiếu SFX " + name)
    amb = nen_khong_gian.cau_hinh(cfg.get("ambience"))
    if amb and amb["loai"] not in nen_khong_gian.LOAI:
        lib(amb["loai"])
    music = nhac.cau_hinh(cfg.get("nhac"))
    if music and music["nguon"] == "thu_vien":
        mood = nhac.mood_khung(music, bo.thu_tu[0])
        req = dict(tam_trang=music.get("tam_trang") or nhac.MOOD[mood]["thu_vien"], file=music.get("file"))
        try:
            check(tv.chon_nhac(req, bo.tong, directory.name))
        except ValueError as e:
            if music["neu_thieu"] == "loi":
                raise
            notes.append(f"{e} → {music['neu_thieu']}")
    elif music and music["nguon"] != "tu_tao":
        raise ValueError("Sai nguồn nhạc")
    return notes

