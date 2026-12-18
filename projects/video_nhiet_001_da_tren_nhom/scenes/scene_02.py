from .common import play

SHOTS = [(0, 'melt', 'Nhôm về đích trước'), (6.833, 'room', 'Hai tấm cùng nhiệt độ')]

def khung2(img, add, u, D):
    return play(img, u, D, 1, 2, SHOTS)
