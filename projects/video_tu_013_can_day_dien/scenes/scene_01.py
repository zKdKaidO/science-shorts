from .common import play, BG, TAG_TU

SHOTS = [(0, 'scale0', 'Nam châm trên cân'), (10.11, 'scale_on', 'Bật dòng điện'), (13.79, 'scale_rev', 'Đảo chiều dòng')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 7, TAG_TU)
