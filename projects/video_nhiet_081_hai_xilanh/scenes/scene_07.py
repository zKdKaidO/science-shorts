from .common import play

SHOTS = [(0, 'work', 'Công do khí thực hiện'), (10.213, 'work30', 'Ví dụ 30 J')]

def khung7(img, add, u, D):
    return play(img, u, D, 11, 7, SHOTS)
