from .common import play

SHOTS = [(0, 'mars4', 'Cùng một thể tích'), (8.42, 'mars5', 'Chỉ khoảng một phần trăm')]

def khung3(img, add, u, D):
    return play(img, u, D, 5, 3, SHOTS)
