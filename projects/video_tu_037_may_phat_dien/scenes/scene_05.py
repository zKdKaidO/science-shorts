from .common import play, BG, TAG_TU

SHOTS = [(0, 'slices', 'Chia vòng quay'), (14.21, 'steep', 'Dốc nhất ở số 0')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 7, TAG_TU)
