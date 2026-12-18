from .common import play

SHOTS = [(0, 'boilloss', 'Bình cũng mất nhiệt'), (10.013, 'rate', 'Đo tốc độ hóa hơi')]

def khung4(img, add, u, D):
    return play(img, u, D, 4, 4, SHOTS)
