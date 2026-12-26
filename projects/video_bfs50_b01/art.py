"""Khóa kéo răng rời. Trục khóa dọc màn hình, y xuống, đầu trượt kéo lên để đóng."""
from math import *
from core.minh_hoa import sm, mix, W, A, C
from core.visual import vector_layer

THEME = ('F4B860', '101B2C')
INK = 'FFD470'
ACCENTS = {1: ['từ dưới lên'], 2: ['Tuột hết'], 3: ['cái vai nhỏ'], 4: ['mở rộng'],
           5: ['chữ y'], 6: ['tách từng cặp'], 7: ['cản luôn'], 8: ['từng chiếc một']}
SFX = []

RED, RED_T = 'C7363F', 'FF8A8E/E5484D/9C1E27'
BLU, BLU_T = '2E66B8', '9CC8FF/4C8DF0/1D4F9E'
STEEL = 'E9EEF3/9AA6B4/4D5866'
P = 46          # bước răng
L = 70          # chiều dài răng
BASE = 40       # đế răng đỏ ở x = -BASE khi đóng


def T(d, phrase, frac):
    v = d.when(phrase)
    return v if v is not None else frac * d.end


# ---------------------------------------------------------------- hình học
def sep_slider(ys, H=190, s_in=52, k=.42):
    def s(y):
        top, bot = ys - H / 2, ys + H / 2
        if y >= bot:
            return 0.
        if y >= top:
            return s_in * (bot - y) / H
        return s_in + k * (top - y)
    return s


def sep_bend(y_apex, k=.5, c=70.):
    def s(y):
        z = (y_apex - y) / c
        return k * c * (log1p(exp(z)) if z < 30 else z)
    return s


def slope(s, y):
    return (s(y - 1.5) - s(y + 1.5)) / 3.


def tooth(v, x, y, ang, color, flip=False, a=1, mark=False, nub=True):
    """Răng nhìn từ trên: đế ở x, đầu tròn hướng vào giữa."""
    with v.group(x, y, r=ang, s=-1 if flip else 1, sy=1):
        w = P * .52
        v.oval('000000', L * .52, 7, L * .55, w * .62, a=.22 * a, k=3)
        v.shape(color, (0, -w * .40), (L * .52, -w * .40), (L * .70, -w * .52), (L * .98, -w * .40),
                (L * 1.02, 0), (L * .98, w * .40), (L * .70, w * .52), (L * .52, w * .40), (0, w * .40), a=a)
        v.line('FFFFFF', 3, (6, -w * .30), (L * .60, -w * .30), a=.45 * a)
        if nub:
            v.oval('FFFFFF', L * .80, 0, 7, 6, a=.35 * a)
        if mark:
            v.oval('FFFFFF', L * .42, 0, 9.5, a=a)


def tape(v, side, s, y0, y1, color, a=1, width=230, collar=False):
    ys = [mix(y0, y1, j / 40) for j in range(41)]
    inner = [(side * (BASE + s(y)), y) for y in ys]
    outer = [(side * (BASE + s(y) + width), y) for y in reversed(ys)]
    if collar:
        x0 = BASE + s(y0)
        inner[0] = (side * x0, y0 + 40)
        outer = outer[:-1] + [(side * (x0 + width), y0 + 60), (side * (x0 + 120), y0)]
    v.shape(color, *(inner + outer), a=a)
    for j in range(1, 13):
        xs = [(side * (BASE + s(y) + j * width / 13), y) for y in ys[::4]]
        v.line('000000', 2, *xs, a=.08 * a)
    v.line('FFFFFF', 3, *[(side * (BASE + s(y) + 18), y) for y in ys], a=.14 * a)


def zipper(v, s, y0, y1, offset=0., blue_shift=.5, mark=None, a=1, ta=1, tape_a=1, width=230, collar=False):
    tape(v, -1, s, y0, y1, RED, tape_a, width, collar)
    tape(v, 1, s, y0, y1, BLU, tape_a, width, collar)
    i0 = int(floor((y0 - offset) / P)) - 1
    for i in range(i0, i0 + int((y1 - y0) / P) + 3):
        for side, shift, col in ((-1, 0., RED_T), (1, blue_shift, BLU_T)):
            y = offset + (i + shift) * P
            if not y0 - 6 <= y <= y1 + 6:
                continue
            g = slope(s, y)
            x = side * (BASE + s(y))
            ang = atan(g) if side < 0 else -atan(g)
            tooth(v, x, y, ang, col, flip=side > 0, a=ta * a, mark=(side < 0 and mark == i))


