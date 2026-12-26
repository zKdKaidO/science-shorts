"""Bút bấm cam quay. Bút dọc, ngòi hướng xuống. Mặt trong vỏ trải phẳng bên phải."""
from math import *
from core.minh_hoa import sm, mix, along, W, A, C
from core.visual import vector_layer

THEME = ('B48CFF', '120F26')
INK = 'FFD470'
ACCENTS = {1: ['một lệnh khác nhau'], 2: ['vừa giữ nút'], 3: ['rãnh dài'], 4: ['đụng bậc'],
           5: ['trượt ngang'], 6: ['bậc ngắn'], 7: ['rút hẳn vào trong'], 8: ['dấu vết']}

GOLD = 'FFE27A/F4B731/9C6A0E'
STEEL = '4E5B70'
SLOT = '0E0C1C'
INKC = '3D7BFF'
ORANGE = 'FFB36B/F2812F/A84D12'

# ---------------------------------------------------------------- mặt trải phẳng
X0, AA = 470, 150
YL, YS = 760, 900          # đỉnh rãnh dài, đỉnh bậc ngắn
TOP, FREE = 690, 1075      # mép trên dải, vị trí vấu khi đã qua đầu vách
R = 17                      # bán kính vấu
H = 26                      # độ cao răng nút


def slot_x(j):
    return X0 + j * AA


def slot_top(j):
    return YL if j % 2 == 0 else YS


def wall_bottom(x, j):
    # Vách nằm giữa khe j và j+1, đáy dốc lên về bên phải.
    return mix(1040, 990, (x - slot_x(j) - 20) / (AA - 40))


def cycle_path(j):
    """Đường đi của vấu trong một lần bấm và nhả, bắt đầu ở đỉnh khe j."""
    x = slot_x(j)
    mid = x + AA / 2
    press = [(x, slot_top(j) + R), (x, 1062), (mid, FREE)]
    release = [(mid, FREE), (mid, wall_bottom(mid, j) + R), (x + AA, 990 + R), (x + AA, slot_top(j + 1) + R)]
    return press, release


def lug_at(j, p, r):
    """p: tiến độ bấm 0..1, r: tiến độ nhả 0..1."""
    press, release = cycle_path(j)
    if r <= 0:
        # Đoạn đi xuống trong khe dài hơn đoạn trượt ngang.
        if p < .8:
            return along(press[:2], p / .8)
        return along(press[1:], (p - .8) / .2)
    return along(release, r)


def tip_out(ly):
    return max(0., (ly - (YL + R)) * .33)


def band(v, shift=0., a=1, lo=430, hi=1010, steps=(0, 1, 2, 3, 4, 5)):
    """Vẽ mặt trong vỏ: dải thép có khe. shift dịch cả mặt theo chiều ngang."""
    v.shape('2A3448', (lo, TOP - 12), (hi, TOP - 12), (hi, 1130), (lo, 1130), a=.35 * a)
    for j in range(-2, 7):
        x = slot_x(j) - shift
        if j not in steps:
            continue
        # vách
        x1, x2 = x + 20, x + AA - 20
        pts = [(x1, TOP), (x2, TOP), (x2, 990), (x1, 1040)]
        pts = [(min(hi, max(lo, px)), py) for px, py in pts]
        if pts[1][0] - pts[0][0] > 2:
            v.shape('8C9AB0/5E6B82/3A4458', *pts, a=a)
            v.line('D7E2F0', 3, pts[3], pts[2], a=.7 * a)
        # mái của khe
        if lo < x < hi:
            v.shape('8C9AB0/5E6B82/3A4458', (x - 21, TOP), (x + 21, TOP), (x + 21, slot_top(j)), (x - 21, slot_top(j)), a=a)
            v.line('D7E2F0', 3, (x - 20, slot_top(j)), (x + 20, slot_top(j)), a=.5 * a)


def lug(v, x, y, a=1, s=1.):
    v.oval('000000', x + 3, y + 5, R * s * 1.1, a=.3 * a, k=3)
    v.shape(GOLD, (x - R * s, y - R * s), (x + R * s, y - R * s), (x + R * s, y + R * s), (x - R * s, y + R * s), a=a)
    v.line('FFF6CC', 3, (x - R * s + 4, y - R * s + 4), (x + R * s - 4, y - R * s + 4), a=.8 * a)


