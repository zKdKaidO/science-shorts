from .common import play

SHOTS = [(0, 'gasbox', 'Chỉ xét khí trong xilanh'), (9.873, 'firstlaw', 'Định luật I nhiệt động lực học')]

def khung2(img, add, u, D):
    return play(img, u, D, 5, 2, SHOTS)
