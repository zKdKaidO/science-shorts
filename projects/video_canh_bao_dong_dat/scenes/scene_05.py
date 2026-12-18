from .common import play

SHOTS = [(0, 'quake8', 'Ở xa tâm chấn'), (12.7, 'quake9', 'Nếu ở ngay gần?')]

def khung5(img, add, u, D):
    return play(img, u, D, 3, 5, SHOTS)
