from .common import play

SHOTS = [(0, 'leaf8', 'Thành túi đủ mát'), (9.0, 'leaf9', 'Theo dòng nước từ rễ')]

def khung5(img, add, u, D):
    return play(img, u, D, 4, 5, SHOTS)