def mark_xy(s, offset, i):
    y = offset + i * P
    g = slope(s, y)
    ang = atan(g)
    x = -(BASE + s(y))
    return x + cos(ang) * L * .42, y + sin(ang) * L * .42


def slider(v, ys, H=190, a=1, lid=1, wedge=1, walls=1, s=None, tab=0., glow=0.):
    top, bot = ys - H / 2, ys + H / 2
    s = s or sep_slider(ys, H)
    if walls > 0:
        for side in (-1, 1):
            pts = [(side * (BASE + s(y) + 6), y) for y in (top + j * H / 10 for j in range(11))]
            out = [(side * (BASE + s(y) + 46), y) for y in reversed([top + j * H / 10 for j in range(11)])]
            v.shape(STEEL, *(pts + out), a=walls * a)
            v.line('FFFFFF', 3, *pts, a=.55 * walls * a)
    if wedge > .03:
        wt = 34 * wedge
        v.shape(STEEL, (-wt, top - 6), (wt, top - 6), (0, top + .42 * H * wedge), a=a)
        v.line('FFFFFF', 3, (-wt + 4, top - 3), (0, top + .40 * H * wedge), a=.5 * a)
    if glow > 0:
        for side in (-1, 1):
            v.line('7FE3FF', 9, *[(side * (BASE + s(y) - 6), y) for y in (top + j * H / 10 for j in range(11))], a=.55 * glow)
    if lid > 0:
        w0, w1 = BASE + s(top) + 52, BASE + 52
        v.shape('D9F1FF', (-w0, top - 10), (w0, top - 10), (w1, bot + 6), (-w1, bot + 6), a=.16 * lid * a)
        v.line('FFFFFF', 4, (-w0, top - 10), (w0, top - 10), (w1, bot + 6), (-w1, bot + 6), (-w0, top - 10), a=.55 * lid * a)
        v.line('FFFFFF', 6, (-w0 * .55, top + 10), (-w1 * .4, bot - 30), a=.25 * lid * a)
    if tab > 0:
        # Tai kéo nằm dọc xuống dưới. tab = cos góc dựng (1 nằm, nhỏ là đang dựng).
        h = 150 * tab
        v.oval(STEEL, 0, ys, 22, a=a)
        v.shape(STEEL, (-26, ys), (26, ys), (30, ys + h), (-30, ys + h), a=a)
        v.oval('1A2333', 0, ys + h * .72, 13, max(3, 18 * tab), a=a)
        v.line('FFFFFF', 3, (-20, ys + 4), (-24, ys + h - 6), a=.5 * a)


def clip(v, x, y, a=1, s=1.):
    with v.group(x, y, s=s):
        out = [(-88, -20), (82, -20), (100, -20, 100, 20, 82, 20), (-70, 20), (-86, 20, -86, -6, -70, -6),
               (60, -6), (72, -6, 72, 8, 60, 8), (-40, 8)]
        v.line('5D6876', 9, *out, a=a * .5)
        v.line('E4EAF0', 6, *out, a=a)


def jacket(v, gap, y0=640, y1=1480, a=1):
    for side, col in ((-1, RED), (1, BLU)):
        x = 540 + side * gap
        far = 540 + side * 470
        v.shape(col, (x, y0 + 40), (x + side * 120, y0), (far, y0 + 60), (far, y1), (x, y1), a=a)
        for j in range(1, 16):
            yy = mix(y0 + 70, y1, j / 16)
            v.line('000000', 2, (x, yy), (far, yy), a=.07 * a)
        v.line('FFFFFF', 3, (x + side * 20, y0 + 60), (x + side * 20, y1), a=.18 * a)
        v.line('000000', 10, (x + side * 120, y0), (far, y0 + 60), a=.25 * a)


