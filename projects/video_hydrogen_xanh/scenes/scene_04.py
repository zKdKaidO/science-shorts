from .common import play

SHOTS = [(0, 'hydro6', 'Cùng một máy điện phân'), (5.72, 'hydro7', 'Thử đổi nguồn điện')]

def khung4(img, add, u, D):
    return play(img, u, D, 8, 4, SHOTS)
