from .common import play, BG, TAG_TU

SHOTS = [(0, 'heat', 'Nóng ngay trong nồi'), (13.93, 'liftpot', 'Nhấc nồi lên')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 6, TAG_TU)
