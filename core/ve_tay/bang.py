"""BangVe — điều phối hình DOODLE vẽ dần trong một khung (hình minh hoạ dự phòng khi không có ảnh thật,
clip hay mô hình 3D). Chữ vẫn dùng the_chu / typography như mọi video.

    from core.ve_tay import BangVe
    def khung1(img, add, u, D):
        b = BangVe(img, add, u, D)                     # giữ nền của video (tối / chủ đề); nen="trang_nga" = giấy
        ic = b.ve_svg("user", 540, 900, 220, t0=0.5)   # màu tự theo nền: nét sáng trên nền tối, mực đen trên giấy
        b.to_mau(ic, t0=ic.t1)                         # tô màu nhấn của bảng màu / chủ đề
        b.xong()                                       # bàn tay (nếu bật TAY và có ảnh), gọi cuối

Mọi mục (Muc) có .t0, .t1, .vung (nếu tô được), .hop (x0, y0, x1, y1). Hàm thuần theo u."""
import math
import zlib
from functools import lru_cache

import numpy as np

from ..engine import H, IMAGE, W, WHITE, size_of
from . import tay as _tay
from .anh import phan_tich
from .chu import chu_net
from .net import Lich, Net, ban_ghi, cung, hat, in_out_cubic, lay_mau_deu, rung_tay
from . import phac
from .svg import doc_svg, tim_icon, vung_icon

# ------------------------------------------------------------------ bảng màu (xem references/mau.md)
GIAY = {"trang_nga": ((246, 241, 230), (236, 229, 212), (251, 248, 241)),
        "trang": ((250, 250, 247), (240, 240, 235), (255, 255, 252)),
        "kraft": ((222, 205, 178), (208, 189, 160), (230, 216, 192))}
MUC = (28, 28, 30)              # giấy: bút dạ đen (không đen tuyệt đối)
NHAN = (226, 74, 38)            # giấy: đỏ cam — MỘT màu nhấn duy nhất
TO_NHAT = (243, 170, 140)       # giấy: đỏ cam pha giấy (tô nền nhạt sau chữ)
TAY = False                     # bật bàn tay 2D (cần assets/tay/meta.json); mặc định không có tay

F_DAM = None                    # gán ở __init__ (tránh vòng import)
F_TAY = None
NGOAI = np.array([W + 200.0, H + 260.0])          # chỗ tay chờ ngoài khung (dưới phải)
CANH_BAO = []                                     # kiểm tra: máy quay chạy khi đang viết chữ nhỏ...


def _lin(c):
    c = np.asarray(c, float) / 255
    return tuple(np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4))


def giay(img, u=0.0, kieu="trang_nga", vig=0.12, k=0.55):
    """Nền giấy (GPU, post pass 0, kiểu nền 'giay'): thớ sợi + đốm rất nhẹ, vignette, KHÔNG đổi theo thời gian."""
    n0, n1, n2 = GIAY[kieu]
    img.nen = (4, _lin(n0), _lin(n1), _lin(n2), 0.0, k, vig)


def _don(c):
    return tuple(v / 255 for v in c)


class Muc:
    """Một thứ được vẽ. Kiểu 'muc': nét mực vẽ thẳng; kiểu 'lo': ảnh (chữ/tranh/tô đặc) lộ qua vệt bút."""

    def __init__(self, nets, t0, toc_do, dur=None, anh=None, tam=None, tu_the="ve", co=None, ten=""):
        self.nets = nets
        allp = np.vstack([n.P for n in nets])
        rr = max(n.r for n in nets)
        if anh is not None:
            w, h = size_of(anh)
            self.hop = (tam[0] - w / 2, tam[1] - h / 2, tam[0] + w / 2, tam[1] + h / 2)
        else:
            self.hop = (allp[:, 0].min() - rr, allp[:, 1].min() - rr, allp[:, 0].max() + rr, allp[:, 1].max() + rr)
        self.lich = Lich(nets, t0, toc_do, dur)
        self.t0, self.t1 = self.lich.t0, self.lich.t1
        self.anh, self.tam = anh, tam
        self.tu_the, self.co, self.ten = tu_the, co, ten
        self.vung = None

    @property
    def dau(self):
        return self.nets[0].P[0]

    @property
    def cuoi(self):
        return self.nets[-1].P[-1]


