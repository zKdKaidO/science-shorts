from .common import play, BG, TAG_TU

SHOTS = [(0, 'righthand', 'Quy tắc nắm tay phải'), (10.87, 'two', 'Hai phía của dây')]

def khung6(img, add, u, D):
    return play(img, u, D, BG, 6, SHOTS, 7, TAG_TU)
