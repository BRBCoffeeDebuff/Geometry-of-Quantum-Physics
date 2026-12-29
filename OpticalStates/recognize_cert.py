"""39U. Certify a finite readout, its dual bound and an infinite thermal tail."""
from fractions import Fraction as F
from math import isqrt
from common import read,save
from matched_cert import lo,hi

Z=10**16
U=10**14
L=10**12


def root(x):
    t=10**35
    r=isqrt(x.numerator*t*t//x.denominator)
    return F(r,t),F(r+1,t)


def specs(n):
    w=root(1+35/(2*hi))[0],root(1+35/(2*lo))[1]
    b=96*lo**2/1225,96*hi**2/1225
    q=[(x-1)/(x+1) for x in w]
    t=b[0]/w[1],b[1]/w[0]
    assert 0<q[0]<q[1]<1 and 0<b[0]<b[1]<1
    ps=[((1-q[1])*q[0]**j,(1-q[0])*q[1]**j) for j in range(n)]
    def approx(low,high):
        z=int(low*Z)
        assert F(z,Z)<=low<=high<=F(z+2,Z)
        return z
    p=[approx(*pair) for pair in ps]
    a=[approx(x*(1-b[1]+t[0]*(2*j+1)),y*(1-b[0]+t[1]*(2*j+1)))
       for j,(x,y) in enumerate(ps)]
    def off(j):
        r=root(F((j+1)*(j+2)))
        return ps[j][0]*q[0]*t[0]*r[0],ps[j][1]*q[1]*t[1]*r[1]
    h=[approx(*off(j)) for j in range(n-2)]
    tail=q[1]**n*(1+2*n*t[1])+2*sum(off(j)[1] for j in [n-2,n-1])
    return p,a,h,tail


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def position(power):
    # Threshold in units of 10^-10. Prove the bracket using two Taylor integrals.
    base={2:25758293035,4:38905918864,6:48916384756}[power]
    d=F(1,10**power)
    limits=[]
    for j in (base,base+1):
        x=F(j,10**10)
        term=F(1)
        a=z=F(0)
        for k in range(100):
            z+=term
            a+=x*term/(2*k+1)
            term*=-x*x/(2*(k+1))
        # Degree 99 below the exponential, degree 100 above.
        h=1/root(2*lo)[0]
        l=1/root(2*hi)[1]
        if j==base:
            assert 1-2*h*(a+x*term/201)>d
        else:
            assert 1-2*l*a<d
        beta=96*lo**2/1225,96*hi**2/1225
        eta=beta[0]*35/(35+2*hi),beta[1]*35/(35+2*lo)
        limits.append((d+2*eta[0]*x*l*z,d+2*eta[1]*x*h*(z+term)))
    return limits[1][0],limits[0][1]


def certify():
    saved=read("recognize-basis")
    rows=[]
    for key in sorted(set(x["power"] for x in saved)):
        r=[x for x in saved if x["power"]==key]
        d=F(1,10**int(key))
        n=len(r)
        s=int(r[0]["slope"])
        assert s>0 and all(int(x["slope"])==s for x in r)
        c=F(s,L)
        col=[[int(x[f"c{i}"]) for i in range(n)] for x in r]
        delta=F(max(sum(abs(dot(x,y)-(U*U if i==j else 0)) for j,y in enumerate(col))
                    for i,x in enumerate(col)),U**2)
        assert delta<F(1,10**10)
        p,a,h,tail=specs(n)
        dark=hit=diag=other=0
        for j,x in enumerate(col):
            px=[u*v for u,v in zip(p,x)]
            ax=[u*v for u,v in zip(a,x)]
            for k,z in enumerate(h):
                ax[k]+=z*x[k+2]
                ax[k+2]+=z*x[k]
            if int(r[j]["take"]):
                dark+=dot(px,x)
                hit+=dot(ax,x)
            v=[L*aa-s*pp for aa,pp in zip(ax,px)]
            diag+=max(0,dot(v,x))
            other+=sum(abs(dot(v,y)) for k,y in enumerate(col) if k!=j)
        f=F(1,Z*U*U)/(1+delta)
        dark_hi=dark*f+F(2*n,Z)
        hit_lo=hit*f-F(6*n,Z)
        thinning=min(F(1),d/dark_hi)
        low=hit_lo*thinning
        dual=(1+delta)*F(diag+other,L*Z*U*U)
        noise=delta*(2+delta)*(1+c)+(1+delta)**2*(F(6*n,Z)+c*F(2*n,Z))
        high=c*d+dual+noise+tail
        assert 0<low<=high and high-low<F(1,10**8)
        pl,pu=position(int(key))
        assert pu<low
        rows.append(dict(power=int(key),position_min=float(pl),position_max=float(pu),lower=float(low),upper=float(high),dark_upper=float(dark_hi),
                         thinning=float(thinning),slope=float(c),defect=float(delta),
                         noise=float(noise),tail=float(tail),width=float(high-low)))
        print(rows[-1])
    save("recognize-bounds",rows)


if __name__=="__main__":
    certify()
