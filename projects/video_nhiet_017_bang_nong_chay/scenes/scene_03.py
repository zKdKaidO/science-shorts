from .common import play

SHOTS = [(0, 'crystal', 'Trật tự trong băng'), (7.713, 'icegrid', 'Nước bắt đầu chảy')]

def khung3(img, add, u, D):
    return play(img, u, D, 3, 3, SHOTS)
