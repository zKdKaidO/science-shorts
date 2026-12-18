from .common import play

SHOTS = [(0, 'wash8', 'Thử thách của nước mát'), (9.62, 'wash9', 'Nếu đổi sang vết dầu?')]

def khung5(img, add, u, D):
    return play(img, u, D, 2, 5, SHOTS)
