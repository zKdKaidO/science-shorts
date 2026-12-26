"""Mặt cắt chậu trồng. Mực nước là một cao độ cho cả kho, ống và cốc."""
from core.minh_hoa import *
THEME=('77E7BA','0D242C')
AIR='CCEBF2'
LIGHT='8FDDBA'
H2O='1673A8'
EDGE='9AC7D5'
CLAY='EE9862'
def plant(d,x,y,reach=170):
    d.l(x,y+5,x,y-154,'57B364',13)
    for j in range(3):
        for side in (1,-1):
            t=d.t
            w=(118-23*j)*side
            loc=y-50-j*49+(10 if side==1 else 0)
            end=loc-38-j*9+3*sin(t*1.6+j+side)
            d.poly([(x,loc),(x+w*.25,loc-43),(x+w*.76,end-16),(x+w,end),(x+w*.74,end+29),(x+w*.4,loc+6)],('7AC257','A2DE61','B7EC7C')[j])
            d.poly([(x,loc),(x+w,end),(x+w*.74,end+29),(x+w*.4,loc+6)],'3B9657')
            d.l(x,loc,x+w,end,'D7F9A3',3)
    for j in range(-2,3):
        xx=x+j*56
        d.path([(x,y),(x+j*24,y+52),(xx,y+reach*.72),(xx+12,y+reach)],'FFDDA9',5)
        for q in (-1,1):d.l(xx,y+reach*.72,xx+q*25,y+reach*.93,'ECC482',3)
def dirt(d,x,y,w,h,dark=0):
    if h<2:return
    d.rect(x,y+h/2,w,h,'915B40')
    if dark:d.rect(x,y+h/2,w,h,'392A24',.66*dark)
    for j in range(int(w*h/1360)):
        a=(j*.414112)%1;b=(j*.34722)%1
        d.dot(x+(w-16)*(a-.5),y+7+b*(h-14),3+(3*j%5),['513326','D59867','694333','C88F55'][j%4],.82)
def liquid(d,x,y,w,h):
    if h<=1:return
    d.rect(x,y+h*.5,w,h,H2O,.69)
    d.l(x-w/2,y,x+w/2,y,C,6,.95)
    for j in range(7):
        a=(d.t*.13+j*.53)%1
        d.dot(x-w*.46+w*.91*(j*.313%1),y+h-h*a,4+j%3,C,.43*sin(pi*a),2)
