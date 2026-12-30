"""46A. What an empty-versus-occupied filter leaves in the field."""
from math import exp, sqrt, pi
import numpy as np
from scipy.stats import poisson
from scipy.linalg import expm
from common import save


def exact(x,g,eta):
    # Matrix element of a displaced inefficient no-click operator.
    def quiet(a,b):
        return np.exp(a.conjugate()*b-(abs(a)**2+abs(b)**2)/2
                      -eta*(a-g).conjugate()*(b-g))
    c=exp(-abs(x)**2/2)
    return (quiet(x,x)-2*c*quiet(x,0.).real+c*c*quiet(0.,0.)).real


def vec(x,n):
    v=[exp(-abs(x)**2/2)]
    for j in range(1,n+1):
        v.append(x*v[-1]/sqrt(j))
    v[0]=0.
    return np.array(v,complex)


def matrix(x,g,eta,n):
    a=np.diag(np.sqrt(np.arange(1,n+1)),1)
    D=expm(-g*a.T+g.conjugate()*a)
    w=(1-eta)**np.arange(n+1)
    v=vec(x,n)
    even=v.copy()
    even[1::2]=0.
    def test(f):
        return float(w@abs(D@f)**2)
    return test(v),test(even)+test(v-even),float((w@abs(D)**2)@abs(v)**2)


def scan():
    rows=[]
    cuts=[]
    for t in (.01,.37,1.,2.3,6.):
        for eta in (.8,.9,1.):
            for angle in (0.,pi/2,pi):
                x=sqrt(t)
                g=x*np.exp(1j*angle)
                d=exact(x,g,eta)
                a=.5*(d+exact(-x,g,eta))
                for n in (12,32,64,112):
                    m,p,deph=matrix(x,g,eta,n)
                    err=max(abs(d-m),abs(a-p))
                    cuts.append(dict(t=t,eta=eta,angle=angle,cut=n,input_tail=poisson.sf(n,t),
                                     error=err,resolved=deph))
                    if n==112:
                        assert err<1.e-9
                        rows.append(dict(t=t,eta=eta,angle=angle,flag=1-exp(-t),
                                         ideal=d,parity=a,resolved=deph,matrix=m,error=err))
    save("keepwave-data",rows)
    save("keepwave-cut",cuts)


def span(u,r):
    a=sqrt(u*r)
    b=sqrt((1-u)*(1-r))
    return max(0.,a-b)**2,(a+b)**2


def check():
    rng=np.random.default_rng(4601)
    rows=[]
    for n,rank in ((4,1),(6,2),(9,5),(25,1)):
        gap1=gap2=gap3=0.
        for _ in range(800):
            def rand(shape):
                z=rng.normal(size=shape)+1j*rng.normal(size=shape)
                return z/np.linalg.norm(z)
            f,g=rand(n),rand(n)
            p=abs(f[0])**2
            q=1-p
            r0=1-abs(g[0])**2
            v,w=f[1:]/sqrt(q),g[1:]/sqrt(r0)
            r=abs(np.vdot(v,w))**2
            h=rng.uniform(.01,1)
            # Independently generated output with no surviving vacuum.
            Z=rand((n-1,rank))
            prob=lambda x: np.linalg.norm(x.conj()@Z)**2
            u=prob(f[1:])/q
            l,b=span(u,r)
            c=prob(g[1:])/r0
            gap1=max(gap1,l-c,c-b)
            # Allow a coherent component in the empty sector.
            Y=rand((n,rank))
            test=lambda x: h*np.linalg.norm(x.conj()@Y)**2
            d=test(f)
            vac=h*np.linalg.norm(Y[0,:])**2
            lower=max(0.,sqrt(d)-sqrt(p*vac))**2/q
            gap2=max(gap2,lower-test(np.r_[0,v]))
            gap3=max(gap3,abs(test(g)-h*r*r0)-sqrt(h*max(0.,h-lower)))
        assert max(gap1,gap2,gap3)<1.e-9
        rows.append(dict(dimension=n,rank=rank,trials=800,interval=gap1,
                         leakage=gap2,cross=gap3))
    save("keepwave-matrix",rows)
    rows=[]
    for u in (0.,.03,.4,.8,.98,.9999,1.):
        for r in (0.,.05,.4,.8,1.):
            lo,hi=span(u,r)
            m=np.array([sqrt(r),sqrt(1-r),0.])
            y=sqrt(1-u)
            left=-y if r==1 else -min(y,sqrt(r*u/(1-r)))
            low=m@np.array([sqrt(u),left,sqrt(max(0.,1-u-left*left))])
            high=m@np.array([sqrt(u),y,0.])
            assert abs(low**2-lo)<1.e-10 and abs(high**2-hi)<1.e-10
            rows.append(dict(u=u,r=r,lower=lo,upper=hi,realized_low=low**2,realized_high=high**2))
    save("keepwave-span",rows)


def design():
    rows=[]
    for t in np.linspace(.01,3,300):
        x=sqrt(t)
        for eta in (.8,1.):
            d=exact(x,x,eta)-exact(x,-x,eta)
            a=exp(-2*eta*t)
            assert abs(d-(1-a)*(1+a-2*exp(-t)))<1.e-10
            rows.append(dict(t=t,eta=eta,contrast=d))
    save("keepwave-scan",rows)
    # Common eta and t under both signs, model dark probability at most .001.
    low=.999*(1-exp(-2*.8*.98))*(1+exp(-2*.9*1.02)-2*exp(-.98))
    cut=.16
    save("keepwave-test",[dict(n=n,total=2*n,low=low,cut=cut,
           false=exp(-n*(cut-.02)**2),miss=exp(-n*(low-.02-cut)**2))
           for n in (180,220,240,260,300)])


if __name__=="__main__":
    scan()
    check()
    design()
