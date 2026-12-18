from .common import play, BG

SHOTS = [(0, 'table', 'Số liệu lí tưởng'), (11.93, 'table30', 'Ép còn 30 mL')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 8)
