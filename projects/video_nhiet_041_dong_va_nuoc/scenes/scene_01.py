from .common import play

SHOTS = [(0, 'copper', 'Đồng nóng'), (8.073, 'water20', 'Nước lạnh')]

def khung1(img, add, u, D):
    return play(img, u, D, 6, 1, SHOTS)
