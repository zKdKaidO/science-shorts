"""Một đường cong, chạy xuôi và chạy ngược."""
from core.visual import ease
from ..chart import chart
from ..common import heading,window


def khung3(img,add,u,D):
    q=ease(u,-.35,4.24)*(1-ease(u,4.95,6.22))
    q+=.19*ease(u,7.92,11.64)
    chart(img,u,q,ease(u,8.87,10.88),rewind=window(u,4.63,6.44))
    heading(img,'[KHÔNG CÓ] TUA-BIN',window(u,-.25,4.64))
    heading(img,'[CÓ] TUA-BIN',window(u,8.93,D))
