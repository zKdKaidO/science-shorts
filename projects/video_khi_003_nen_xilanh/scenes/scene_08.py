from .common import play, BG

SHOTS = [(0, 'deadvol', 'Đoạn ống nối'), (6.09, 'deadhalf', 'Thể tích thật'), (13.45, 'curve2', 'Khí bị bỏ quên')]

def khung8(img, add, u, D):
    return play(img, u, D, BG, 8, SHOTS, 8)
