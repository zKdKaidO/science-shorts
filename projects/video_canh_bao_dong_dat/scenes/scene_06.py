from .common import play

SHOTS = [(0, 'quake10', 'Cái giá của chờ đợi'), (10.86, 'quake11', 'Thêm thời gian hãm tàu')]

def khung6(img, add, u, D):
    return play(img, u, D, 3, 6, SHOTS)
