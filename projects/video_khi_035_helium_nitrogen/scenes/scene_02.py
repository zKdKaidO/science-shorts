from .common import play, BG

SHOTS = [(0, 'pair_slow', 'Một cặp ngẫu nhiên'), (15.09, 'pair_hint', 'Một cặp chưa đủ')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 8)
