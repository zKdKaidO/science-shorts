"""Thước dây. Nhìn ngang: bàn trái, cốc đỏ phải. Ô dưới là mặt cắt ngang của dải."""
from math import *
from core.minh_hoa import sm, mix, W, A, C
from core.visual import vector_layer

THEME = ('7FD6B0', '0E1F1C')
INK = 'FFD470'
ACCENTS = {1: ['cúi xuống'], 2: ['dài hơn cả cái hộp'], 3: ['dễ đổ sang bên'], 4: ['cái cốc đỏ'],
           5: ['kéo và nén'], 6: ['bản lề'], 7: ['lòng máng'], 8: ['đường cong nhỏ']}

PAPER = 'FBF3DE/E9DDBF'
STEELT = 'FFF1A8/E8CF5A'
EDGE, Y0, CUPX = 300, 960, 900
HAND = 220
RED, BLUE = 'FF6B5E', '6FB2FF'


def T(d, phrase, frac):
    v = d.when(phrase)
    return v if v is not None else frac * d.end


def table(v):
    v.shape('B9824E/8A5A30', (-20, Y0 + 6), (EDGE, Y0 + 6), (EDGE, Y0 + 50), (-20, Y0 + 50))
    v.line('E4B47E', 4, (-20, Y0 + 8), (EDGE, Y0 + 8), a=.8)
    v.shape('6E4524', (40, Y0 + 50), (70, Y0 + 50), (70, Y0 + 520), (40, Y0 + 520))
    v.shape('B9824E/8A5A30', (780, Y0 + 6), (1100, Y0 + 6), (1100, Y0 + 50), (780, Y0 + 50))
    v.line('E4B47E', 4, (780, Y0 + 8), (1100, Y0 + 8), a=.8)
    v.shape('6E4524', (1000, Y0 + 50), (1030, Y0 + 50), (1030, Y0 + 520), (1000, Y0 + 520))


def cup(v, glow=0.):
    x = CUPX
    v.oval('000000', x, Y0 + 4, 70, 10, a=.3, k=3)
    v.shape('FF6B6B/E23B3B/8E1C1C', (x - 58, Y0 - 150), (x + 58, Y0 - 150), (x + 46, Y0 + 4), (x - 46, Y0 + 4))
    v.oval('FFB0A8/B42A2A', x, Y0 - 150, 58, 12)
    v.line('FFFFFF', 6, (x - 40, Y0 - 130), (x - 32, Y0 - 20), a=.35)
    v.line('E23B3B', 12, (x + 54, Y0 - 120), (x + 92, Y0 - 110, x + 92, Y0 - 40, x + 50, Y0 - 34))


def finger(v, x, y, a=1):
    v.line('E7A287', 52,(x-47,y-91),(x-19,y-68),(x,y-30),a=a)
    v.oval('F2B8A0/D98C75', x, y - 26, 34, 30, a=a)
    v.oval('FFE3D6', x - 8, y - 40, 14, 9, a=.6 * a)


def shape_w(xi):
    return (xi ** 4 - 4 * xi ** 3 + 6 * xi ** 2) / 3


def strip_pts(L, tip, x0=HAND, fold=None, n=60):
    """Đường tâm dải: bắt đầu ở tay, nằm trên bàn tới mép, sau đó công xôn dài L."""
    pts = [(x0, Y0)]
    if fold is None:
        # Giữ nguyên chiều dài: tích phân theo góc nghiêng của dầm công xôn tải đều.
        th = min(1.45, tip / (.75 * L)) if L > 1 else 0.
        x, y = EDGE, Y0
        pts.append((x, y))
        for j in range(1, n + 1):
            xi = (j - .5) / n
            a = th * (xi ** 3 - 3 * xi ** 2 + 3 * xi)
            x += L / n * cos(a)
            y += L / n * sin(a)
            pts.append((x, y))
        return pts
    sf, ang = fold
    for j in range(11):
        pts.append((EDGE + sf * j / 10, Y0))
    hx, hy = EDGE + sf, Y0
    rest = L - sf
    for j in range(1, n + 1):
        s = rest * j / n
        pts.append((hx + s * cos(ang), hy + s * sin(ang)))
    return pts


