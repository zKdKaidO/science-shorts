from ..art import *
def khung2(img,add,u,D):
    bg(img,u)
    low=E(u,.65,2.75)
    h=283-177*low
    m=E(u,4.28,4.84)
    with pen(img) as d:
        with d.group(0, -111*m):
            bench(d,916)
            # Rayon rasant par le sommet du grain. Longueur projetée jusqu'au sol.
            L=324*63/(h-63)
            d.shape('3bc864',(154,916-h-12),(1170,916-h+7),(1170,916),(478+L,916),(154,916-h+3),a=.15)
            d.shape('43ed6c',(154,916-h+9),(478,853),(444,916),(216,916),a=.18)
            d.line('6eff7f',4,(154,916-h),(478,853))
            d.line('a9ef99',2,(478,853),(478+L,916),a=.35)
            d.rect('63e87e',170,914,229,5,a=.64)
            d.rect('63e87e',478+L,914,667-L,5,a=.64)
            d.oval('040919',478+L*.50,921,L*.56+22,11,a=.95)
            with d.group(144,916-h):
                d.rect('323f55/7590a1/273448',-169,-74,167,148)
                d.rect('142e40',-61,-52,85,104)
                d.oval('93ff94',20,0,12,28)
                glow(d,20,0,120,119,'73ff78',.88)
            rock(d,458,916,.665)
            glow(d,454,863,111,60,LEAF,.36)
            arrow(d,(485,976),(493+L,976),GOLD,4,low*(1-m))
            for j in range(6):
                f=(u*.98+j/6)%1
                d.oval('eeff9b',175+f*278,916-h+f*(h-63),4)
            for j in range(3):
                f=(u*1.3+j/3)%1
                glow(d,473+f*145,853-f*245,17,17,LEAF,m)
        if m:
            with d.group(631,422+34*(1-m),s=.9*m):
                d.shape('cc937f/77483c',(-226,0),(-105,-165,103,-180,228,0),(101,147,-97,141,-226,0))
                d.shape('fbf5dd/abc0ca',(-206,0),(-93,-122,97,-130,208,0),(79,103,-87,102,-206,0))
                d.oval('284645',0,-6,86)
                d.oval('99cca7/317e73/1a4047',0,-6,74,k=2)
                for j in range(62):
                    f=j*2*pi/62
                    d.line('bbef9f',2,(42*cos(f),42*sin(f)-6),(69*cos(f),69*sin(f)-6),a=.38)
                d.oval('071528',-5,0,42-10*E(u,5.78,6.46))
                d.oval('ffffff',-28,-33,16)
                d.line('301a21',12,(-205,0),(-93,-130,97,-136,208,0))
                glow(d,-5,6,172,154,LEAF,.39*E(u,5.8,6.69))
    title(img,'[CHIẾU] SÁT SÀN',1-m)
    word(img,'Góc thấp, bóng dài',520,1071-110*m,42,GOLD,low*(1-E(u,4.16,4.38)))
    word(img,'Ánh sáng tới mắt',520,1006,42,LEAF,E(u,4.7,4.97)*(1-E(u,D-.36,D-.11)))
    credit(img,'Mặt cắt minh họa, không theo tỉ lệ')
