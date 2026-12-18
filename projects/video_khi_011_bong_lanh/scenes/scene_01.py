from .common import play, BG

SHOTS = [(0, 'balloon_room', 'Quả bóng trong phòng'), (3.43, 'balloon_cold', 'Vào chỗ lạnh'), (7.75, 'balloon_back', 'Tự căng trở lại')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 8)
