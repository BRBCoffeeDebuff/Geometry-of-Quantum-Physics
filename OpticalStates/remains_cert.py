"""39V. Certify the best outgoing vacuum probabilities at arbitrary success rate."""
from fractions import Fraction as F
from math import factorial,isqrt
from matched_cert import lo,hi
from common import save

B=F(773454712248635,10**15)
J=1-B
assert B<96*lo**2/1225<96*hi**2/1225<B+F(1,10**15)


def integral():
    # E[1/(J+B z^2)], z standard normal.
    a=J/(2*B)
    p=lo/(2*B*J)
    r=F(isqrt(p.numerator*10**60//p.denominator),10**30)
    t=F(1)
    e=u=F(0)
    for k in range(22):
        e+=t
        u+=(-1)**k*t/(2*k+1)
        t*=a/(k+1)
    l=e*(r-(u+t/45)/B)
    h=(e+2*t)*(r+F(1,10**19)-u/B)
    assert 0<l<h and h-l<F(1,10**17)
    return l,h


def gram(n,M):
    v=[M]
    even=F(1)
    for k in range(n):
        v.extend([0,(even-J*v[-1])/B])
        even*=2*k+1
    H=[[1],[0,1]]
    for k in range(1,n):
        y=[0]+H[-1]
        for i,a in enumerate(H[-2]):
            y[i]-=k*a
        H.append(y)
    return [[sum(a*c*v[i+j] for i,a in enumerate(H[p])
                 for j,c in enumerate(H[q]) if a and c) for q in range(1,n+1)]
                 for p in range(1,n+1)]


def positive(G,t):
    # Congruence removes square roots and an exact Schur test proves the sign.
    n=len(G)
    A=[[-v for v in row] for row in G]
    for k in range(n):
        A[k][k]+=t*factorial(k)/(B*J**k)
    for i in range(n):
        if A[i][i]<=0:
            return False
        for k in range(i+1,n):
            if A[k][i]:
                a=A[k][i]/A[i][i]
                for j in range(i+1,n):
                    A[k][j]-=a*A[i][j]
    return True


def verify():
    m0,m1=integral()
    adjust=F(50,10**15)
    out=[]
    for n in [1,3,6,10,14,18]:
        # The Rayleigh numerator changes affinely in M. In each parity
        # the matrix variation is rank one with a fixed sign.
        lower=F(0)
        upper=F(1)
        G=gram(n,m0)
        H=gram(n,m1)
        for k in range(36):
            t=(lower+upper)/2
            if positive(G,t):
                upper=t
            else:
                lower=t
        guard=F(1,10**12)
        assert positive(H,upper+guard) and not positive(H,lower-guard)
        # Lower test uses odd indices only and the worse endpoint for them.
        ids=list(range(0,n,2))
        odd=[[x if i in ids and j in ids else 0 for j,x in enumerate(row)]
             for i,row in enumerate(H)]
        assert not positive(odd,lower-guard)
        tail=B*(n+1)*J**(n-1)
        out.append(dict(terms=n,finite_low=float(lower-guard-adjust),
                        finite_high=float(upper+guard+adjust),tail=float(tail),
                        all_high=float(min(upper+guard+adjust+tail,F(1)))))
    print(out)
    save("remains-bounds",out)


if __name__=="__main__":
    verify()
