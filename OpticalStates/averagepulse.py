"""An arbitrary input law, independent copies, vacuum attenuation and a count test."""
import numpy as np
from scipy.special import ndtr,ndtri
from scipy.stats import norm,ncx2,poisson,beta,binom
from scipy.integrate import quad
from common import save

rng=np.random.default_rng(55702)
rows=[]
x0=poisson.sf(1,.04)
y0=poisson.sf(1,.84)
c=-ndtri(x0)


def put(case,n,d,L,x,y,u,v,w="",s="",m=""):
    rows.append(dict(case=case,copies=n,norm=d,trace=L,level=x,target=y,
                     value=u,reference=v,extra=w,se=s,trials=m))


def ball(m,R,sd):
    # Gaussian centered at the origin integrated over a disk centered at (m,0).
    # Use the transverse coordinate, integrating out the axial one.
    def f(t):
        z=np.sqrt(max(0.,R**2-(sd*t)**2))
        return 2*norm.pdf(t)*(ndtr((z-m)/sd)-ndtr((-z-m)/sd))
    return quad(f,0.,min(R/sd,11.),epsabs=1e-12,epsrel=1e-11,limit=220)[0]


def upper(n,d,L,x,y,case):
    var=1-1/n
    R=np.sqrt(ncx2.ppf(x,2,(n*d)**2))
    H=ncx2.cdf(R**2/var,2,((n-1)*d)**2/var)
    assert abs(ball(n*d,R,1.)-x)<1e-7
    assert abs(ball((n-1)*d,R,np.sqrt(var))-H)<1e-7
    z=H+norm.pdf(1)*L/(n-1)
    q=ndtr(ndtri(x)+d)/var+norm.pdf(1)*L/(n-1)
    put(case,n,d,L,x,y,z,H,q,R)
    return z,R


def discrete(n,p,shared,scale=1.):
    l=np.sqrt(p/(1-p))
    j=1 if shared else n
    k=np.arange(j+1)
    a=2-l+(l+1/l)*k/j
    return binom.pmf(k,j,p)@ndtr((a-c)/(scale*np.sqrt(1-1/n)))


def simulate(n,p,shared,scale,case):
    val=discrete(n,p,shared,scale)
    for m in [10000,140000]:
        k=1 if shared else n
        sig=(rng.random((k,m))<p).mean(axis=0)
        a=2.+(sig-p)/np.sqrt(p*(1-p))
        # An independent second coordinate is standard normal and is ignored here.
        z=a+scale*np.sqrt(1-1/n)*rng.normal(size=m)
        r=(z>c).mean()
        se=np.sqrt(val*(1-val)/m)
        assert abs(r-val)<6*se+5/m
        put(case,n,2.,2.,x0,y0,r,val,p,se,m)
    return val


def main():
    m=200000
    x=beta.ppf(.998,157,m-156)+.00005
    y=beta.ppf(.002,41131,m-41131+1)-.003
    for n in range(2,33):
        B,R=upper(n,2.,2.,x0,y0,"ideal")
        U,_=upper(n,2.02,2.2,x,y,"calibrated")
        # Simplified quantum bound given independent sources with mean amplitude
        # fixed to one and at most 0.001 excess mean photon number per input.
        put("imperfect",n,2.,2.,x0,y0,max(0.,y0-np.sqrt(.001/n)),U)
        if n<=10:
            assert (B<y0)==(n>=6) and (U<y)==(n>=9)
        for p in [.21,.30,.0002]:
            q=discrete(n,p,False)
            assert q<=B+1e-10
            put("inputs",n,2.,2.,x0,y0,q,discrete(n,p,True),p)
        if n not in [2,3,5,8,16,32]:
            continue
        # A genuine two-dimensional reader, the likelihood-ratio disk.
        for m0 in [12000,150000]:
            for mode,shift,sd,v in [("disk_blank",0.,1.,x0),
                                      ("disk_base",2.,np.sqrt(1-1/n),ball((n-1)*2,R,np.sqrt(1-1/n)))]:
                g=sd*rng.normal(size=(2,m0))
                g[0]+=shift-n*2
                r=(np.sum(g*g,axis=0)<=R**2).mean()
                se=np.sqrt(v*(1-v)/m0)
                put(mode,n,2.,2.,x0,y0,r,v,R,se,m0)
                assert abs(r-v)<6*se+5/m0
        simulate(n,.21,False,1.,"independent")
        simulate(n,.0002,False,1.,"rare")
        h=simulate(n,.30,True,1.,"shared")
        if n>=8:
            assert h>B
        # Different ancilla for pulse and blank, deliberately violating calibration.
        h=simulate(n,.21,False,1.8,"wrong_blank")
        if n>=8:
            assert h>B
    # A two-sided reader at the origin attains the universal Hessian constant.
    for t in [.1,.01,.001]:
        diff=(ndtr(-1+t)+ndtr(-1-t)-2*ndtr(-1))/t**2
        assert diff>norm.pdf(1)/2 and abs(diff-norm.pdf(1))<t*t
        put("curvature",0,0.,1.,2*ndtr(-1),0.,diff,norm.pdf(1),t)
    u=16
    put("bypass",u,2.,2.,x0,y0,.21,y0)
    for m0 in [10000,160000]:
        # Coherent preparation through passive network, then actual binomial loss.
        row=np.r_[np.ones(u)/u,np.sqrt(1-1/u)]
        assert abs(row@row-1)<1e-12
        amp=row@np.r_[np.ones(u),0.]
        clicks=rng.binomial(rng.poisson(amp**2,size=m0),.8)+rng.poisson(.04,size=m0)
        se=np.sqrt(y0*(1-y0)/m0)
        r=(clicks>=2).mean()
        put("coherent",u,2.,2.,x0,y0,r,y0,amp,se,m0)
        assert abs(r-y0)<6*se
    save("averagepulse-data",rows)
    print(len(rows),x,y)


if __name__=="__main__":
    main()