# ---------------------------------------------------------------- cảnh nghiêng
def side_tooth(v, x, y, color, bump=1., recess=1., a=1, flip=False):
    """Mặt nghiêng của đầu răng: lồi trên, hõm dưới."""
    with v.group(x, y, s=-1 if flip else 1, sy=1):
        v.shape(color, (-150, -26), (62, -26), (84, -26, 84, 26, 62, 26), (-150, 26), a=a)
        bx = 50
        if bump > 0:
            r = 18 * bump
            v.shape(color, (bx - r, -24), (bx - r, -24 - r, bx + r, -24 - r, bx + r, -24), a=a)
            v.line('FFFFFF', 3, (bx - r * .8, -24 - r * .3), (bx, -24 - r * .95), a=.5 * a * bump)
        if recess > 0:
            r = 20 * recess
            v.shape('0C1422', (bx - r, 27), (bx - r, 27 - r, bx + r, 27 - r, bx + r, 27), a=a)
        v.line('FFFFFF', 3, (-140, -20), (56, -20), a=.4 * a)


def side_view(d, v, ys, tab_up, pin_in, teeth_a=1):
    X = 470
    n0 = int((ys - 420) // 44)
    for i in range(n0, n0 + 22):
        y = i * 44
        if y < 600:
            continue
        col = 'FF8A8E/E5484D/9C1E27' if i % 2 == 0 else '9CC8FF/4C8DF0/1D4F9E'
        v.shape(col, (X - 40, y - 15), (X + 40, y - 15), (X + 40, y + 15), (X - 40, y + 15), a=teeth_a)
        v.line('FFFFFF', 3, (X - 34, y - 10), (X + 30, y - 10), a=.35 * teeth_a)
    top, bot = ys - 110, ys + 110
    v.shape(STEEL, (X - 88, top), (X + 70, top), (X + 70, bot), (X - 60, bot), a=.42)
    v.line('FFFFFF', 4, (X - 88, top), (X + 70, top), (X + 70, bot), (X - 60, bot), (X - 88, top), a=.6)
    hx, hy = X + 96, ys - 70
    px = mix(X + 70, X - 4, pin_in)
    py = ys - 8     # khi khóa, ys = 954 nên py rơi đúng khe 946 giữa hai răng
    # Cần chốt nối với bản lề, đầu vàng thò vào khe giữa hai răng.
    v.line('8E9AA8', 18, (hx - 6, hy + 6), (px + 40, py), a=1)
    v.line('DCE4EC', 6, (hx - 8, hy + 2), (px + 40, py - 5), a=.8)
    v.shape('FFE08A/E8B13A/9A6A12', (px + 44, py - 12), (px + 4, py - 9), (px - 8, py), (px + 4, py + 9), (px + 44, py + 12))
    ang = mix(pi / 2, -.08, tab_up)   # pi/2 nằm dọc xuống, gần 0 là dựng ra ngoài
    with v.group(hx, hy, r=ang):
        v.shape(STEEL, (-4, -13), (196, -15), (226, -15, 226, 15, 196, 15), (-4, 13))
        v.line('FFFFFF', 3, (4, -8), (200, -10), a=.6)
        v.line('3B4655', 3, (8, 9), (200, 10), a=.6)
    v.oval('F2F6FA/9AA6B4/4D5866', hx, hy, 22, k=2)
    v.oval('3B4655', hx, hy, 7)
    return px, py


# ---------------------------------------------------------------- vẽ
def draw(d):
    k, t, u = d.k, d.t, d.u

    if k == 1:
        t_go = T(d, 'Gỡ hết', .45)
        t_up = T(d, 'kéo một cái từ dưới lên', .62)
        t_dn = T(d, 'Kéo ngược xuống', .82)
        gap = mix(70, 10, sm(t, 0, 1.0)) + 16 * sm(t, t_dn, t_dn + 1.2)
        with vector_layer(d.img) as v:
            jacket(v, gap)
            for i in range(5):
                y = 760 + i * 160
                come = sm(t, .5 + .55 * i, .85 + .55 * i)
                go = sm(t, t_go + .45 * i, t_go + .45 * i + .5)
                if come <= 0 or go >= 1:
                    continue
                clip(v, 540 + 600 * go, y - 140 * (1 - come) - 60 * sin(pi * go), come * (1 - go))
        z = sm(t, t_up, t_up + 1.6)
        if z > 0:
            d.arrow(470, 1440, 470, mix(1440, 700, z), A, 11, 1)
            d.glow(540, mix(1440, 700, z), 160, 160, A, .45 * z * (1 - sm(t, t_dn, t_dn + .5)))
        z2 = sm(t, t_dn, t_dn + 1.4)
        if z2 > 0:
            d.arrow(610, 700, 610, mix(700, 1440, z2), '77B6FF', 11, 1)
        return

    if k == 2:
        t_push = T(d, 'Đẩy hai mép vào', .14)
        t_hit = T(d, 'Cộp', .25)
        t_shift = T(d, 'Mình lùi hàng xanh xuống', .38)
        t_try = T(d, 'Thử lại nào', .58)
        t_pull = T(d, 'kéo ngang đi', .86)
        grow = sm(t, .2, 1.6)
        s0 = mix(64, 30, sm(t, t_push, t_hit))
        s0 = mix(s0, 0, sm(t, t_try, t_try + 1.0))
        s0 += 90 * sm(t, t_pull, t_pull + .9)
        shift = .5 * sm(t, t_shift, t_shift + 1.2)
        s = lambda y: s0
        with vector_layer(d.img) as v:
            with v.group(540, 1000, s=1.35):
                zipper(v, s, -300, 300, offset=-P * 3, blue_shift=shift, mark=3, ta=grow)
        f = sm(t, t_hit - .05, t_hit + .1) * (1 - sm(t, t_hit + .3, t_hit + .9))
        if f > 0:
            for j in range(-3, 4):
                d.glow(540, 1000 + j * P * 1.35 - 3 * P * 1.35 + 3 * P * 1.35, 90, 60, A, .55 * f)
        p = sm(t, t_pull, t_pull + .6)
        if p > 0:
            d.arrow(380, 1450, 220, 1450, A, 10, p)
            d.arrow(700, 1450, 860, 1450, A, 10, p)
        return

    if k == 3:
        t_bump = T(d, 'Mình thêm một đầu lồi', .12)
        t_rec = T(d, 'khoét một hõm', .25)
        t_in = T(d, 'Khi răng đỏ lọt vào', .40)
        t_lock = T(d, 'phần lồi ăn vào hõm', .55)
        t_pull = T(d, 'Thử banh hai dải', .72)
        t_shoulder = T(d, 'cái vai nhỏ ở đây', .9)
        bump = sm(t, t_bump, t_bump + .8)
        rec = sm(t, t_rec, t_rec + .8)
        come = sm(t, t_in, t_in + 1.2)
        close = sm(t, t_lock - .3, t_lock + .6)
        tug = sm(t, t_pull, t_pull + .4) * (.6 + .4 * sin(max(0, t - t_pull) * 7) ** 2)
        rx = -16 * tug
        bx = 600 + 120 * (1 - come) + 16 * tug
        with vector_layer(d.img) as v:
            v.shape(RED, (262 + rx, 780), (352 + rx, 780), (352 + rx, 1220), (262 + rx, 1220), a=.9)
            if come > 0:
                v.shape(BLU, (bx + 148, 780), (bx + 238, 780), (bx + 238, 1220), (bx + 148, 1220), a=.9 * come)
                for j, sgn in ((0, -1), (1, 1)):
                    y = 1000 + sgn * mix(130, 54, close)
                    side_tooth(v, bx, y, BLU_T, 1, 1, a=come, flip=True)
            side_tooth(v, 500 + rx, 1000, RED_T, bump, rec)
        if tug > 0:
            g = sm(t, t_pull, t_pull + .3)
            d.arrow(250, 1300, 130, 1300, 'FF816C', 10, g)
            d.arrow(830, 1300, 950, 1300, '77B6FF', 10, g)
        ring = sm(t, t_shoulder - .2, t_shoulder + .5)
        if ring > 0:
            d.dot(550 + rx - 16, 960, 32, A, ring, 5)
        return

    if k == 4:
        t_bend = T(d, 'uốn hai dải cho xòe', .22)
        t_gap = T(d, 'khoảng trống giữa hai răng mở rộng', .42)
        t_in = T(d, 'Đưa một răng vào đó', .6)
        t_mold = T(d, 'Mình cần một cái khuôn', .82)
        bend = sm(t, t_bend, t_bend + 1.4)
        apex = 40 - P * sm(t, t_in, t_in + 1.6)
        hard = lambda y: 0. if y > apex else 60.
        soft = sep_bend(apex, .55, 60.)
        s = lambda y: mix(hard(y), soft(y), bend) if bend < 1 else soft(y)
        with vector_layer(d.img) as v:
            with v.group(540, 1060, s=1.2):
                zipper(v, s, -380, 380, offset=-P * 8, mark=-1)
        g = sm(t, t_gap, t_gap + .5) * (1 - sm(t, t_in, t_in + .6))
        if g > 0:
            yy = 1060 + 1.2 * (apex - P * .75)
            d.dot(540 + 1.2 * 36, yy, 36, A, g, 5)
            d.dot(540 - 1.2 * 36, yy - 1.2 * P * .5, 36, A, g, 5)
        m = sm(t, t_mold, t_mold + .8)
        if m > 0:
            ya = 1060 + 1.2 * apex
            for side in (-1, 1):
                pts = [(540 + side * 1.2 * (BASE + soft(y) + 30), 1060 + 1.2 * y) for y in range(int(apex) - 240, int(apex) + 60, 6)]
                for j in range(0, len(pts) - 1, 2):
                    d.l(*pts[j], *pts[j + 1], A, 6, m)
            d.l(540 - 1.2 * (BASE + 30), ya + 72, 540 + 1.2 * (BASE + 30), ya + 72, A, 6, m)
        if t < t_bend:
            hg = sm(t, .3, 1.0)
            d.tag('⧗', 880, 700, 64, W, hg * (1 - sm(t, t_bend - .5, t_bend)))
        return

    if k == 5:
        t_wedge = T(d, 'Ở đầu rộng', .22)
        t_y = T(d, 'giống chữ y', .55)
        t_lid = T(d, 'Đậy nắp lên', .68)
        t_go = T(d, 'Giờ cầm cái khuôn ấy', .84)
        walls = sm(t, .3, 1.6)
        wedge = sm(t, t_wedge, t_wedge + 1.0)
        lid = sm(t, t_lid, t_lid + .7)
        ys = mix(180, -120, sm(t, t_go, d.end - .2))
        s = sep_slider(ys)
        with vector_layer(d.img) as v:
            with v.group(540, 1000, s=1.05):
                zipper(v, s, -415, 440, offset=-P * 8, mark=-1)
                slider(v, ys, walls=walls, wedge=wedge, lid=lid, glow=sm(t, t_y - .3, t_y + .4) * (1 - sm(t, t_go, t_go + .6)))
        lab = sm(t, t_y, t_y + .6)
        if lab > 0:
            y = 1000 + 1.05 * (ys + 95)
            d.tag('Đường dẫn chữ Y', 790, y + 110, 44, A, lab, 420)
            d.l(760, y + 80, 640, y - 20, A, 4, lab)
        return

    if k == 6:
        t0 = T(d, 'Bám theo cái răng đỏ', .02)
        t_out = T(d, 'Ra khỏi cửa hẹp', .55)
        t_rev = T(d, 'Mình đổi chiều kéo', .74)
        t_split = T(d, 'mũi nêm ở giữa', .86)
        ym = mix(-300, 95, sm(t, t0 + .3, t_out)) + 75 * sm(t, t_out, t_out + 1.2)
        ym -= 360 * sm(t, t_rev + .3, d.end - .3)
        s = sep_slider(0)
        with vector_layer(d.img) as v:
            with v.group(540, 1000, s=1.75):
                zipper(v, s, -250, 340, offset=ym, mark=0)
                slider(v, 0)
        mx, my = mark_xy(s, ym, 0)
        d.dot(540 + 1.75 * mx, 1000 + 1.75 * my, 34, A, .95, 5)
        g = sm(t, t_split, t_split + .4)
        if g > 0:
            d.arrow(900, 1180, 900, 1340, '77B6FF', 10, g)
        e = sm(t, t_out - .2, t_out + .4) * (1 - sm(t, t_rev, t_rev + .4))
        if e > 0:
            d.glow(540, 1000 + 1.75 * 95, 260, 110, A, .3 * e)
        return

    if k == 7:
        t_drop = T(d, 'tự chạy xuống', .12)
        t_tab = T(d, 'một cái tai kéo', .3)
        t_up = T(d, 'Dựng tai lên', .45)
        t_fold = T(d, 'Gập tai nằm xuống', .62)
        t_more = T(d, 'Kiểu khóa này', .88)
        drift = 46 * sm(t, t_drop, t_drop + 1.3)
        lift = 1 - sm(t, t_fold, t_fold + .7)
        tabv = sm(t, t_tab, t_tab + .6)
        raise_ = sm(t, t_up, t_up + .6) * lift
        pull = 44 * sm(t, t_up + .6, t_up + 1.6) * (1 - sm(t, t_fold - .6, t_fold))
        ys = 908 + drift - pull
        lock = sm(t, t_fold + .4, t_fold + .9)
        push = sm(t, t_fold + 1.3, t_fold + 2.2)
        ys += 3 * sin(t * 30) * push * (1 - sm(t, t_more, t_more + .3))
        with vector_layer(d.img) as v:
            side_view(d, v, ys, raise_ if tabv > 0 else 0, lock)
        if tabv < 1:
            pass
        if t_drop < t < t_tab:
            d.arrow(300, 900, 300, 1040, '77B6FF', 9, sm(t, t_drop, t_drop + .4))
        if push > 0:
            d.arrow(300, 860, 300, 1000, '77B6FF', 9, push)
            d.l(270, 1012, 330, 1012, 'FF816C', 8, push)
        lab = sm(t, t_fold + .5, t_fold + 1.1)
        if lab > 0:
            d.tag('Chốt hãm', 760, 1240, 50, A, lab)
            d.l(700, 1200, 500, ys - 6, A, 4, lab)
        return

    # k == 8 — trở lại hai mép áo
    t_pull = T(d, 'Kéo một lượt', .03)
    t_fold = T(d, 'gập tai', .12)
    t_tug = T(d, 'banh ngang', .18)
    t_open = T(d, 'Muốn mở', .42)
    t_zoom = T(d, 'Cả hàng răng', .62)
    ys = mix(330, -300, sm(t, .2, t_pull + 1.6))
    ys = mix(ys, -40, sm(t, t_open + .9, t_open + 2.4))
    ys = mix(ys, -230, sm(t, t_zoom + .6, d.end - .5))
    tab = mix(.25, 1, sm(t, t_fold, t_fold + .5))
    tab = mix(tab, .25, sm(t, t_open, t_open + .5))
    z = sm(t, t_zoom, t_zoom + 1.6)
    Z = mix(1., 1.6, z)
    cy = 1060 - Z * mix(0, ys, z)
    s = sep_slider(ys, k=.25)
    jig = 3 * sin(t * 40) * sm(t, t_tug, t_tug + .3) * (1 - sm(t, t_tug + 1.2, t_tug + 1.6))
    with vector_layer(d.img) as v:
        with v.group(540, cy, s=Z):
            zipper(v, lambda y: s(y) + (jig if y > ys else 0), max(-420, (585 - cy) / Z), 420,
                   offset=-P * 12, mark=9, width=430, collar=z < .01)
            slider(v, ys, tab=tab, glow=z)
    tug = sm(t, t_tug, t_tug + .4) * (1 - sm(t, t_open - .4, t_open))
    if tug > 0:
        d.arrow(400, 1540, 230, 1540, A, 10, tug)
        d.arrow(680, 1540, 850, 1540, A, 10, tug)
        d.glow(540, cy + Z * ys, 160, 160, A, .35 * tug)
    if z > 0:
        s2 = sep_slider(ys, k=.25)
        mx, my = mark_xy(s2, -P * 12, 9)
        d.dot(540 + Z * mx, cy + Z * my, 30, A, z, 5)
