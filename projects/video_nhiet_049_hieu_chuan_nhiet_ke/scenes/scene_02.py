from .common import play

SHOTS = [(0, 'bulb', 'Sự nở vì nhiệt'), (9.333, 'linear', 'Cần hai mốc chuẩn')]

def khung2(img, add, u, D):
    return play(img, u, D, 7, 2, SHOTS)
