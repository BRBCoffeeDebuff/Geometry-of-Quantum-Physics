"""Integer arithmetic with outward rounding for the exploratory dark threshold."""
from math import isqrt
from common import save

D = 10**42


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = lo
        self.hi = lo if hi is None else hi
        assert self.lo <= self.hi

    def __add__(self,v):
        w = scaled(v)
        return Interval(self.lo+w.lo,self.hi+w.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi,-self.lo)

    def __sub__(self,v):
        return self+(-v)

    def __rsub__(self,v):
        return v+(-self)

    def __mul__(self,v):
        w = scaled(v)
        p = [a*b for a in (self.lo,self.hi) for b in (w.lo,w.hi)]
        return Interval(min(p)//D,-(-max(p)//D))

    __rmul__ = __mul__

    def __truediv__(self,v):
        w = scaled(v)
        assert w.lo*w.hi>0
        return self*Interval(D*D//w.hi,-(-D*D//w.lo))

    def root(self):
        return Interval(isqrt(D*self.lo),isqrt(D*self.hi)+1)


def scaled(v):
    if isinstance(v,Interval):
        return v
    assert isinstance(v,int)
    return Interval(v*D)


def verify():
    one = scaled(1)
    re = one*509/512
    im = scaled(3).root()/512
    r = (re*re+im*im).root()
    a = (one*255/256).root()
    m = one*3/4
    x,y,h,g = one,scaled(0),one,one
    vals = []
    for n in range(1100):
        vals.append((h,one/2+(g+y)/4))
        x,y = re*x-im*y,im*x+re*y
        h,g = h*r,g*a
    u,v = 108,109
    z,w = vals[u][0]-1,vals[v][0]-1
    e,f = vals[u][1]-m,vals[v][1]-m
    det = u*f-v*e
    mu,beta = (z*f-w*e)/det,(u*w-v*z)/det
    prob_u,prob_v = 64*f/det,-64*e/det
    prob_0 = 1-prob_u-prob_v
    assert min(prob_u.lo,prob_v.lo,prob_0.lo)>0
    assert mu.hi<0 and beta.hi<0
    # r^n >= 1 + mu*n + beta*(P_n-3/4) for all nonnegative integer n.
    # At the three support points equality holds by solving the two equations.
    rest = min((q-1-mu*n-beta*(p-m)).lo for n,(q,p) in enumerate(vals) if n not in (0,u,v))
    assert rest>D*3//10**6
    tail = 1+mu*len(vals)-beta*m
    assert tail.hi<0
    optimum = 1+64*mu
    assert optimum.lo>721793754178*D//10**12 and optimum.hi<721793754179*D//10**12
    results = dict(mean_slope=mu,score_slope=beta,mass0=prob_0,mass108=prob_u,
                   mass109=prob_v,least_dark=optimum,tail_rhs_ceiling=tail)
    save("floor-certificate",[dict(quantity=k,lower_numerator=v.lo,upper_numerator=v.hi,
                                    denominator=D) for k,v in results.items()])


if __name__=="__main__":
    verify()
