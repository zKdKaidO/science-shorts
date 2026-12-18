from .common import play, BG, TAG_TU

SHOTS = [(0, 'inside', 'Nhìn vào trong ống'), (7.03, 'rings', 'Chồng vòng dây'), (11.61, 'onering', 'Một vòng phía dưới')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 7, TAG_TU)