def strip(v, pts, curve=0., col=PAPER, ticks=1., w=9, a=1, flat_zone=None):
    v.line('000000', w + 4, *[(x, y + 4) for x, y in pts], a=.25 * a)
    v.line(col, w, *pts, a=a)
    if curve > 0:
        # Hai mép vểnh: viền sáng phía trên tâm dải
        seg = pts if flat_zone is None else [p for p in pts if not flat_zone[0] <= p[0] <= flat_zone[1]]
        runs, cur = [], []
        for p in pts:
            if flat_zone is not None and flat_zone[0] <= p[0] <= flat_zone[1]:
                if len(cur) > 1:
                    runs.append(cur)
                cur = []
            else:
                cur.append(p)
        if len(cur) > 1:
            runs.append(cur)
        for r in runs:
            v.line('FFFFFF', 4, *[(x, y - 9 * curve) for x, y in r], a=.75 * curve * a)
    if ticks > 0:
        acc = 0.
        for p, q in zip(pts, pts[1:]):
            dx, dy = q[0] - p[0], q[1] - p[1]
            L = hypot(dx, dy)
            if L < 1e-6:
                continue
            while acc <= L:
                f = acc / L
                x, y = p[0] + dx * f, p[1] + dy * f
                nx, ny = -dy / L, dx / L
                v.line('2B2B2B', 2, (x, y), (x + nx * 8, y + ny * 8), a=.8 * ticks * a)
                acc += 26
            acc -= L


def xsec(v, cx, cy, depth=0., tilt=0., s=1., col=PAPER, a=1, glow=0., dots=0., heat=0.):
    """Mặt cắt ngang của dải: cung có độ sâu depth (px), nghiêng tilt (rad)."""
    pts = []
    for j in range(41):
        f = j / 40 * 2 - 1
        # Chiều dài mặt cắt giữ nguyên khi thay đổi độ cong.
        phi = depth / 55
        if phi > .0001:
            x, y = 110*sin(f*phi)/phi, 110*(cos(f*phi)-1)/phi
        else:
            x,y = f*110,0
        pts.append((cx + s * (x * cos(tilt) - y * sin(tilt)), cy + s * (x * sin(tilt) + y * cos(tilt))))
    if glow > 0:
        v.line('FFE27A', 22 * s, *pts, a=.35 * glow * a)
    v.line(col, 9 * s, *pts, a=a)
    if dots > 0:
        for j in range(0, 41, 5):
            x, y = pts[j]
            h = (j / 40 * 2 - 1) ** 2
            c = RED if h > .5 and heat > 0 else (BLUE if h < .2 and heat > 0 else 'FFFFFF')
            v.oval(c if heat > 0 else 'FFFFFF', x, y, 7 * s, a=dots * a)
    return pts


def inset(v, a=1):
    v.shape('0A1614', (300, 1200), (780, 1200), (780, 1420), (300, 1420), a=.75 * a)
    v.line('3C6A5E', 3, (300, 1200), (780, 1200), (780, 1420), (300, 1420), (300, 1200), a=a)


def tape_case(v, x, y, s=1., a=1, spin=0., coil=1., slot=False):
    with v.group(x, y, s=s):
        v.shape('FFD84A/F2B21C/9E6E0B', (-100, -100), (90, -100), (100, -90), (100, 100), (-100, 100), a=a)
        v.oval('2A2A2A', 0, 0, 70, a=.85 * a)
        r0, r1 = 22, 22 + 42 * coil
        n = 6
        pts = [((r0 + (r1 - r0) * j / (n * 40)) * cos(j / 40 * tau + spin), (r0 + (r1 - r0) * j / (n * 40)) * sin(j / 40 * tau + spin))
               for j in range(n * 40 + 1)]
        v.line('FFF1A8', 4, *pts, a=a)
        if slot:
            v.line('FFF1A8',4,(0,r1),(45,r1,59,90,102,90),a=a)
        v.oval('C9D3DE/6B7685', 0, 0, 18, a=a, k=2)
        v.line('6B7685', 4, (0, 0), (14 * cos(spin), 14 * sin(spin)), a=a)
        if slot:
            v.shape('1A1A1A', (92, 84), (108, 84), (108, 96), (92, 96), a=a)


