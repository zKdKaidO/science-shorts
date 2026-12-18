from .common import play, BG

SHOTS = [(0, 'calc1', 'Tính số mol'), (12.45, 'calc2', 'Khoảng 2400 mol')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 8)
