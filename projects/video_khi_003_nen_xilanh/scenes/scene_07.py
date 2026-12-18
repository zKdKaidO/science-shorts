from .common import play, BG

SHOTS = [(0, 'hide', 'Giấu một điểm'), (6.97, 'predict', 'Dự đoán trúng')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 8)
