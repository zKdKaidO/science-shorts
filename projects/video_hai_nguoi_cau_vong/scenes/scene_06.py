from .common import play

SHOTS = [(0, 'rain12', 'Cung phụ đảo màu'), (3.98, 'rain10', 'Hai lần phản xạ'), (10.16, 'rain11', 'Cầu vồng của máy ảnh')]

def khung6(img, add, u, D):
    return play(img, u, D, 10, 6, SHOTS)
