from .common import play

SHOTS = [(0, 'cvcp', 'Hai nhiệt dung riêng'), (11.973, 'lock', 'Chi tiết quyết định')]

def khung9(img, add, u, D):
    return play(img, u, D, 11, 9, SHOTS)
