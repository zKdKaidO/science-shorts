from .common import play

SHOTS = [(0, 'middle', 'Dự đoán 60 °C'), (10.453, 'mix', 'Kết quả bất ngờ')]

def khung2(img, add, u, D):
    return play(img, u, D, 6, 2, SHOTS)