class BangVe:
    def __init__(self, img, add, u, D, may_quay=None, tay=None, nen=None, ti_le_tay=1.0, ten=""):
        self.img, self.add, self.u, self.D = img, add, float(u), float(D)
        self.muc = []
        self._kenh = 0
        self.keys = may_quay or [(0.0, (W / 2, H / 2), 1.0)]
        self.F, self.z = self._cam(self.u)
        self.co_tay = TAY if tay is None else tay
        self.ti_le_tay = ti_le_tay
        self.ten = ten
        if nen:
            giay(img, u, nen)
        self.MUC, self.NHAN, self.PHU = bang_mau_net(nen)

    # ---------------------------------------------------------------- máy quay 2D
    def _cam(self, u):
        """keys: [(t bắt đầu chuyển, (fx, fy) tâm nhìn trên bảng, zoom[, thời gian chuyển=0.9])]."""
        k0 = self.keys[0]
        F, z = np.array(k0[1], float), float(k0[2])
        for k in self.keys[1:]:
            t, f, zz = k[0], np.array(k[1], float), float(k[2])
            dur = k[3] if len(k) > 3 else 0.9
            if u <= t:
                break
            e = in_out_cubic((u - t) / dur)
            F, z = F + (f - F) * e, z + (zz - z) * e
        return F, z

    def cam_dang_chay(self, a, b):
        """Máy quay có chuyển động trong [a, b] không."""
        for k in self.keys[1:]:
            dur = k[3] if len(k) > 3 else 0.9
            if k[0] < b and k[0] + dur > a:
                return True
        return False

    def mh(self, P):
        """Toạ độ bảng -> màn hình."""
        return np.array([W / 2, H / 2]) + (np.asarray(P, float) - self.F) * self.z

    # ---------------------------------------------------------------- vẽ một mục ở thời điểm u
    def _ve(self, m):
        u, img = self.u, self.img
        if u < m.t0:
            return m
        xong = u >= m.t1
        if m.anh is not None:
            w, h = size_of(m.anh)
            c = self.mh(m.tam)
            if xong or self._kenh > 3:
                img.put(IMAGE, c[0], c[1], w / 2 * self.z, h / 2 * self.z, WHITE, 1.0, image=m.anh)
                return m
            k = self._kenh
            self._kenh += 1
            tien = m.lich.tien_do(u)
            for nt, p in zip(m.nets, tien):
                if p > 0:
                    img.mat_na[k].append(ban_ghi(self.mh(nt.phan(p)), nt.r * self.z, (1.0, 1.0, 1.0)))
            img.put(15, c[0], c[1], w / 2 * self.z, h / 2 * self.z, WHITE, 1.0, z=float(k), image=m.anh)
            return m
        tien = np.ones(len(m.nets)) if xong else m.lich.tien_do(u)
        cum = [ban_ghi(self.mh(nt.phan(p)), nt.r * self.z, _don(nt.mau)) for nt, p in zip(m.nets, tien) if p > 0]
        if cum:
            img.ghi(np.concatenate(cum))
        return m

    def _them(self, m):
        self.muc.append(m)
        if self.u >= m.t0:
            ghi_trace(self.mh(m.hop[:2]), self.mh(m.hop[2:]), m.ten)
        return self._ve(m)

    # ---------------------------------------------------------------- API vẽ
    def ve_chu(self, text, x, y, co=80, mau=None, t0=0.0, toc_do=None, dur=None, font=None, can="giua"):
        """Viết chữ: thân chữ từng ký tự trái->phải, dấu sau; xong hiện chữ đặc mép mịn.
        (x, y) = tâm (can='giua') hoặc mép trái + giữa dòng (can='trai')."""
        font = font or (F_DAM if co >= 110 else F_TAY)
        mau = mau or self.MUC
        anh, nets, tam = _chu(text, font, int(round(co)), tuple(mau), float(x), float(y), can)
        w, h = size_of(anh)
        toc = toc_do or (650 + 4.5 * co)
        m = Muc(nets, t0, toc, dur, anh=anh, tam=tam, co=co, ten="chu:" + text)
        m.rong, m.cao = w, h
        if co < 70 and self.cam_dang_chay(m.t0, m.t1):
            CANH_BAO.append("máy quay chạy khi đang viết chữ nhỏ '{}' ({:.1f}-{:.1f}s)".format(text, m.t0, m.t1))
        return self._them(m)

    def ve_svg(self, ten, x, y, co=120, mau=None, t0=0.0, toc_do=520.0, dur=None, do_day=1.0):
        """Icon nét mảnh (Tabler/Lucide) vẽ theo path gốc; (x, y) = tâm icon; co = cạnh (px)."""
        nets, vung = _icon(str(tim_icon(ten)), float(x), float(y), float(co), tuple(mau or self.MUC), float(do_day))
        m = Muc(nets, t0, toc_do, dur, ten="svg:" + str(ten))
        m.vung = vung
        return self._them(m)

    def ve_hinh(self, kieu, *tham, mau=None, t0=0.0, toc_do=1300.0, dur=None, do_day=5.0, seed=0, **kw):
        """Hình phác tay (Rough.js): 'duong' (a, b) | 'khung' (x0, y0, x1, y1) | 'gach_chan' (x0, x1, y)
        | 'khoanh' (cx, cy, rx, ry) | 'mui_ten' (a, b). do_day = bề rộng nét bút dạ (px)."""
        nets = _hinh(kieu, tuple(tham), tuple(mau or self.MUC), float(do_day), seed, tuple(sorted(kw.items())))
        m = Muc(nets, t0, toc_do, dur, ten="hinh:" + kieu)
        if kieu in ("khung", "khoanh"):
            m.vung = self._vung_hinh(kieu, tham)
        return self._them(m)

    @staticmethod
    def _net_hinh(kieu, tham, mau, do_day, seed, kw):
        rng = np.random.RandomState(hat(kieu, tham, seed))
        if kieu == "duong":
            ds = phac.duong(rng, tham[0], tham[1], **kw)
        elif kieu == "khung":
            ds = phac.khung(rng, *tham, **kw)
        elif kieu == "gach_chan":
            ds = phac.gach_chan(rng, *tham, **kw)
        elif kieu == "khoanh":
            ds = phac.ellipse(rng, (tham[0], tham[1]), tham[2], tham[3], **kw)
        elif kieu == "mui_ten":
            ds = phac.mui_ten(rng, tham[0], tham[1], **kw)
        else:
            raise ValueError("ve_hinh: kiểu '{}' không có".format(kieu))
        return [Net(P, do_day / 2, mau) for P in ds]

    @staticmethod
    def _vung_hinh(kieu, tham):
        if kieu == "khung":
            x0, y0, x1, y1 = tham
            return np.ones((int(y1 - y0), int(x1 - x0)), bool), x0, y0
        cx, cy, rx, ry = tham
        yy, xx = np.mgrid[-int(ry):int(ry) + 1, -int(rx):int(rx) + 1]
        return (xx / rx) ** 2 + (yy / ry) ** 2 <= 1, cx - int(rx), cy - int(ry)

    def to_mau(self, vung, mau=None, t0=0.0, dur=None, kieu="hachure", goc=-41.0, khoang=None, toc_do=2200.0):
        """Tô vùng sau khi vẽ viền: 'hachure' = nét bút dạ quét chéo zíc-zắc; 'dac' = tô kín (ảnh lộ qua vệt bút).
        vung: Muc có .vung | (mask bool, x0, y0) | ('tron', cx, cy, r) | ('chu_nhat', x0, y0, x1, y1)."""
        from scipy import ndimage
        if isinstance(vung, Muc):
            vung = vung.vung
        if isinstance(vung[0], str) and vung[0] == "tron":
            vung = self._vung_hinh("khoanh", (vung[1], vung[2], vung[3], vung[3]))
        elif isinstance(vung[0], str) and vung[0] == "chu_nhat":
            vung = self._vung_hinh("khung", vung[1:])
        mask, x0, y0 = vung
        mau = mau or self.NHAN
        khoa = (zlib.crc32(np.packbits(mask).tobytes()), mask.shape, float(x0), float(y0), tuple(mau), kieu,
                float(goc), khoang)
        if khoa not in _TO:
            _TO[khoa] = _to(mask, float(x0), float(y0), tuple(mau), kieu, float(goc), khoang)
        nets, anh, tam = _TO[khoa]
        return self._them(Muc(nets, t0, toc_do, dur, anh=anh, tam=tam, tu_the="nghieng",
                              ten="to_dac" if anh is not None else "to"))

    def ve_anh(self, file, x, y, rong=600, t0=0.0, dur_net=None, dur_to=None, so_mau=6, toc_net=1400.0,
               toc_to=4200.0):
        """Tranh có sẵn: vẽ nét mực trước, rồi tô từng nhóm màu (sáng trước tối sau). -> (mục nét, [mục màu])."""
        p = phan_tich(str(file), int(rong), so_mau, tuple(self.MUC))
        tam = np.array([x, y], float)
        net = Muc([Net(P + tam, p["r"]) for P in p["net"]], t0, toc_net, dur_net, anh=p["net_anh"], tam=tam,
                  ten="anh:net")
        t = net.t1 + 0.25
        mau = []
        tong = sum(sum(np.hypot(*np.diff(q, axis=0).T).sum() for q in qs) for _, qs in p["nhom"]) or 1.0
        for im, qs in p["nhom"]:
            nets = [Net(q + tam, 20.0) for q in qs]
            d = None if dur_to is None else dur_to * sum(n.dai for n in nets) / tong
            m = Muc(nets, t, toc_to, d, anh=im, tam=tam, tu_the="nghieng", ten="anh:mau")
            mau.append(m)
            t = m.t1 + 0.1
        for m in mau:                       # màu nằm DƯỚI nét mực
            self._them(m)
        self._them(net)
        return net, mau

    # ---------------------------------------------------------------- bàn tay 2D (tuỳ chọn)
    def but(self):
        """-> (điểm màn hình, độ nhấc) của đầu bút tại u, hoặc None khi không vẽ gì."""
        u = self.u
        dang = [m for m in self.muc if m.t0 <= u <= m.t1]
        if dang:
            m = max(dang, key=lambda m: m.t0)
            P, nang = m.lich.but(u)
            return self.mh(P), nang
        truoc = [m for m in self.muc if m.t1 < u]
        sau = [m for m in self.muc if m.t0 > u]
        a = max(truoc, key=lambda m: m.t1) if truoc else None
        b = min(sau, key=lambda m: m.t0) if sau else None
        if a and b and b.t0 - a.t1 <= 1.4:
            x = (u - a.t1) / (b.t0 - a.t1)
            return cung(self.mh(a.cuoi), self.mh(b.dau), x, 0.18), math.sin(math.pi * x)
        if a and u - a.t1 < 0.6:
            return cung(self.mh(a.cuoi), NGOAI, (u - a.t1) / 0.6, 0.1), 1.0
        if b and b.t0 - u < 0.6:
            return cung(NGOAI, self.mh(b.dau), 1 - (b.t0 - u) / 0.6, 0.1), 1.0
        return None

    def xong(self):
        """Gọi cuối hàm khung: vẽ bàn tay 2D ở đầu bút (chỉ khi TAY bật và có ảnh tay). Lắc quanh đầu bút."""
        if not self.co_tay:
            return None
        tay = _tay.anh_tay()
        st = self.but()
        if tay is None or st is None:
            return None
        P, nang = st
        u = self.u
        goc = 0.03 * math.sin(2 * math.pi * 0.9 * u) + 0.015 * math.sin(2 * math.pi * 2.3 * u + 1.0)
        _tay.ve_tay(self.img, tay, P[0], P[1], goc, self.ti_le_tay * self.z, nang)
        return None


