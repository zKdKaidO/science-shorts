from .common import play, BG

SHOTS = [(0, 'thermo_eq', 'Nhiệt kế như nhau'), (6.23, 'rotate', 'Chỉ so phần tịnh tiến')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 8)
