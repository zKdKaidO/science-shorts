from .common import play

SHOTS = [(0, 'race', 'Viên nào tan trước?'), (6.253, 'touch', 'Bạn thấy bên nào lạnh hơn?')]

def khung1(img, add, u, D):
    return play(img, u, D, 1, 1, SHOTS)
