"""42P. Opposite charges at the two endpoints of a random geodesic."""
from math import pi,log,cos,exp,ceil,sqrt
import numpy as np
import mpmath as mp
from common import save

A=4*log(2)/pi
OMEGA=2/sqrt(A)


def unit(n):
    x,w=np.polynomial.legendre.leggauss(n)
    return .5*(1+x),.5*w


def segment(a,b,n):
    # Ordered pairs of times on the same slope, opposite slopes and exterior.
    x,w=unit(n)
    def loss(z):
        return 2*np.sin(a*b*z/2)**2
    same=2*w@((1-x)*loss(x)/x**2)
    cross=2*w@(loss(x[:,None]*(1-x[None,:]))/(x[:,None]*(1+x[None,:])**2))@w
    outside=2*w@(loss(x)*(1/x+1/(2-x)))
    return -(same+cross+outside)/(pi*a*a)


def rho(x):
    return 2/x**2+1/x+1/(2-x)


def projected(a,b,cut=0.):
    x,w=unit(80)
    r=cut+(1-cut)*x
    return -(1-cut)*w@(2*np.sin(a*b*r/2)**2*rho(r))/(pi*a*a)


def analytic(a,b):
    # Moment series, integrated by the recurrence for the rational kernel.
    with mp.workdps(72):
        s=mp.mpf(0)
        k=mp.log(2)
        for j in range(1,101):
            k=2*k-1/mp.mpf(j)
            if j%2==0:
                moment=2/mp.mpf(j-1)+1/mp.mpf(j)+k
                s+=(-1)**(j//2)*(mp.mpf(a)*b)**j/mp.factorial(j)*moment
        return float(s/(mp.pi*a*a))


def controls():
    rows=[]
    for a in (1.,.25,.0625,1.7):
        for b in (.4,1.,OMEGA,3.7):
            ref=analytic(a,b)
            for n in (4,8,16,32,64):
                d=segment(a,b,n)
                rows.append(dict(a=a,b=b,n=n,endpoint_log=d,projected_log=projected(a,b),
                        series_log=ref,error=d-ref,expectation=exp(ref),gaussian=exp(-A*b*b/2)))
            assert abs(d-ref)<1.e-6 and abs(projected(a,b)-ref)<1.e-10
    save("chords-data",rows)


def gram(n):
    # K for separate positive-time tents and their mirrors. Their heights
    # already include the characteristic frequencies.
    profiles=[(2.,1.,1.),(2.,1.,-1.),(3.,.4,2.),(1.5,.32,.9),(4.3,.8,-1.6)]
    x,w=unit(n)
    axis=np.r_[x-1,1-x]
    w=np.tile(w,2)
    def feature(row):
        center,width,height=row
        return center+width*axis,width*w,height*(1-abs(axis))
    S,C,D=[np.zeros((len(profiles),len(profiles))) for _ in range(3)]
    for i,p in enumerate(profiles):
        t,wt,h=feature(p)
        for j,q in enumerate(profiles):
            z,wz,g=feature(q)
            K=np.outer(wt,wz)/(pi*(t[:,None]+z[None,:])**2)
            S[i,j]=np.sin(h)@K@np.sin(g)
            C[i,j]=(1-np.cos(h))@K@(1-np.cos(g))
            D[i,j]=np.sum(K*(np.cos(h[:,None]-g[None,:])-np.cos(h[:,None])-np.cos(g[None,:])+1))
    assert all(np.max(abs(matrix-matrix.T))<1.e-12 for matrix in (S,C,D))
    return S,C,D


def reflection():
    rows=[]
    for n in (4,8,16,32,64):
        S,C,D=gram(n)
        expkernel=np.expm1(S+C)
        wrong=np.expm1(C-S)
        # normalized exponentials minus vacuum
        minimum=lambda k:np.linalg.eigvalsh(k).min()
        assert minimum(expkernel)>-1.e-12 and minimum(wrong)<-.001
        rows.append(dict(n=n,identity_error=np.max(abs(D-S-C)),sin_min=minimum(S),
                         cos_min=minimum(C),min_correct=minimum(expkernel),
                         min_wrong=minimum(wrong),wrong_first=wrong[0,0],
                         wide_sin=S[0,0],wide_cos=C[0,0],wide_total=expkernel[0,0]))
    save("chords-reflection",rows)


def simulated(rng,n,eps):
    # Exact finite compound process by superposition of three intensity terms.
    out=np.zeros(n)
    for rate,convert in (
          (2*(1/eps-1),lambda x:1/(1+(1/eps-1)*x)),
          (-log(eps),lambda x:eps**x),
          (log(2-eps),lambda x:2-(2-eps)**x)):
        for lo in range(0,n,1000):
            m=min(n-lo,1000)
            sizes=rng.poisson(rate/pi,m)
            r=convert(rng.random(sizes.sum()))
            r*=2*rng.integers(2,size=len(r))-1
            out[lo:lo+m]+=np.bincount(np.repeat(np.arange(m),sizes),r,minlength=m)
    return out


def sampling():
    rng=np.random.default_rng(4211)
    rows=[]
    for eps in (.03,.01,.003):
        x=simulated(rng,100000,eps)
        c=np.cos(OMEGA*x)
        se=c.std(ddof=1)/sqrt(len(x))
        finite=exp(projected(1.,OMEGA,eps))
        full=exp(analytic(1.,OMEGA))
        lost=4*log(2/(2-eps))/pi
        rows.append(dict(epsilon=eps,trials=len(x),variance=x.var(),target=A-lost,
                        measured=c.mean(),se=se,z=(c.mean()-finite)/se,cutoff_prediction=finite,
                        full_prediction=full,cutoff_bias=finite-full))
    save("chords-sampling",rows)
    margin=(full-exp(-2))/2-.005
    save("chords-test",[dict(blank=exp(-2),alternative=full,threshold=(full+exp(-2))/2,
                             margin=margin,n=ceil(2*log(100)/margin**2) if margin>0 else "ambiguous")])


if __name__=="__main__":
    controls()
    reflection()
    sampling()
