from .common import play

SHOTS = [(0, 'evscale', 'Cân dưới bình đun'), (9.233, 'evap', 'Từ lỏng sang hơi')]

def khung2(img, add, u, D):
    return play(img, u, D, 4, 2, SHOTS)
