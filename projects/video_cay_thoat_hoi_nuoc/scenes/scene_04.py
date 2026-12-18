from .common import play

SHOTS = [(0, 'leaf6', 'Nước lỏng thành hơi'), (8.02, 'leaf7', 'Hơi nước thoát ra')]

def khung4(img, add, u, D):
    return play(img, u, D, 4, 4, SHOTS)