def teeth(v, c, a=1, lo=430, hi=1010, shift=0.):
    """Dải răng của nút: mép dưới răng cưa, chỗ lõm ở giữa hai khe."""
    base = X0 + AA / 2 - shift

    def prof(x):
        f = ((x - base) / AA) % 1
        return c + H * (1 - f)

    edge = [(lo, prof(lo))]
    k = floor((lo - base) / AA) + 1
    while base + k * AA < hi:
        b = base + k * AA
        edge += [(b - .5, c), (b, c + H)]
        k += 1
    edge.append((hi, prof(hi)))
    top = max(TOP - 70, c - 150)
    v.shape(ORANGE, (lo, top), *edge, (hi, top), a=.42 * a)
    v.line('FFD9B0', 4, *edge, a=.9 * a)


# ---------------------------------------------------------------- bút nhìn ngang
def pen(v, x, y, s=1., e=0., press=0., ring=0., lug_ang=0., spring=0., cut=0., dot=None,
        clip=0., refill=1., refill_in=1., thumb=0., closed=0., lug_a=1.):
    """x, y: tâm thân bút. e: độ thò ngòi (px). press: nút lún (px)."""
    with v.group(x, y, s=s):
        L = 760
        top, bot = -L / 2, L / 2
        # ruột
        if refill > 0:
            ry = (1 - refill_in) * -520
            tip = bot + e - 40
            rt = top + 120 + e + ry
            v.shape('C9D3DE/8C98A6', (-11, rt), (11, rt), (11, tip - 40 + ry * 0), (-11, tip - 40), a=refill)
            v.shape(INKC, (-6, rt + 30), (6, rt + 30), (6, tip - 120), (-6, tip - 120), a=.85 * refill)
            v.shape('E7EDF3/9AA6B4', (-11, tip - 40), (11, tip - 40), (3, tip), (-3, tip), a=refill)
            v.oval('20232A', 0, tip + 2, 4, a=refill)
            # vai ruột
            v.shape('DDE5EE', (-17, tip - 150), (17, tip - 150), (17, tip - 138), (-17, tip - 138), a=refill)
        # lò xo
        if spring > 0:
            sh = tip - 150 if refill > 0 else bot - 150
            neck = bot - 90
            n = 9
            pts = []
            for j in range(n * 8 + 1):
                f = j / (n * 8)
                yy = mix(sh + 12, neck, f)
                pts.append((22 * sin(f * n * tau), yy))
            v.line('E8EEF5', 4, *pts, a=spring)
            v.line('7D8898', 2, *[(px + 1, py + 2) for px, py in pts], a=.6 * spring)
        # vòng xoay và vấu
        if ring > 0:
            ry0 = top + 120 + e - 34
            v.shape('C6CFDA/7E8A9A/4A5463', (-26, ry0 - 36), (26, ry0 - 36), (26, ry0 + 30), (-26, ry0 + 30), a=ring)
            for j in range(5):
                v.line('2F3846', 2, (-26 + 13 * j, ry0 - 36), (-26 + 13 * j, ry0 + 30), a=.25 * ring)
            lx = 26 * sin(lug_ang)
            front = cos(lug_ang)
            v.shape(GOLD, (lx - 9, ry0 - 12), (lx + 9 + 10 * (lx > 0), ry0 - 12), (lx + 9 + 10 * (lx > 0), ry0 + 8), (lx - 9, ry0 + 8),
                    a=lug_a * ring * (.35 + .65 * (front > 0)))
            if dot is not None:
                dx = 20 * sin(dot)
                v.oval('FFFFFF', dx, ry0 + 14, 6, a=ring * (.25 + .75 * (cos(dot) > 0)))
        # nút bấm
        by = top - 60 + press
        v.shape('FFB36B/F2812F/A84D12', (-20, by - 70), (20, by - 70), (20, by + 60), (-20, by + 60))
        v.oval('FFD9B0', 0, by - 70, 20, 8)
        # vỏ trong suốt
        half = 44
        left = [(-half - cut * 0, top), (-half, bot - 70), (-12, bot)]
        v.shape('DDEBFF', (-half, top), (half, top), (half, bot - 70), (12, bot), (-12, bot), (-half, bot - 70),
                a=.10 + .25 * closed)
        v.line('F1F7FF', 4, (-half, top), (-half, bot - 70), (-12, bot), a=.65)
        v.line('F1F7FF', 4, (half, top), (half, bot - 70), (12, bot), a=.65 * (1 - cut))
        v.line('FFFFFF', 7, (-half + 10, top + 20), (-half + 10, bot - 100), a=.18)
        v.shape('BFD3F0', (-half - 6, top - 10), (half + 6, top - 10), (half + 6, top + 16), (-half - 6, top + 16), a=.8)
        if clip > 0:
            v.shape('DDE5EE/8C98A6', (half, top + 10), (half + 18, top + 10), (half + 18, top + 300), (half + 6, top + 320), (half, top + 300), a=clip)
        if thumb > 0:
            v.oval('F2B8A0/D98C75', 0, by - 70 - 42, 48, 40, a=thumb)
            v.oval('FFE3D6', -10, by - 70 - 58, 22, 12, a=.6 * thumb)


