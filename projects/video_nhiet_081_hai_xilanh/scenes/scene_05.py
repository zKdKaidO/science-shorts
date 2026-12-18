from .common import play

SHOTS = [(0, 'fixgas', 'Có lực, không dịch chuyển'), (11.593, 'hundredJ', 'Toàn bộ vào nội năng')]

def khung5(img, add, u, D):
    return play(img, u, D, 11, 5, SHOTS)
