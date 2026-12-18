from .common import play

SHOTS = [(0, 'sat8', 'Đường ngắm đổi phía'), (8.54, 'sat9', 'Trái Đất cũng di chuyển')]

def khung5(img, add, u, D):
    return play(img, u, D, 1, 5, SHOTS)
