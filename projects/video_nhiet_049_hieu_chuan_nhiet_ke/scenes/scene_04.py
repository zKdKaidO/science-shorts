from .common import play

SHOTS = [(0, 'steamref', 'Mốc thứ hai'), (8.193, 'hundred', 'Tại áp suất chuẩn')]

def khung4(img, add, u, D):
    return play(img, u, D, 7, 4, SHOTS)
