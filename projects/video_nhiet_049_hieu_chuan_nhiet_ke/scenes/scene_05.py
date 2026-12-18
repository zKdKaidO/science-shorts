from .common import play

SHOTS = [(0, 'ticks', 'Đo khoảng cách'), (6.513, 'divide', 'Chia đều 100 phần')]

def khung5(img, add, u, D):
    return play(img, u, D, 7, 5, SHOTS)
