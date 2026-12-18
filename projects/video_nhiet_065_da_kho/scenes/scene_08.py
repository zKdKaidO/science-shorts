from .common import play

SHOTS = [(0, 'fogtable', 'Sương lạnh sát mặt bàn'), (11.593, 'co2phase', 'CO₂ lỏng có tồn tại?')]

def khung8(img, add, u, D):
    return play(img, u, D, 9, 8, SHOTS)
