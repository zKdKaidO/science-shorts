from .common import play

SHOTS = [(0, 'cupheat', 'Nhiệt dung của dụng cụ'), (7.933, 'highc', 'Vì sao tính dư?')]

def khung3(img, add, u, D):
    return play(img, u, D, 2, 3, SHOTS)
