from .common import play

SHOTS = [(0, 'shirt', 'Áo ướt giữa sân'), (10.033, 'sunshirt', '30 °C, còn xa điểm sôi')]

def khung1(img, add, u, D):
    return play(img, u, D, 8, 1, SHOTS)
