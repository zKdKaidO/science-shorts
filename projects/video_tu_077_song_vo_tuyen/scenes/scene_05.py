from .common import play, BG, TAG_TU

SHOTS = [(0, 'probe', 'Đầu dò cố định'), (5.87, 'crest', 'Đi theo đỉnh sóng')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 7, TAG_TU)
