from .common import play, BG, TAG_TU

SHOTS = [(0, 'side', 'Nhìn từ cạnh bàn'), (8.57, 'side_force', 'Lực thẳng đứng')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 7, TAG_TU)