def shirt(v, x, y, a=1):
    v.shape('F5F6F8/D9DDE3', (x - 230, y - 300), (x + 230, y - 300), (x + 230, y + 400), (x - 230, y + 400), a=a)
    v.line('C9CFD8', 3, (x - 140, y - 40), (x + 140, y - 40), a=a)


def pocket(v, x, y, a=1, ink=0.):
    v.shape('FFFFFF/E3E7EC', (x - 140, y - 40), (x + 140, y - 40), (x + 140, y + 300), (x, y + 340), (x - 140, y + 300), a=a)
    v.line('B9C0CA', 3, (x - 140, y - 40), (x + 140, y - 40), a=a)
    for j in range(8):
        v.line('B9C0CA', 2, (x - 130 + j * 37, y - 30), (x - 130 + j * 37 + 18, y - 30), a=.6 * a)
    if ink > 0:
        v.line(INKC, 7, (x - 20, y + 20), (x - 22, y + 20 + 120 * ink), a=.8 * a)


def T(d, phrase, frac):
    v = d.when(phrase)
    return v if v is not None else frac * d.end


def press_curve(t, t0, dur=.9):
    """0→1→0 bấm rồi nhả."""
    return sm(t, t0, t0 + dur * .45) * (1 - sm(t, t0 + dur * .55, t0 + dur))


