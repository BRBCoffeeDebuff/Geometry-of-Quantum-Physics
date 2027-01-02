"""Rational three-row witness for D=7/8 and W=3/5. No optimizer."""
from fractions import Fraction as F


def point(j,a):
    v = [-a]*j+[F(1)]*(8-j)
    norm = sum(t*t for t in v)
    x = [t*t/norm for t in v]
    R = 1-sum(v)**2/(8*norm)
    w = sum(x[i]*(1-x[i]-(sum(v)-v[i])**2/(7*norm)) for i in range(8))
    q = sum((b-F(1,8))**2 for b in x)
    return R,w,q


def proof():
    pts = [point(1,F("2.40153")),point(1,F("2.40299")),point(2,F("1.69171"))]
    r,w,q = zip(*pts)
    x,y = F(7,8)-r[2],F(3,5)-w[2]
    a,b,c,d = r[0]-r[2],r[1]-r[2],w[0]-w[2],w[1]-w[2]
    u,v = (x*d-b*y)/(a*d-b*c),(a*y-c*x)/(a*d-b*c)
    weights = [u,v,1-u-v]
    assert min(weights)>0
    R,W,Q = [sum(a*b for a,b in zip(weights,f)) for f in (r,w,q)]
    assert R==F(7,8) and W==F(3,5) and Q<F("0.070516")
    # Lower certificate Q + 2 sqrt[Q D(1-D)/8] >= 7/8 (3/4 - 3/5).
    l = F("0.069568")
    assert R*(F(3,4)-W)>l and (R*(F(3,4)-W)-l)**2>4*l*R*(1-R)/8
    return [float(x) for x in weights],float(Q)


if __name__=="__main__":
    print(proof())
