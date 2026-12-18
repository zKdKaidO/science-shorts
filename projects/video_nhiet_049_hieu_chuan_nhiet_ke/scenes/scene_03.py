from .common import play

SHOTS = [(0, 'zeroice', 'Mốc thứ nhất'), (8.823, 'zeroh', 'Đánh dấu chiều cao ban đầu')]

def khung3(img, add, u, D):
    return play(img, u, D, 7, 3, SHOTS)