# ---------------------------------------------------------------- vẽ
def draw(d):
    k, t, u = d.k, d.t, d.u
    PX, PY = 540, 1040

    if k == 1:
        t_write = T(d, 'Viết được tên mình', .2)
        t_pocket = T(d, 'Giờ bỏ túi', .33)
        t_want = T(d, 'ấn một cái cho ngòi thò ra', .6)
        t_q = T(d, 'Làm sao cùng một nút', .82)
        ins = sm(t, 0, 1.4)
        push = sm(t, 1.3, 2.2)
        e = 46 * push
        wx = 30 * sm(t, t_write, t_write + 1.6)
        go = sm(t, t_pocket, t_pocket + 1.2)
        x = mix(400 + wx, 720, go)
        y = mix(PY - 40, 960, go)
        split = sm(t, t_want, t_want + .8)
        sa = sm(t, t_pocket - .6, t_pocket) * (1 - split)
        with vector_layer(d.img) as v:
            shirt(v, 760, 1060, sa)
            # giấy và nét viết
            pa = 1 - sm(t, t_pocket, t_pocket + .6)
            if pa > 0:
                v.shape('F6F1E6', (150, 1418), (620, 1418), (620, 1500), (150, 1500), a=pa)
                w = sm(t, t_write - .3, t_write + 1.6)
                if w > 0:
                    pts = [(230 + 160 * f, 1450 + 12 * sin(f * 22)) for f in [j / 40 * w for j in range(41)]]
                    v.line(INKC, 6, *pts, a=pa)
            if split <= 0:
                pen(v, x, y, .9, e=e, refill_in=ins, thumb=1 - sm(t, 2.4, 3.0))
                pocket(v, 760, 1060, sa, ink=sm(t, t_pocket + 1.0, t_pocket + 2.0))
            else:
                p1 = press_curve(t, t_want + .4, .7)
                pen(v, mix(x, 330, split), mix(y, PY, split), .85, e=46, press=26 * p1)
                pen(v, mix(x, 750, split), mix(y, PY, split), .85, e=0, press=26 * press_curve(t, t_want + 1.6, .7), clip=1)
        if split > 0:
            q = sm(t, t_q, t_q + .6)
            d.tag('?', 540, PY - 120, 110, A, q)
        return

    if k == 2:
        t_sp = T(d, 'Mình lồng một chiếc lò xo', .12)
        t_press = T(d, 'Bấm xuống, ruột đi tới', .45)
        t_rel = T(d, 'Nhả tay', .6)
        t_hold = T(d, 'vừa giữ nút vừa viết', .86)
        sp = sm(t, t_sp, t_sp + 1.0)
        p = sm(t, t_press, t_press + .7) * (1 - sm(t, t_rel, t_rel + .5))
        hold = sm(t, t_hold - .2, t_hold + .6)
        e = 46 * max(p, hold)
        with vector_layer(d.img) as v:
            pen(v, 540, 1100, 1.0, e=e, press=0, spring=sp, thumb=max(p, hold))
            v.shape('F6F1E6', (380, 1528), (760, 1528), (760, 1584), (380, 1584), a=hold)
            if hold > 0:
                v.line(INKC, 6, (540, 1532), (540 + 120 * sm(t, t_hold + .5, d.end), 1534 + 6 * sin(t * 8)), a=hold)
        if sp > 0:
            # vai ruột và cổ vỏ: hai chỗ tựa của lò xo
            tip = 1100 + (380 + e - 40)
            d.dot(540 - 30, tip - 144, 16, A, sp * (1 - sm(t, t_press - .4, t_press)), 4)
            d.dot(540 - 30, 1100 + (380 - 90), 16, A, sp * (1 - sm(t, t_press - .4, t_press)), 4)
        return

    if k == 3:
        t_ring = T(d, 'Ngay sau đuôi ruột bút', .35)
        t_lug = T(d, 'Bên hông vòng nhô ra', .55)
        t_cut = T(d, 'Mình bổ dọc thân bút', .75)
        ring = sm(t, t_ring, t_ring + .8)
        lugv = sm(t, t_lug, t_lug + .5)
        cut = sm(t, t_cut, t_cut + 1.2)
        px = mix(540, 250, cut)
        with vector_layer(d.img) as v:
            if cut > 0:
                band(v, a=cut, steps=(0, 2, 4), lo=mix(px, 430, cut))
                lug(v, slot_x(0) + AA, YL + R, a=0)
            ps = mix(1.05, .85, cut)
            pen(v, px, PY, ps, e=0, ring=ring, lug_ang=pi / 2, lug_a=lugv,
                spring=1, cut=cut, thumb=1 - sm(t, 1.5, 2.4))
            if cut > .5:
                lug(v, slot_x(2), YL + R, a=sm(cut, .5, 1))
        if lugv > 0 and cut < .5:
            d.dot(px + 30 * ps + 6, PY + ps * (-380 + 120 - 36), 32, A, lugv * (1 - cut * 2), 5)
        if ring > 0 and cut < .5:
            d.dot(px, PY + ps * (-380 + 120 - 36), 52, W, .6 * ring * (1 - sm(t, t_lug, t_lug + .4)), 3)
        if cut > .8:
            d.tag('Rãnh dài', slot_x(2) + 120, 820, 40, A, sm(cut, .8, 1))
        return

    # Từ khung 04: bút bên trái, mặt trải phẳng bên phải.
    if k == 4:
        t_rel = T(d, 'Khi nhả nút', .02)
        t_step = T(d, 'Mình làm thêm một cái bậc', .3)
        t_down = T(d, 'bấm xuống hết cỡ', .45)
        t_turn = T(d, 'dùng tay xoay vòng', .55)
        t_let = T(d, 'Buông ra xem', .68)
        step = sm(t, t_step, t_step + .9)
        # vấu: lùi lên đỉnh rãnh dài, rồi bấm xuống, xoay tay, buông vào bậc
        y0 = mix(YS + R, YL + R, sm(t, .2, 1.6))
        dn = sm(t, t_down, t_down + .9)
        lx = slot_x(2) + (AA / 2) * sm(t, t_turn, t_turn + .9)
        ly = mix(y0, FREE, dn)
        rel = sm(t, t_let, t_let + 1.2)
        if rel > 0:
            _, release = cycle_path(2)
            lx, ly = along(release, rel)
        sh = AA * 2 - 150      # khung 04 nhìn quanh khe 2 và 3
        with vector_layer(d.img) as v:
            band(v, shift=0, steps=(0, 2, 4) if step <= 0 else (0, 1, 2, 3, 4))
            if 0 < step < 1:
                x = slot_x(3)
                v.shape('FFE27A', (x - 21, slot_top(3)), (x + 21, slot_top(3)), (x + 21, 1000), (x - 21, 1000), a=.5 * (1 - step))
            lug(v, lx, ly)
            pen(v, 250, PY, .8, e=tip_out(ly), ring=1, lug_ang=pi / 2 + (lx - slot_x(2)) / AA * pi / 2, spring=1, cut=1,
                thumb=dn * (1 - rel))
        lab = sm(t, t_let + 1.2, t_let + 1.8)
        d.tag('Rãnh dài', slot_x(2) - 30, 645, 38, W, step)
        d.tag('Bậc ngắn', slot_x(3), 1180, 38, A, step)
        if t_turn < t < t_let + .3:
            d.arrow(slot_x(2) - 40, 1150, slot_x(2) + 90, 1150, A, 8, sm(t, t_turn, t_turn + .4))
        if lab > 0:
            d.glow(lx, ly, 90, 90, A, .5 * lab)
        return

    if k == 5:
        t_teeth = T(d, 'Mình gắn mặt răng nghiêng', .25)
        t_guide = T(d, 'Nút có gờ giữ', .55)
        t_ring = T(d, 'Còn cái vòng', .7)
        tv = sm(t, t_teeth, t_teeth + 1.0)
        lx, ly = slot_x(2), YL + R
        c = mix(560, ly - R - H / 2, tv)
        g = sm(t, t_guide, t_guide + .6)
        with vector_layer(d.img) as v:
            band(v, steps=(0, 1, 2, 3, 4))
            teeth(v, c, a=tv)
            lug(v, lx, ly)
            for sx in (-1, 1):
                gx = lx + sx * 225
                v.shape('F4F7F3/B9C4D2', (gx - 9, 600), (gx + 9, 600), (gx + 9, c - 20), (gx - 9, c - 20), a=.9 * g)
            pen(v, 210, PY, .72, e=0, ring=1, lug_ang=pi / 2, spring=1, cut=1)
        if g > 0:
            d.arrow(lx - 60, 590, lx - 60, 700, 'FF816C', 10, g)
            d.tag('Nút', lx - 130, 620, 38, 'FF816C', g)
        r = sm(t, t_ring, t_ring + .8)
        if r > 0:
            d.arrow(lx - 20, 1150, lx + 160, 1150, A, 10, r)
            d.glow(lx + 12, ly - R, 120, 80, A, .45 * r)
        return

    if k == 6:
        t_slow = T(d, 'Bấm chậm nhé', .02)
        t_deep = T(d, 'Ấn sâu thêm', .3)
        t_click = T(d, 'Tách', .42)
        t_let = T(d, 'Buông ngón tay', .62)
        p = mix(.0, .78, sm(t, t_slow + .4, t_deep)) + .22 * sm(t, t_deep + .3, t_click)
        r = sm(t, t_let, t_let + 1.6)
        lx, ly = lug_at(2, p, r)
        free = lx - slot_x(2)
        c = ly - R - (H / 2 if free < 2 else H * (1 - min(1, free / (AA / 2))) * .5 + 0)
        with vector_layer(d.img) as v:
            band(v, steps=(0, 1, 2, 3, 4))
            teeth(v, c)
            lug(v, lx, ly)
            pen(v, 210, PY, .72, e=tip_out(ly), ring=1, lug_ang=pi / 2 + free / AA * pi / 2, spring=1, cut=1,
                thumb=p * (1 - r))
        d.dot(lx, ly, 34, A, .9, 5)
        f = sm(t, t_click - .05, t_click + .1) * (1 - sm(t, t_click + .3, t_click + .9))
        if f > 0:
            d.glow(lx, ly, 150, 150, 'FFFFFF', .6 * f)
        lab = sm(t, t_let + 1.6, t_let + 2.2)
        d.tag('Giữ ngòi', slot_x(3), 1210, 46, A, lab)
        return

    if k == 7:
        t_go = T(d, 'Giờ vẫn ngón tay ấy', .05)
        t_leave = T(d, 'Vấu rời bậc', .3)
        t_mouth = T(d, 'miệng rãnh dài', .6)
        t_back = T(d, 'Lò xo tha hồ đẩy', .75)
        shift = AA * sm(t, 0, 1.2)
        p = sm(t, t_go + .3, t_leave + 1.2)
        r = mix(0, .7, sm(t, t_leave + 1.4, t_mouth + .3)) + .3 * sm(t, t_back, t_back + 1.4)
        lx, ly = lug_at(3, p, r)
        free = lx - slot_x(3)
        c = ly - R - H / 2
        with vector_layer(d.img) as v:
            with v.group(-shift, 0):
                band(v, steps=(1, 2, 3, 4, 5), lo=430 + shift, hi=1010 + shift)
                teeth(v, c, lo=430 + shift, hi=1010 + shift)
                lug(v, lx, ly)
            pen(v, 210, PY, .72, e=tip_out(ly), ring=1, lug_ang=pi + free / AA * pi / 2, spring=1, cut=1, thumb=p * (1 - r))
        d.dot(lx - shift, ly, 34, A, .9, 5)
        lab = sm(t, t_back + 1.2, t_back + 1.8)
        d.tag('Thu ngòi', slot_x(4) - shift, 640, 46, A, lab)
        if lab > 0:
            d.arrow(slot_x(3) - shift - 40, 1190, slot_x(4) - shift + 20, 1190, A, 8, lab)
        return

    # k == 8
    t_dot = T(d, 'Mình đánh dấu một chấm', .02)
    t_w = T(d, 'Bấm để viết', .25)
    t_c = T(d, 'Bấm để cài lên áo', .45)
    t_same = T(d, 'Cái nút trên đầu', .65)
    dotv = sm(t, t_dot + .5, t_dot + 1.2)
    closed = sm(t, t_dot + 1.6, t_dot + 2.4)
    p1 = press_curve(t, t_w + .2, .8)
    p2 = press_curve(t, t_c + .2, .8)
    out = sm(t, t_w + .4, t_w + .8) * (1 - sm(t, t_c + .4, t_c + .8))
    step = sm(t, t_w + .2, t_w + .7) + sm(t, t_c + .2, t_c + .7)
    go = sm(t, t_c + .9, t_c + 2.0)
    x = mix(470, 700, go)
    y = mix(PY, 1030, go)
    press = 26 * max(p1, p2)
    with vector_layer(d.img) as v:
        shirt(v, 760, 1060, 1)
        if out > 0 and go < .5:
            v.shape('F6F1E6', (150, 1418), (560, 1418), (560, 1500), (150, 1500), a=out)
            v.line(INKC, 6, *[(220 + 160 * f, 1450 + 12 * sin(f * 22)) for f in [j / 40 * sm(t, t_w + .8, t_c) for j in range(41)]], a=out)
        pen(v, x, y, .85, e=46 * out, press=press, ring=1, lug_ang=pi / 2 + step * pi / 2, dot=-.6 + step * pi / 2 * dotv,
            clip=1, closed=closed)
        pocket(v, 760, 1060, 1)
    if dotv > 0:
        ry = y + .85 * (-380 + 120 + 46 * out - 34 + 14)
        d.dot(x + .85 * 20 * sin(-.6 + step * pi / 2), ry, 26, A, dotv * (1 - sm(t, t_same, t_same + .6)) * .9, 4)
    s = sm(t, t_same, t_same + .6)
    if s > 0:
        yb = y + .85 * (-380 - 60 - 70)
        for j in range(8):
            d.l(x - 120 + j * 32, yb, x - 104 + j * 32, yb, A, 4, s)
