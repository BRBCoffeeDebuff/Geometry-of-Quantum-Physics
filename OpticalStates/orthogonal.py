"""A probe line cannot distinguish a prepared state from an unresolved effect."""
from math import exp,expm1,log,sqrt,ceil,sinh
import numpy as np
from scipy.special import i0
from scipy.stats import poisson
from common import save


def probes(s,c):
    v=np.array([sqrt(.7),sqrt(.3)],complex)
    u=np.array([-sqrt(.3),sqrt(.7)],complex)
    w=c*v+sqrt(max(0,1-abs(c)**2))*u
    z=np.array([0*v]+[sqrt(s)*1j**k*x for x in (v,w) for k in range(4)])
    K=np.exp(-np.sum(abs(z[:,None,:]-z[None,:,:])**2,axis=-1))
    coef=np.array([-1]+[exp(s)/8]*8)
    bound=sqrt(coef@K@coef)
    mixed=sinh(s*c.real)**2+sinh(s*c.imag)**2
    direct=sqrt((sinh(s)**2+mixed)/2)
    assert abs(direct-bound)<1e-9
    return v,z,K,coef,bound


def laws():
    rows,ref,limits=[],[],[]
    for t in [.01,.1,.5,1.]:
        p=-expm1(-t)
        for s in [.05,.25,.5,1.,1.5]:
            v,z,K,coef,b=probes(s,0j)
            a=np.sum(abs(z)**2,axis=1)
            r=abs(z@v.conj())**2
            for name,x in [('aligned',r),('unresolved',a)]:
                h=np.exp(-a)*(i0(2*np.sqrt(t*x))-1)/expm1(t)
                f=h[1:5].mean()
                g=h[5:9].mean()
                score=float(coef@h)
                norm=h@np.linalg.solve(K,h)
                lower=(score/b)**2
                assert norm>=lower-1e-9
                for n in [1,2,4,8,16,32]:
                    k=np.arange(1,n+1)
                    lam=poisson.pmf(k,t)/p
                    # Number effect on a product of two coherent waves.
                    vec=np.zeros(len(z))
                    for j,u in enumerate(r):
                        y=max(0,a[j]-u)
                        u1=poisson.pmf(np.arange(n+1),u)
                        u2=poisson.pmf(np.arange(n+1),y)
                        vec[j]=lam@(np.convolve(u1,u2)[1:n+1]
                              if name=='unresolved' else u1[1:]*u2[0])
                    d=k+1 if name=='unresolved' else np.ones_like(k)
                    err=max(abs(vec-h))
                    ref.append(dict(t=t,s=s,model=name,cut=n,error=err,
                                trace=d@lam,norm_square=d@(lam**2),largest=lam.max()))
                    if n==32:
                        assert err<1e-9
                rows.append(dict(t=t,s=s,model=name,flag=p,original=f,
                                orthogonal=g,score=score,ceiling=b,
                                projection_square=norm,linear_square=lower,
                                residual=p*(score-b),targeted=p*g))
            for radius in [0.,.01,.1,.25,.5,.75,.9,.99,1.]:
                for ang in [0.,np.pi/4,np.pi/2]:
                    c=radius*np.exp(1j*ang)
                    _,_,_,_,limit=probes(s,c)
                    limits.append(dict(t=t,s=s,radius=radius,angle=ang,
                                       ceiling=limit,violation=p*(score-limit)))
    save('orthogonal-data',rows)
    save('orthogonal-grid',ref)
    save('orthogonal-angle',limits)
    r=next(x for x in rows if x['t']==.1 and x['s']==1. and x['model']=='unresolved')
    costs=[]
    for variant,width,delta in [('primary',2*(1+exp(1)),r['residual']),
                                ('targeted',1,r['targeted'])]:
        bias=.001
        assert delta>2*bias
        costs.append(dict(test=variant,width=width,gap=delta,cut=delta/2,
                     bias=bias,risk=.01,launches=ceil(log(100)*width**2/(2*(delta/2-bias)**2))))
    save('orthogonal-test',costs)


def copies():
    rows=[]
    # A 50/50 label mixture of opposite coherent waves. The same sign copied
    # into both trials gives vacuum on the difference port. Independent signs
    # give a half weight at mean 2*a plus half weight in vacuum.
    for a in [.1,.5,1.,2.,4.]:
        p=.5*(1+exp(-4*a))
        for n in [4,16,32,64,96]:
            k=np.arange(n+1)
            even_minus_odd=.5+.5*(poisson.pmf(k,2*a)@(-1.)**k)
            if n==96:
                assert abs(even_minus_odd-p)<1e-9
            rows.append(dict(strength=a,cut=n,kernel=p,independent=even_minus_odd,
                             same_sign=1.,error=abs(even_minus_odd-p)))
    save('orthogonal-copies',rows)


if __name__=='__main__':
    laws()
    copies()
