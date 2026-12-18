from .common import play

SHOTS = [(0, 'kelvin', 'Thang kelvin'), (9.553, 'absolute', 'Độ không tuyệt đối')]

def khung8(img, add, u, D):
    return play(img, u, D, 7, 8, SHOTS)
