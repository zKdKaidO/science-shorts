from .common import play

SHOTS = [(0, 'pump', 'Hai mươi nhịp bơm'), (10.493, 'pumpheat', 'Năng lượng từ đâu?')]

def khung1(img, add, u, D):
    return play(img, u, D, 5, 1, SHOTS)
