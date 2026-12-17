from math import sin, tau
from core import design_tokens as tk
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula
from core.visual import cycle, vector_layer

def hex_mau(rgb):
    return bytes(rgb).hex()


def khung1(img, add, u, D):
    # Tọa độ màn hình y xuống, y trong phương trình hướng lên.
    phase = tau * cycle(u, 3.)
    with vector_layer(img) as d:
        with d.group(540, 765):
            d.line(hex_mau(tk.MUTED), 2, (-435, 0), (435, 0), a=.45)
            pts = [(x, -139*sin(tau*x/432-phase)) for x in range(-432, 433, 6)]
            for i in range(3):
                # Ba lớp cùng pha lệch theo chiều sâu.
                with d.group(0, (2-i)*24):
                    d.line(hex_mau(tk.COOL), 8, *pts, a=(.08, .22, 1.)[i])
            y = 139*sin(phase)
            d.oval(hex_mau(tk.ACCENT), 0, y, 60, k=3)
            d.oval(hex_mau(tk.INK) + "/" + hex_mau(tk.ACCENT), 0, y, 19, k=2)
    blit(img, text("Sóng ngang", BV_XBOLD, 76, tk.INK), 540, 400)
    draw_formula(img, r"y=A\sin(kx-\omega t)", 540, 1100, size=72, color="#" + hex_mau(tk.ACCENT))
