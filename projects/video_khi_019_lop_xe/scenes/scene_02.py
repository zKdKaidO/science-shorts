from .common import play, BG

SHOTS = [(0, 'rigid', 'Bình cứng kín'), (9.15, 'rigid_bath', 'Qua các bể ấm dần'), (12.27, 'ptchart', 'Từng cặp số')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 8)
