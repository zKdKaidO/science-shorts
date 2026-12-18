from .common import play

SHOTS = [(0, 'reverse', 'Đổi vai với viên đá'), (7.753, 'icegrid', 'Sự nóng chảy')]

def khung5(img, add, u, D):
    return play(img, u, D, 1, 5, SHOTS)
