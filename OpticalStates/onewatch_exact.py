"""45U. Rational bound for a fourth on/off monitor and finite phase choices."""
from fractions import Fraction as Q
from math import isqrt
from functools import lru_cache

D=10**15


@lru_cache(None)
def prob(x):
    assert 0<=x<=27
    t=u=Q(1)
    v=Q(0)
    terms=[]
    for j in range(1,152):
        if j<=46:
            v+=t
            terms.append(v)
        t*=x/j
        u+=(-1)**j*t
    return [(D,D)]+[(max(0,D-(z*(u+t)*D).__ceil__()),min(D,D-(z*u*D).__floor__()))
                    for z in terms]


@lru_cache(None)
def full(x):
    f,h=prob(x),prob(x/2)
    z=max(D*(f[i][1]+f[j][1])-2*h[i][0]*h[j][0]
          for i in range(22) for j in range(i,22))
    return Q(z,2*D*D)-Q(55,100)*Q(prob(x*Q(".09"))[1][0],D)


def excess(x):
    def local(y):
        return Q(isqrt(2*D*prob(y)[46][1])+1,D)
    return local(x)+2*local(x/2)


def verify():
    # The likelihood bound, high-intensity cutoff and indirect linear certificate.
    assert 2**21*(D-prob(Q(27,2))[1][1])>2*D
    assert Q(".55")*prob(Q("2.43"))[1][0]>D/2
    assert Q(".733")*prob(Q("1.17"))[1][0]>13*Q(".038833265")*D
    def part(u,v):
        t=max(full(u),full(v))+Q("2.005")*(v-u)**2/8+excess(v)
        if t<=Q(".501"):
            return [(u,v,t)]
        assert v-u>Q(1,2**23)
        m=(u+v)/2
        return part(u,m)+part(m,v)
    boxes=part(Q(0),Q(27))
    return [dict(lo=float(u),hi=float(v),upper=float(t)) for u,v,t in boxes]


if __name__=="__main__":
    rows=verify()
    print(len(rows),max(t["upper"] for t in rows))
