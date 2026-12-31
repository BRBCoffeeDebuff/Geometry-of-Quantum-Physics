"""40C. Directed upper sum using the earlier integral checker."""
from math import ceil
from fractions import Fraction as F
from budgetline_cert import integral
from common import save


def enclose():
    lam=1908
    top,tail,h=integral(lam)
    # 1/e < 0.367880 by the exponential series through order ten.
    val=(F(367880,1000000)+F(lam,10000))*top
    bound=ceil(val*10**9)/1.e9
    assert bound<.114
    save("adjust-bound",[dict(d=.0001,lam=lam,step=float(h),tail=float(tail),upper=bound)])
    return bound
