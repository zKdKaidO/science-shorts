from .common import play

SHOTS = [(0, 'mirror', 'Kim loại đánh bóng'), (10.393, 'reflect', 'Một tấm gương hồng ngoại')]

def khung5(img, add, u, D):
    return play(img, u, D, 13, 5, SHOTS)
