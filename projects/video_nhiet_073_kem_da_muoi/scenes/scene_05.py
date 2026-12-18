from .common import play

SHOTS = [(0, 'saltions', 'Cân bằng bị thay đổi'), (9.613, 'saltcurve', 'Hạ điểm đông đặc')]

def khung5(img, add, u, D):
    return play(img, u, D, 10, 5, SHOTS)
