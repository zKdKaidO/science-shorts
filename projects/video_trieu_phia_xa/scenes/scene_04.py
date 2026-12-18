from .common import play

SHOTS = [(0, 'tide6', 'Lấy tâm làm mốc'), (21.64, 'tide7', 'Hai xe cùng tăng tốc')]

def khung4(img, add, u, D):
    return play(img, u, D, 7, 4, SHOTS)
