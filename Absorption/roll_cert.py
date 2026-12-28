"""30G proof checker. Verify the continuum dual for the full raised cosine at W=3/4.
Integer fixed point trigonometry and exact fractions. No fitted witness or solver.
"""
from fractions import Fraction as F
from math import factorial,isqrt

M=16384             # x cells per unit energy
K=1024              # clock cells per unit energy
S=10**20
P=F(3141592653589793238462643383279,10**30)
A=3*M//8
HALF=M+A
Q=30518             # center of a rational bracket for the endpoint population
DEN=100000


def angles():
    def atan(t):
        v=[(-1)**j*t**(2*j+1)/(2*j+1) for j in range(26)]
        return sum(v),sum(v[:-1])
    a,b=atan(F(1,5))
    c,d=atan(F(1,239))
    assert P<=16*a-4*d<=16*b-4*c<=P+F(1,10**30)
    t=P/(2*M)
    assert t<F(1,1000) and t**13/factorial(13)<F(1,10**30)
    C=int(S*sum((-1)**(i//2)*t**i/factorial(i) for i in range(0,13,2)))
    B=int(S*sum((-1)**(i//2)*t**i/factorial(i) for i in range(1,13,2)))
    vals=[(S,0)]
    x,y=S,0
    for _ in range(2*HALF):
        x,y=(C*x-B*y)//S,(B*x+C*y)//S
        assert x*x+y*y<=4*S*S
        vals.append((x,y))
    assert F(8*2*HALF,S)<F(4,10**15)
    return vals


def test(q,T):
    # Each x midpoint has angle index i. Three possible contributions to Z.
    U,V=T[4*A]
    def f(i):
        return (S+T[abs(i)][0])//2 if abs(i)<2*M else 0
    # Cumulative vector integrals of d, d*cos(pi x), d*sin(pi x).
    sums=[0]*6
    snap={}
    total=0
    smallest=S
    for j in range(-HALF,HALF):
        if j%(M//K)==0:
            snap[j]=sums.copy()
        i=2*j+1
        lo,mid,hi=f(i+2*A),f(i),f(i-2*A)
        x=((DEN-2*q)*mid*S+q*(lo+hi)*U)//(DEN*S)
        y=q*(hi-lo)*V//(DEN*S)
        length=isqrt(x*x+y*y)
        total+=length
        if abs(i)<2*M:
            smallest=min(smallest,length)
            dx,dy=x*S//length,y*S//length
        else:
            # Only one clock endpoint fits. Use its direction even near vanishing weights.
            dx,dy=U,(V if i>0 else -V)
        C,B=T[abs(i)]
        if i<0:
            B=-B
        for m,r in enumerate((dx*S,dy*S,dx*C,dy*C,dx*B,dy*B)):
            sums[m]+=r
    snap[HALF]=sums
    # Lipschitz bound from midpoints plus roundoff. One more 0.00016 covers
    # the full p bracket starting from any one of its three sampled p values.
    assert F(smallest,S)-F(2,2*M)-F(1,10**12)-F(16,100000)>F(7,100)
    def at(t):
        i=t*(M//K)
        v=[F(b-a,M*S*S) for a,b in zip(snap[i-M],snap[i+M])]
        c,s=(F(z,S) for z in T[2*i])
        u,w=(F(z,S) for z in T[4*i])
        def comp(j):
            h=c*v[2+j]+s*v[4+j]
            return (v[j]+h)/2,P*(c*v[4+j]-s*v[2+j])/2,-P**2*h/2
        x,r,b=comp(0)
        y,l,m=comp(1)
        g=u*x+w*y
        return g,2*P*(u*y-w*x)+u*r+w*l,-4*P**2*g+4*P*(u*l-w*r)+u*b+w*m
    g0=at(0)[0]
    margin=at(3*K//8)[0]-g0
    if q!=Q:
        return margin
    curve=[at(t) for t in range(3*K//8+1)]
    left=min(v[2] for v in curve[:K//16+1])
    middle=min(v[0]-g0 for v in curve[K//16:5*K//16+1])
    right=max(v[1] for v in curve[5*K//16:])
    assert left>4 and middle>F(1,100) and right<-F(3,5)
    success=1-F(total,M*S)
    return margin,left,middle,right,success


def verify():
    T=angles()
    lo,hi=test(Q-2,T),test(Q+2,T)
    m,c,g,s,v=test(Q,T)
    # Midpoint quadrature plus fixed-point errors for g, g', g'' at a mesh site.
    eps=(F(1,10**6),F(1,10**5),F(1,10000))
    for err,C in zip(eps,(2400,23000,210000)):
        assert F(2*C,24*M*M)+F(1,10**8)<err
    assert lo+2*eps[0]<0<hi-2*eps[0]
    # Uniform change of d when p varies by at most .00002.
    eta=F(4*2,100000)/F(7,100)
    assert c-eps[2]-72*eta-F(650,K)>0
    assert g-2*eps[0]-2*eta-F(72,8*K*K)>0
    assert s+eps[1]+9*eta+F(72,K)<0
    # Bound the feasible value and the extra improvement possible at the root.
    err=F(11,4)*45/(24*M*M)+F(1,10**12)
    gap=2*(abs(m)+2*eps[0])*F(2,100000)
    assert v-err>F(6599871,10**7) and v+err+gap<F(6599873,10**7)
    return dict(left_bracket=float(lo),right_bracket=float(hi),center_gap=float(m),
                curvature_min=float(c),middle_min=float(g),slope_max=float(s),
                approx_success=float(v),integration_bound=float(err),root_gain_bound=float(gap))


if __name__=="__main__":
    print(verify())
