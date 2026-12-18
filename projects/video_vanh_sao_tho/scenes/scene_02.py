from .common import play

SHOTS = [(0, 'sat2', 'Nhìn từ phía trên'), (9.34, 'sat3', 'Khi nhìn từ cạnh')]

def khung2(img, add, u, D):
    return play(img, u, D, 1, 2, SHOTS)
