from .common import play, BG

SHOTS = [(0, 'hotgas', 'Nén nhanh, khí nóng lên'), (8.75, 'cooling', 'Chờ khí nguội')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 8)