def draw(d):
    k,t,u=d.k,d.t,d.u
    def q(w,l=1,z=0,f=.5):
        v=d.when(w)
        return sm(t,(v if v!=None else f*d.end)+z,(v if v!=None else f*d.end)+l+z)
    def note(s):d.tag(s,504,1400,40,A,1,816,'183945')
    if k<=2:
        if k==1 and t<3.22:
            d.photo('basil','Jon Eben Field · CC BY 2.0',509,941,862,644,1,0)
            return
        down=q('Nhúng ngập',1.7,.05,.03)*(1-q('nằm phía trên',1.4,-.5,.72)) if k==2 else 0
        height=797+195*down
        y=height+201
        d.box(501,1198,692,254,'285269',.47)
        d.path([(155,1068),(155,1319),(847,1319),(847,1068)],EDGE,13)
        dirt(d,501,height,441,200,down)
        d.l(274,height-15,274,y,CLAY,19)
        d.l(728,height-15,728,y,CLAY,19)
        for x in [313,420,530,638]:
            d.rect(x,y,78,18,CLAY)
        d.rect(705,y,41,18,CLAY)
        plant(d,501,height)
        for j in range(6):
            a=(j+.5)/6
            x=301+401*a;yy=height+133+26*sin(j*1.7)
            d.dot(x,yy,12,LIGHT if yy<1092 else B,.85)
        liquid(d,501,1092,680,222)
        if k==1:
            d.arrow(786,1007,786,1087,A,5)
            d.arrow(786,1087,786,1007,A,5)
            d.tag('Khe hở',787,951,34,A)
            note('Nước chưa chạm đất')

        else:
            note('Rễ bị ngập, ít chỗ cho khí' if down>.55 else 'Chỉ nối một đường nhỏ')
            if down>.7:d.tag('Nước lấp các khe',505,888,36,C)
        return
    if k==3:
        # Khăn nhúng nước màu ở trái. Bên phải là khe giữa những sợi giấy.
        dip=q('nhúng góc',1.55,0,.11)
        wet=q('nước màu',5,0,.23)
        zoom=q('Soi vào',.68,-.1,.52)
        bottom=924+275*dip
        d.path([(127,965),(142,1271),(463,1271),(479,965)],EDGE,14)
        d.box(295,bottom-205,115,426,'FDF1DF',1,6)
        if wet:d.rect(295,bottom-195*wet,115,390*wet,'45CBF0')
        liquid(d,302,1018,308,245)
        d.dot(292,975,89,C,zoom,5)
        d.l(350,911,585,780,C,3,zoom)
        d.l(359,1032,581,1201,C,3,zoom)
        d.box(736,993,319,492,'132F42',zoom)
        for j in range(6):
            col=599+j*54
            points=[(col+9*sin(2*z+.21*j),789+21*z) for z in range(20)]
            d.path(points,'F5DFC7',24,zoom)
            if j<5:
                pts=[(px+26,y) for px,y in points[::-1]]
                v=q('giữa các sợi',4,-.2,.65)
                if v>0:d.flow(pts[:max(2,round(20*v))],C,4,7,.34,zoom)
        d.tag('Sợi giấy',731,683,39,W,zoom)
        note('Nước men theo những khe nhỏ' if zoom>.4 else 'Không cần bóp cốc')
        return
    floor=1029
    floor_move=q('tấm sàn',.94,-.6,.27) if k==4 else 1
    hole=q('Khoét một lỗ',.72,-.05,.44) if k==4 else 1
    basket=q('thả vào',1.68,-.34,.56) if k==4 else 1
    bottom=1290
    top=1074
    if k==6:top=1158-214*q('Rót thử',3.3,-.48,.48)
    if k==7:top=944+172*q('một lỗ',1.38,0,.07)-42*q('Châm tiếp',1,0,.24)
    if k==8:top+=86*q('từng ngày',6.2,0,.43)
    if k in (4,5):top=1158
    d.box(481,1012,656,550,'5A8D98',.12)
    d.path([(154,742),(154,bottom),(808,bottom),(808,742)],EDGE,15)
    d.l(143,744,198,744,EDGE,17);d.l(764,744,820,744,EDGE,17)
    yf=floor-210*(1-floor_move)
    for x,X in [(164,480-97*hole),(480+97*hole,801)]:
        d.rect((x+X)/2,yf,X-x,21,CLAY,floor_move)
    if k==4:
        d.tag('Sàn',257,yf-56,35,CLAY,floor_move)
        d.tag('Kho nước',276,1228,31,W)
    # Lớp giá thể trong cốc tiếp xúc trực tiếp lớp phía trên.
    fill=q('Cho giá thể',1.6,0,.01) if k==5 else (1 if k>5 else 0)
    soil=q('lấp tiếp',1.8,0,.2) if k==5 else (1 if k>5 else 0)
    if fill:dirt(d,480,1256-230*fill,159,230*fill,.8)
    if soil:dirt(d,481,1023-202*soil,631,202*soil,.42)
    if basket:
        yf=floor-308*(1-basket)
        for x in (392,568):
            for i in range(5):d.l(x,yf+46*i,x,yf+46*i+27,W,10,.92)
        d.l(392,yf+229,568,yf+229,W,10)
        d.l(372,yf,402,yf,W,12);d.l(559,yf,588,yf,W,12)
        if k==4:d.tag('Cốc có khe',480,yf-64,34,W,basket)
    if k==8:
        plant(d,480,821-110*(1-q('đặt cây húng',1.08,-.15,.04)))
        for j in range(9):
            a=(t*1.51+j*.137)%1
            d.l(301+38*j,633+166*a,301+38*j,644+166*a,C,6,sm(t,.85,1.5)*(1-q('ban đầu',.6,0,.18)))
    pipe=q('cắm một ống',1.12,0,.3) if k==6 else (1 if k>6 else 0)
    if pipe>0:
        off=(1-pipe)*72
        d.rect(237,927-off,62,573,D,pipe)
        for x in (206,268):d.l(x,635-off,x,1210-off,EDGE,9,pipe)
        d.l(193,637-off,213,637-off,EDGE,10,pipe);d.l(261,637-off,281,637-off,EDGE,10,pipe)
        stream=(q('Rót thử',.45,-.5,.48)*(1-q('mặt nước đã',.4,.28,.64)) if k==6 else q('Châm tiếp',.36,-.64,.22)*(1-q('rồi dừng',.6,0,.39)) if k==7 else 0)
        if stream:
            d.flow([(237,544),(237,1199)],C,11,12,.71,stream)
            d.l(237,545,237,1199,C,17,stream*.53)
    liquid(d,481,top,637,bottom-top-8)
    if k in (5,8) and fill==1:
        rise=q('Phía trên',2.8,-.3,.65) if k==5 else q('từng ngày',3.3,0,.42)
        if rise:
            for j in range(-1,2):
                xx=480+40*j
                path=[(xx,1220),(xx-6,1130),(xx+12,1032),(xx+32*j,989),(xx+91*j,896)]
                d.flow(path,C,5,7,.25,rise)
    if k==4:note('Cốc lọt qua sàn' if basket else 'Kê sàn cao hơn đáy hộp')
    if k==5:note('Lấp kín chỗ tiếp xúc' if u<.55 else 'Nước thấm từ dưới lên')
    if k==6:
        note('Ống châm ở một góc' if top>floor else 'Quá đầy, nước ngập sàn')
        if top<floor:d.arrow(923,976,817,top,R,8)
    if k>=7:
        cut=q('một lỗ',.38,0,.08) if k==7 else 1
        d.rect(808,1061,20,27,THEME[1],cut)
        d.tag('Lỗ tràn',811,945,33,A,cut,197,'0E2632')
        d.arrow(851,977,817,1055,A,6,cut)
        if k==7:
            pour=cut*(1-q('rồi dừng',.7,0,.39))*(1-sm(top,1074,1088))
            pts=[(796,1064),(848,1064),(887,1086),(917,1135),(934,1217)]
            if pour:d.flow(pts,C,7,10,.53,pour)
        d.arrow(671,1054,600,1054,W,5,cut)
        if k==8:d.l(133,1074,194,1074,A,8)
        note('Chừa khe không khí dưới sàn' if k==7 else 'Đường nước lên, khoảng khí vào')
