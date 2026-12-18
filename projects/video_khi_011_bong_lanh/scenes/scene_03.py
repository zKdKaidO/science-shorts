from .common import play, BG

SHOTS = [(0, 'bath', 'Bể nước ổn nhiệt'), (5.35, 'bath_warm', 'Piston dịch ra'), (10.39, 'bath_wait', 'Đợi piston đứng yên')]

def khung3(img, add, u, D):
    return play(img, u, D, BG, 3, SHOTS, 8)
