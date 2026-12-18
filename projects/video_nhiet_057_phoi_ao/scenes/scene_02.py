from .common import play

SHOTS = [(0, 'thread', 'Bên trong sợi vải'), (8.133, 'liquid', 'Cùng nhiệt độ, khác tốc độ')]

def khung2(img, add, u, D):
    return play(img, u, D, 8, 2, SHOTS)
