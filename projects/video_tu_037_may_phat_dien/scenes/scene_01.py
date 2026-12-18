from .common import play, BG, TAG_TU

SHOTS = [(0, 'gen', 'Khung dây quay đều'), (8.57, 'snap', 'Bấm chụp lúc nào?')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 7, TAG_TU)