def bang_mau_net(nen=None):
    """(mực, nhấn, phụ) 0..255 theo nền: giấy -> đen + đỏ cam; video có CHU_DE -> chu/nhan_chinh/chu_phu của
    chủ đề; nền tối mặc định -> INK/ACCENT/MUTED của design_tokens (nét sáng trên nền tối)."""
    if nen:
        return MUC, NHAN, (110, 104, 96)
    from .. import bang_mau, design_tokens as dt
    if bang_mau.dang_dung():
        return tuple(bang_mau.mau("chu")), tuple(bang_mau.mau("nhan_chinh")), tuple(bang_mau.mau("chu_phu"))
    return tuple(dt.INK), tuple(dt.ACCENT), tuple(dt.MUTED)


def ghi_trace(p0, p1, ten):
    """Ghi hộp hình doodle vào the_chu.TRACE (cùng định dạng thẻ: tâm x, y, rộng, cao, nhãn) để kiểm chồng chữ."""
    from .. import the_chu
    if the_chu.TRACE is not None:
        the_chu.TRACE.append(((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, abs(p1[0] - p0[0]), abs(p1[1] - p0[1]),
                              "doodle:" + ten))


def _anh_vung(mask, x0, y0, mau):
    """Ảnh màu đặc của vùng (scale RS, mép mịn) + tâm (toạ độ bảng)."""
    from PIL import Image, ImageFilter
    from ..engine import RS
    h, w = mask.shape
    a = Image.fromarray((mask * 255).astype(np.uint8)).resize((w * RS, h * RS), Image.BILINEAR)
    a = a.filter(ImageFilter.GaussianBlur(0.8))
    im = Image.merge("RGBA", [Image.new("L", a.size, v) for v in mau] + [a])
    im.info["scale"] = RS
    return im, np.array([x0 + w / 2, y0 + h / 2], float)


_TO = {}


def _to(mask, x0, y0, mau, kieu, goc, khoang):
    from scipy import ndimage
    cao = max(mask.shape)
    khoang = khoang or float(np.clip(cao / 9.0, 5.0, 16.0))
    if kieu == "hachure":
        r = khoang * 0.36
        trong = ndimage.binary_erosion(mask, iterations=max(1, int(round(r * 0.9))))
        if not trong.any():
            trong = mask
        return [Net(P, r, mau) for P in phac.hachure(trong, x0, y0, goc, khoang)], None, None
    anh, tam = _anh_vung(mask, x0, y0, mau)
    ds = phac.hachure(ndimage.binary_dilation(mask, iterations=2), x0, y0, goc, khoang)
    return [Net(P, khoang * 0.8) for P in ds], anh, tam


@lru_cache(maxsize=256)
def _chu(text, font, co, mau, x, y, can):
    anh, nhom = chu_net(text, font, co, mau)
    w, h = size_of(anh)
    tam = np.array([x + (w / 2 if can == "trai" else 0.0), y], float)
    return anh, [Net(P + tam, r) for _, ds, r in nhom for P in ds], tam


@lru_cache(maxsize=256)
def _icon(file, x, y, co, mau, do_day):
    duong, vb, day = doc_svg(file)
    k = co / vb[0]
    goc = np.array([x - co / 2, y - vb[1] * k / 2])
    r = max(day * k / 2 * do_day, 1.2)
    s = hat(file, x, y, co)
    nets = [Net(rung_tay(lay_mau_deu(d * k + goc), s + i, 0.5), r, mau) for i, d in enumerate(duong)]
    return nets, vung_icon(duong, vb, co, goc[0], goc[1], 2 * r)


@lru_cache(maxsize=256)
def _hinh(kieu, tham, mau, do_day, seed, kw):
    return BangVe._net_hinh(kieu, tham, mau, do_day, seed, dict(kw))
