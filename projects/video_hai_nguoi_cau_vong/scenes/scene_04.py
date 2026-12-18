from .common import play

SHOTS = [(0, 'rain6', 'Quanh trục đối Mặt Trời'), (9.06, 'rain7', 'Tím trong, đỏ ngoài')]

def khung4(img, add, u, D):
    return play(img, u, D, 10, 4, SHOTS)
