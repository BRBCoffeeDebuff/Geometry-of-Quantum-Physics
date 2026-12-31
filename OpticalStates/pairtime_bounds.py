"""40P. Rational two-sided certificates for the continuum operator norms."""
from fractions import Fraction as F
from math import comb, factorial, lcm
from common import save

M=30
N=2*M+1
PI=F(3141592653589793,10**15)
ERR=F(1,10**10)


def atan_pair(d):
    x=sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(24))
    return x,x+F(1,49*d**49)


def arithmetic():
    a,b=atan_pair(5)
    c,d=atan_pair(239)
    assert PI<16*a-4*d<16*b-4*c<PI+F(1,10**15)
    R=F(14014,1000)
    assert R**(N+2)/factorial(N+2)/3+R*F(1,9*10**15)<ERR


def integers(values):
    scale=lcm(*(x.denominator for x in values))
    return scale,[x.numerator*(scale//x.denominator) for x in values]


def coefficients(bands):
    def moment(b,k):
        lo=F(999*b,1000)
        hi=F(1001*b,1000)
        return (hi**(k+1)-lo**(k+1))/((hi-lo)*(k+1))
    v=[]
    for j in range(M+1):
        m=sum(moment(b,2*j+1) for b in bands)/len(bands)
        v.append((-1)**j*m/(PI*4**j*factorial(2*j+1)))
    scale,t=integers(v)
    return scale,[[(-1)**j*t[(i+j)//2]*comb(i+j,j) if i+j<N and (i+j)%2==0 else 0
                  for j in range(N)] for i in range(N)]


def gram(L,a):
    lo=2*a-F(11,10)
    hi=2*a-F(9,10)
    v=[]
    for k in range(1,2*N):
        all_mass=F(1-(-1)**k,2*k)
        pmass=(hi**k-lo**k)/(2*k)
        v.append(all_mass/L+pmass/(L*(L-1)))
    scale,t=integers(v)
    return scale,[t[i:i+N] for i in range(N)]


def test(L,a,C,upper):
    # Test strict positivity with lower Schur bounds, or prove a negative
    # direction with upper Schur bounds. Each rounded cell costs <1.
    dc,c=C
    db,b=gram(L,a)
    bc=[[sum(x*y for x,y in zip(row,col)) for col in c] for row in b]
    d=[[db*dc*b[i][j]-sum(x*y for x,y in zip(row,col))
        for j,col in enumerate(b)] for i,row in enumerate(bc)]
    pad=-N if upper else N
    for k in range(N):
        t=d[k][k]
        if t<=0:
            assert not upper and t<0
            return k
        for i in range(k+1,N):
            for j in range(i,N):
                d[i][j]-=(d[k][i]*d[k][j])//t
            d[i][i]+=pad
    assert upper
    return N


def certify(bands,a,estimate):
    c=coefficients(bands)
    base=F(round(float(estimate)*10**7),10**7)
    low=base-F(2,10**7)
    high=base+F(2,10**7)
    assert 1<low and all(0<b<=14 for b in bands) and F(1,20)<a<F(19,20)
    k=test(low,a,c,False)
    test(high,a,c,True)
    return dict(case="+".join(map(str,bands)),a=float(a),degree=N-1,
                below=float(low-ERR),above=float(high+ERR),negative_pivot=k,
                positive_pivots=N)


def certificates():
    arithmetic()
    out=[]
    for setting,estimate in [((2,),1.1161406081),((14,),1.6368201721),
                              ((2,14),1.3371786198),((6,),1.4052145175)]:
        out.append(certify(setting,F(2,5),estimate))
    save("pairtime-bounds",out)
    return out


if __name__=="__main__":
    certificates()
