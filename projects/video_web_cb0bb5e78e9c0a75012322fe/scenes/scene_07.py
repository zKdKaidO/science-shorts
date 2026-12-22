from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('06121c/253744/080f17', 0, 0, 1080, 1920)
        z = 6.3
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for i in range(25):
            x = i * 43
            d.line('53767e', 2, (x, 1237), (x, 915), (x + 132, 762), (x + 132, 574), a=0.31)
            d.oval('8da09e', x, 1237, 7, a=0.42)
        v = ease(u, z * 0.47, z + 5.25)
        for j in range(128):
            x = 137 + j % 16 * 54
            y = 644 + j // 16 * 50
            d.oval('112031', x, y, 19)
            d.oval('ffb446', x, y, 17, a=ease(v, j / 128, (j + 1) / 128))
        n = int(32768 * v)
    blit(img, text(['0 nhịp', '256 nhịp', '512 nhịp', '768 nhịp', '1.024 nhịp', '1.280 nhịp', '1.536 nhịp', '1.792 nhịp', '2.048 nhịp', '2.304 nhịp', '2.560 nhịp', '2.816 nhịp', '3.072 nhịp', '3.328 nhịp', '3.584 nhịp', '3.840 nhịp', '4.096 nhịp', '4.352 nhịp', '4.608 nhịp', '4.864 nhịp', '5.120 nhịp', '5.376 nhịp', '5.632 nhịp', '5.888 nhịp', '6.144 nhịp', '6.400 nhịp', '6.656 nhịp', '6.912 nhịp', '7.168 nhịp', '7.424 nhịp', '7.680 nhịp', '7.936 nhịp', '8.192 nhịp', '8.448 nhịp', '8.704 nhịp', '8.960 nhịp', '9.216 nhịp', '9.472 nhịp', '9.728 nhịp', '9.984 nhịp', '10.240 nhịp', '10.496 nhịp', '10.752 nhịp', '11.008 nhịp', '11.264 nhịp', '11.520 nhịp', '11.776 nhịp', '12.032 nhịp', '12.288 nhịp', '12.544 nhịp', '12.800 nhịp', '13.056 nhịp', '13.312 nhịp', '13.568 nhịp', '13.824 nhịp', '14.080 nhịp', '14.336 nhịp', '14.592 nhịp', '14.848 nhịp', '15.104 nhịp', '15.360 nhịp', '15.616 nhịp', '15.872 nhịp', '16.128 nhịp', '16.384 nhịp', '16.640 nhịp', '16.896 nhịp', '17.152 nhịp', '17.408 nhịp', '17.664 nhịp', '17.920 nhịp', '18.176 nhịp', '18.432 nhịp', '18.688 nhịp', '18.944 nhịp', '19.200 nhịp', '19.456 nhịp', '19.712 nhịp', '19.968 nhịp', '20.224 nhịp', '20.480 nhịp', '20.736 nhịp', '20.992 nhịp', '21.248 nhịp', '21.504 nhịp', '21.760 nhịp', '22.016 nhịp', '22.272 nhịp', '22.528 nhịp', '22.784 nhịp', '23.040 nhịp', '23.296 nhịp', '23.552 nhịp', '23.808 nhịp', '24.064 nhịp', '24.320 nhịp', '24.576 nhịp', '24.832 nhịp', '25.088 nhịp', '25.344 nhịp', '25.600 nhịp', '25.856 nhịp', '26.112 nhịp', '26.368 nhịp', '26.624 nhịp', '26.880 nhịp', '27.136 nhịp', '27.392 nhịp', '27.648 nhịp', '27.904 nhịp', '28.160 nhịp', '28.416 nhịp', '28.672 nhịp', '28.928 nhịp', '29.184 nhịp', '29.440 nhịp', '29.696 nhịp', '29.952 nhịp', '30.208 nhịp', '30.464 nhịp', '30.720 nhịp', '30.976 nhịp', '31.232 nhịp', '31.488 nhịp', '31.744 nhịp', '32.000 nhịp', '32.256 nhịp', '32.512 nhịp', '32.768 nhịp'][min(128, int(v * 128))], BV_XBOLD, 62, (255, 206, 115)), 540, 1086, 1)
    blit(img, text('9 giờ 06 phút 08 giây', BV_XBOLD, 48, (246, 237, 215)), 540, 1202, f)
    blit(img, text('Tua nhanh · mỗi ô 256 nhịp', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
