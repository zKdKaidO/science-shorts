from .common import play

SHOTS = [(0, 'office', 'Đối chứng'), (7.575, 'onice', 'Cấp điện 20 W')]

def khung6(img, add, u, D):
    return play(img, u, D, 3, 6, SHOTS)
