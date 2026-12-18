from .common import play

SHOTS = [(0, 'tape', 'Đo trên vùng đã biết độ phát xạ'), (10.153, 'compareIR', 'Đọc đúng tín hiệu')]

def khung9(img, add, u, D):
    return play(img, u, D, 13, 9, SHOTS)
