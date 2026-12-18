from .common import play, BG, TAG_TU

SHOTS = [(0, 'patch', 'Xa anten'), (4.09, 'EB', 'Điện trường và từ trường'), (10.87, 'triad', 'Ba hướng vuông góc')]

def khung3(img, add, u, D):
    return play(img, u, D, BG, 3, SHOTS, 7, TAG_TU)
