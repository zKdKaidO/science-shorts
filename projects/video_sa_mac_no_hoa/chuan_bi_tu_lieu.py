"""Cắt tư liệu thật từ assets/goc/ ra assets/ (ảnh dọc 1620×2880 phủ trọn khung, và thẻ ảnh vệ tinh).
Chạy một lần từ gốc repo:  py -3.9 projects/video_sa_mac_no_hoa/chuan_bi_tu_lieu.py
Nguồn và giấy phép: assets/CREDIT.txt."""
from pathlib import Path

from PIL import Image

Image.MAX_IMAGE_PIXELS = None
A = Path(__file__).resolve().parent / "assets"
GOC = A / "goc"

# tên ra: (file gốc, tâm x theo tỷ lệ, tâm y theo tỷ lệ, phóng thêm ≥ 1)
DOC = {
    "iss_doc.jpg": ("iss_atacama.jpg", .50, .5, 1.0),
    "ve_tinh_truoc_doc.jpg": ("atacamadesert_oli_20260914_lrg.jpg", .50, .5, 1.0),
    "ve_tinh_sau_doc.jpg": ("atacamadesert_oli2_20261024_lrg.jpg", .50, .5, 1.0),
    "tham_hong_doc.jpg": ("hoa_tham_hong.jpg", .50, .5, 1.0),
    "doi_nui_doc.jpg": ("hoa_doi_nui.jpg", .50, .5, 1.0),
    "suong_mu_doc.jpg": ("hoa_suong_mu.jpg", .60, .5, 1.0),
    "pata_doc.jpg": ("pata_de_guanaco.jpg", .52, .5, 1.0),
    "nolana_doc.jpg": ("nolana.jpg", .46, .5, 1.0),
    "toan_canh_doc.jpg": ("hoa_toan_canh.jpg", .30, .5, 1.0),
}
# Thẻ vệ tinh có nhãn gốc: bỏ nhãn "Atacama Desert" bên trái và thước tỷ lệ góc dưới.
THE = {
    "the_truoc.jpg": "atacamabloom_oli_20260914.jpg",
    "the_sau.jpg": "atacamabloom_oli2_20261024.jpg",
}
HOP_THE = (.45, .0, .97, .90)


def doc(src, cx, cy, k, dst, size=(1620, 2880)):
    im = Image.open(GOC / src).convert("RGB")
    w, h = im.size
    bh = min(h, w * size[1] / size[0]) / k
    bw = bh * size[0] / size[1]
    x0 = min(max(0, cx * w - bw / 2), w - bw)
    y0 = min(max(0, cy * h - bh / 2), h - bh)
    im.resize(size, Image.LANCZOS, box=(x0, y0, x0 + bw, y0 + bh)).save(A / dst, quality=92)


def the(src, dst):
    im = Image.open(GOC / src).convert("RGB")
    w, h = im.size
    x0, y0, x1, y1 = HOP_THE
    box = (x0 * w, y0 * h, x1 * w, y1 * h)
    bw = box[2] - box[0]
    im.resize((900, round(900 * (box[3] - box[1]) / bw)), Image.LANCZOS, box=box).save(A / dst, quality=94)


if __name__ == "__main__":
    for dst, (src, cx, cy, k) in DOC.items():
        doc(src, cx, cy, k, dst)
        print("ok", dst)
    for dst, src in THE.items():
        the(src, dst)
        print("ok", dst)
