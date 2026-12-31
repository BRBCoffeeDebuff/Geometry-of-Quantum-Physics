"""45T. Dyadic interval upper bounds for every threshold pair and every intensity."""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt

D=10**15


def lower(x):
    return x.numerator//x.denominator


@lru_cache(None)
def tails(x):
    assert 0<=x<=13
    # e^(-x) by alternating expansion through even order 80 and odd order 81.
    t=Q(1)
    u=t
    values=[]
    partial=Q(0)
    for j in range(1,82):
        if j<=24:
            partial+=t
            values.append(partial)
        t=t*x/j
        u+=(-1)**j*t
    out=[(D,D)]
    for s in values:
        lo=D-s*(u+t)*D
        hi=D-s*u*D
        out.append((max(0,lower(lo)),min(D,-lower(-hi))))
    return out


@lru_cache(None)
def bound(x,A):
    F,H=tails(x),tails(x/2)
    a=int(A*D)
    assert a==A*D and a>=D
    n=max(a*(F[i][1]+F[j][1])-2*H[i][0]*H[j][0]
          for i in range(12) for j in range(i,12))
    return Q(n,2*D*D)


def extra(x):
    def one(t):
        return Q(isqrt(2*D*tails(t)[24][1])+1,D)
    return one(x)+2*one(x/2)


def certify(name,A,B,L,finite):
    assert L+13*B>=A
    def visit(x,y,depth=0):
        delta=extra(y) if finite else 0
        cut=max(bound(z,A)-B*z for z in (x,y))+(A+1)*(y-x)**2/8+delta
        if cut<=L:
            return 1,depth,cut
        assert depth<32,(x,y,cut)
        m=(x+y)/2
        p,i,c=visit(x,m,depth+1)
        q,j,d=visit(m,y,depth+1)
        return p+q,max(i,j),max(c,d)
    count,depth,cap=visit(Q(0),Q(13))
    return dict(case=name,a=float(A),b=float(B),intercept=float(L),
                intervals=count,depth=depth,largest=float(cap))


def point(x,i):
    f,h=tails(x),tails(x/2)
    # Bounds on full mean and doubles assuming the other threshold is 3.
    return [(Q(f[i][z]+f[3][z],2*D),Q(h[i][z]*h[3][z],D*D)) for z in (0,1)]


def reach(x,y,i):
    w=(Q("3.8")-x)/(y-x)
    r,c=zip(*[((1-w)*t+w*s,(1-w)*m+w*n) for (t,m),(s,n) in zip(point(x,i),point(y,3))])
    return r,c


def run():
    a,b,l=map(Q,("1.235432009",".047274474",".656360412"))
    assert a*Q(".8")-b*Q("3.8")-l==Q(".152342194")
    r,c=reach(Q("3.68684733"),Q("4.38553155"),2)
    assert r[0]>Q(".8") and c[1]<Q(".152342196")
    x,y=reach(Q("2.09446259"),Q("4.18864201"),0)
    assert x[0]-y[1]>Q(".651477209")
    return [certify("full_rate",a,b,l,False),
            certify("score",Q(1),Q(".038833265"),Q(".503910805"),False),
            certify("24_phases",Q(1),Q(".038833265"),Q(".504"),True)]


if __name__=="__main__":
    print(run())