# ---------------------------------------------------------------- vẽ
def draw(d):
    k, t, u = d.k, d.t, d.u
    REACH = CUPX - 46 - EDGE   # độ dài cần để chạm cốc

    if k == 1:
        t_half = T(d, 'Mới đi được nửa đường', .55)
        t_droop = T(d, 'đầu thước cúi xuống', .7)
        L = mix(20, REACH * .55, sm(t, .2, t_droop + .6))
        tip = min(260., 18 * (L / 120) ** 4)
        with vector_layer(d.img) as v:
            table(v)
            cup(v)
            strip(v, strip_pts(L, tip))
            finger(v, HAND - 10 + 0 * L, Y0 - 4)
        g = sm(t, t_droop, t_droop + .6)
        if g > 0:
            x1, y1 = strip_pts(L, tip)[-1]
            for j in range(10):
                f = j / 10
                d.dot(mix(x1, CUPX - 60, f), mix(y1, Y0 - 60, f), 4, A, g * .8)
        return

    if k == 2:
        t_bar = T(d, 'Mình dán cả dải', .02)
        t_try = T(d, 'Thử lại', .12)
        t_back = T(d, 'thu thước về, cuộn lại', .35)
        t_long = T(d, 'thanh cứng dài hơn', .55)
        bar = sm(t, t_bar + .2, t_bar + 1.0)
        L0 = REACH * .55
        L = mix(L0, REACH, sm(t, t_try, t_try + 1.4))
        tip = mix(min(260., 18 * (L0 / 120) ** 4), 0, bar)
        back = sm(t, t_back, t_back + 1.6)
        caseA = sm(t, t_back - .8, t_back)
        with vector_layer(d.img) as v:
            table(v)
            cup(v)
            if back <= 0:
                bx = EDGE - 80
                v.shape('9A6A3C/6E4524', (bx, Y0 + 5), (EDGE + L, Y0 + 5 + 0), (EDGE + L, Y0 + 22), (bx, Y0 + 22), a=bar)
                strip(v, strip_pts(L, tip))
                finger(v, HAND - 10, Y0 - 4)
            else:
                # Cuộn vào hộp: dải ngắn lại, thanh thò ra khỏi hộp
                cx, cy = 160, Y0 - 100
                tape_case(v, cx, cy, .9, caseA, spin=-back * 6, coil=.3 + .5 * back)
                Lr = mix(L,510,back)
                v.shape('9A6A3C/6E4524', (cx + 40, cy + 70), (cx + 40 + 560, cy + 70), (cx + 40 + 560, cy + 86), (cx + 40, cy + 86))
                strip(v, [(cx + 90, cy + 70), (cx + 90 + Lr, cy + 70)])
        if back > 0:
            x = sm(t, t_long, t_long + .5)
            d.l(560, 820, 620, 880, 'FF5D5D', 10, x)
            d.l(620, 820, 560, 880, 'FF5D5D', 10, x)
        hit = sm(t, t_try + 1.2, t_try + 1.5) * (1 - sm(t, t_back - .5, t_back))
        if hit > 0:
            d.glow(CUPX - 58, Y0 - 10, 120, 120, A, .5 * hit)
        return

    if k == 3:
        t_off = T(d, 'Gỡ thanh ra', .02)
        t_edge = T(d, 'xoay nó đứng trên cạnh', .12)
        t_long = T(d, 'một mép giấy phải dài ra', .35)
        t_fall = T(d, 'dễ đổ sang bên', .72)
        stand = sm(t, t_edge, t_edge + 1.0)
        fall = sm(t, t_fall, t_fall + 1.2)
        L = REACH * .8
        tip = mix(min(260., 18 * (REACH * .55 / 120) ** 4), 18, stand) + 120 * fall
        pts = strip_pts(L, tip)
        with vector_layer(d.img) as v:
            table(v)
            cup(v)
            hgt = 34 * stand * (1 - .7 * fall)
            if hgt > 2:
                top = [(x, y - hgt) for x, y in pts]
                v.shape('FBF3DE/D8CBA8', *(pts + list(reversed(top))), a=.95)
                v.line('2B2B2B', 2, *top, a=.25 * (1 - fall))
            strip(v, pts, ticks=1 - stand * .9 + .0)
            finger(v, HAND - 10, Y0 - 4 - hgt * .3)
            inset(v)
            xsec(v, 540, 1310, 0, tilt=mix(0, pi / 2, stand) + .9 * fall, s=.7)
        g = sm(t, t_long, t_long + .6) * (1 - sm(t, t_fall, t_fall + .4))
        if g > 0:
            mx = EDGE + L * .45
            d.arrow(mx, Y0 - 52, mx - 70, Y0 - 52, RED, 7, g)
            d.arrow(mx, Y0 - 52, mx + 70, Y0 - 52, RED, 7, g)
            d.arrow(mx - 70, Y0 + 22, mx - 10, Y0 + 22, BLUE, 7, g)
            d.arrow(mx + 70, Y0 + 22, mx + 10, Y0 + 22, BLUE, 7, g)
        d.tag('Nhìn từ đầu dải giấy',540,1150,32,C)
        if g>.01:
            d.tag('Dài ra',495,811,33,RED,g)
            d.tag('Ngắn lại',495,1068,33,BLUE,g)
        return

    if k == 4:
        t_lift = T(d, 'chỉ nâng hai mép lên', .12)
        t_roll = T(d, 'Lấy cái ống tròn vuốt', .3)
        t_push = T(d, 'Đẩy ra từ từ', .62)
        t_look = T(d, 'Nhìn kìa', .82)
        dep = mix(0, 22, sm(t, t_lift, t_lift + .8))
        roll = sm(t, t_roll, t_roll + 2.0)
        L0 = REACH * .45
        L = mix(L0, REACH, sm(t, t_push, t_look + .8))
        curve = roll
        tip = mix(min(260., 18 * (L0 / 120) ** 4), 3 * (L / REACH), sm(roll, 0, 1))
        pts = strip_pts(L, tip)
        rx = mix(HAND, EDGE + L0, roll)
        with vector_layer(d.img) as v:
            table(v)
            cup(v, glow=0)
            xl = rx if roll < 1 else 2000
            strip(v, pts, curve=1, flat_zone=(xl, 4000) if roll < 1 else None)
            if 0 < roll < 1:
                v.oval('9FB6C8/4F6578', rx, Y0 - 26, 24, a=1, k=2)
                v.line('FFFFFF', 3, (rx - 12, Y0 - 40), (rx + 4, Y0 - 44), a=.6)
            finger(v, HAND - 10, Y0 - 4)
            inset(v)
            xsec(v, 540, 1330, dep + 20 * roll, s=.9, glow=sm(t, t_roll + 1.6, t_roll + 2.2))
        lab = sm(t, t_roll + 1.6, t_roll + 2.2)
        d.tag('Cong ngang', 540, 1240, 40, A, lab)
        hit = sm(t, t_look + .6, t_look + .9)
        if hit > 0:
            d.glow(CUPX - 58, Y0 - 10, 120, 120, A, .55 * hit)
        return

    if k == 5:
        t_flat = T(d, 'Ở tờ phẳng', .12)
        t_curve = T(d, 'Uốn cong hai mép', .4)
        t_heat = T(d, 'chịu kéo và nén khác nhau', .86)
        dl = sm(t, t_flat, t_flat + .8)
        dr = sm(t, t_curve, t_curve + .8)
        heat = sm(t, t_heat - .6, t_heat + .3)
        d.tag('Dải phẳng',290,665,41,W)
        d.tag('Dải lòng máng',758,665,39,A,dr)
        for mid,h in ((290,0),(758,dr)):
            half=160-37*h
            # Kẻ vạch dọc nối hai đầu để đọc chiều cao từng thớ khi nhìn ngang.
            for j in range(24):
                def edge(f,z):
                    return (mid+half*f+32*z,855+76*z-80*h*f*f)
                f=-1+j/12
                d.poly([edge(f,0),edge(f+1/12,0),edge(f+1/12,1),edge(f,1)],('8AAD9B' if j%5 else '71998C'))
                d.l(*edge(f,1),*edge(f+1/12,1),W,5)
        with vector_layer(d.img) as v:
            xsec(v, 290, 1080, 0, s=1.6, dots=dl)
            xsec(v, 748, 1080, 61 * dr, s=1.6, dots=max(dr, .001), heat=heat)
            if dr > 0:
                v.line('7FD6B0', 3, (930, 1080), (970, 1080), a=dr)
                v.line('7FD6B0', 3, (930, 1080 - 87 * dr), (970, 1080 - 87 * dr), a=dr)
                v.line('7FD6B0', 3, (950, 1080), (950, 1080 - 87 * dr), a=dr)
            for x in (290, 790):
                v.line('FFFFFF', 2, (x - 200, 1180), (x + 200, 1180), a=.15)
        d.tag('Cùng độ cao',290,1254,36,C,dl)
        d.tag('Khác độ cao',748,1254,36,A,dr)
        if heat:
            d.tag('Kéo',623,1350,34,RED,heat)
            d.tag('Nén',849,1350,34,BLUE,heat)
            d.arrow(588,1350,538,1350,RED,6,heat)
            d.arrow(661,1350,711,1350,RED,6,heat)
            d.arrow(758,1350,807,1350,BLUE,6,heat)
            d.arrow(939,1350,890,1350,BLUE,6,heat)
        return

    if k == 6:
        t_rule = T(d, 'Giờ mình đổi luật', .02)
        t_press = T(d, 'lấy ngón tay ép hai mép', .14)
        t_fold = T(d, 'đã dễ gập xuống', .5)
        t_hinge = T(d, 'mọc thêm bản lề', .85)
        L = REACH
        press = sm(t, t_press, t_press + .7)
        ang = .5 * sm(t, t_fold, t_fold + 1.0)
        sf = 120
        pts = strip_pts(L, 3, fold=(sf, ang)) if ang > .001 else strip_pts(L, 3)
        fx = EDGE + sf
        with vector_layer(d.img) as v:
            table(v)
            cup(v)
            strip(v, pts, curve=1, flat_zone=(fx - 26 * press, fx + 26 * press) if press > 0 else None)
            finger(v, HAND - 10, Y0 - 4)
            if press > 0:
                finger(v, fx, Y0 - 6 - 30 * (1 - press), a=press * (1 - sm(t, t_fold - .3, t_fold)))
            inset(v)
            xsec(v, 540, 1330, 20 * (1 - press), s=.9)
        d.dot(fx, Y0, 40, A, press * .9, 5)
        d.tag('Gập dọc', fx + 170, Y0 - 120, 44, A, sm(t, t_fold + .6, t_fold + 1.2))
        return

    if k == 7:
        t_slot = T(d, 'làm một cái khe dẹt', .05)
        t_in = T(d, 'Đưa giấy qua khe', .2)
        t_steel = T(d, 'Lá thép đàn hồi', .58)
        t_out = T(d, 'Ra khỏi cuộn', .8)
        roll = sm(t, t_in, t_steel)
        out = sm(t, t_out, t_out + 1.4)
        cx, cy, s = 420, 900, 2.0
        mouth = (cx + 100 * s, cy + 90 * s)
        with vector_layer(d.img) as v:
            tape_case(v, cx, cy, s, spin=-roll * 9 + out * 5, coil=.25 + .65 * roll - .25 * out, slot=sm(t, t_slot, t_slot + .5) > .5)
            L = mix(380, 120, roll) + 220 * out
            pts = [(mouth[0], mouth[1]), (mouth[0] + L, mouth[1])]
            strip(v, pts, curve=1 if (roll < .05 or out > 0) else 0, ticks=1)
            inset(v)
            state = 36 * (1 - sm(t, t_in + .3, t_in + 1.0)) + 20 * out
            xsec(v, 540, 1330, state, s=.9)
        f = sm(t, t_slot, t_slot + .5) * (1 - sm(t, t_in + 1.0, t_in + 1.6))
        if f > 0:
            d.dot(mouth[0], mouth[1], 34, A, f, 5)
        d.tag('Khe ép phẳng',761,943,35,A,f)
        d.tag('Nhìn ngang qua lá thước',540,1162,32,C)
        return

    # k == 8 — thước thật
    t_look = T(d, 'nhìn dọc thân', .15)
    t_in = T(d, 'Khi thu vào', .35)
    t_spring = T(d, 'Lò xo trong hộp', .55)
    t_key = T(d, 'Còn bí quyết', .72)
    go = sm(t, .2, 2.4)
    back = sm(t, t_in + .3, t_spring + 1.6)
    L = REACH * go * (1 - back * .75)
    pts = strip_pts(L, 1.5 * go, x0=EDGE - 60)
    with vector_layer(d.img) as v:
        table(v)
        cup(v)
        strip(v, pts, curve=1, col=STEELT, w=10)
        tape_case(v, EDGE - 150, Y0 - 81, .9, spin=-back * 10 + 9*go, coil=.77 - .52*go + .5 * back,slot=True)
        inset(v)
        xsec(v, 540, 1330, 20 * (1 - .9 * sm(t, t_in, t_in + .6) * (1 - sm(t, t_spring, t_spring + .6))), s=.9, col=STEELT,
             glow=sm(t, t_key + .6, t_key + 1.4))
    hit = sm(t, 2.0, 2.4) * (1 - sm(t, t_in, t_in + .4))
    if hit > 0:
        d.glow(CUPX - 58, Y0 - 10, 120, 120, A, .55 * hit)
    g = sm(t, t_look, t_look + .6) * (1 - sm(t, t_in, t_in + .5))
    if g > 0:
        d.arrow(560, 1240, 640, 1290, A, 6, g)
        d.arrow(520, 1240, 440, 1290, A, 6, g)

