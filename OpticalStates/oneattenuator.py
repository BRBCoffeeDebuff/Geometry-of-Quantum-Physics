"""One attenuator, a hidden angle or sign, and an arbitrary positive event reader."""
import numpy as np
from scipy.special import gammaincc,ndtr
from scipy.stats import norm,chi2,ncx2,poisson,beta
from scipy.optimize import minimize_scalar
from common import save

rng=np.random.default_rng(55703)
rows=[]
goal=1-.99*np.exp(-.2)


def put(case,m,k,t,E,x,u,v,w="",a="",b=""):
    rows.append(dict(case=case,dimension=m,orbit=k,t=t,energy=E,blank=x,
                     value=u,reference=v,extra=w,se=a,trials=b))


def ceiling(m,k,t,E,x):
    a=x/(1-t)**(m/2)
    if a>=1.:
        return 1.,a,0,0.
    r=chi2.isf(a,k)
    j=np.arange(1,65)
    slopes=(gammaincc(j+k/2,r/2)-a)/j
    assert max(slopes)>1./65
    J=j[slopes.argmax()]
    return min(1.,a+max(slopes)*E*t/(2*(1-t))),a,J,max(slopes)


def compare(m,k,t,E,x,case):
    z,a,j,B=ceiling(m,k,t,E,x)
    r=chi2.isf(a,k)
    def slope(u):
        return (ncx2.sf(r,k,2*u)-a)/u
    opt=minimize_scalar(lambda u:-slope(u),bounds=(1e-6,25),method="bounded")
    sharp=a-opt.fun*E*t/(2*(1-t))
    put(case,m,k,t,E,x,z,sharp,j,a,B)
    assert sharp<=z+1e-7
    return z


def expansion(k,x):
    r=chi2.isf(x,k)
    j=np.arange(251)
    terms=gammaincc(j+k/2,r/2)
    for u in np.r_[np.linspace(0,10,41),25.,50.]:
        s=poisson.pmf(j,u)@terms
        ref=ncx2.sf(r,k,2*u)
        assert abs(s-ref)<1e-7 and poisson.sf(j[-1],u)<1e-12
        if k==1:
            assert abs(s-ndtr(np.sqrt(2*u)-np.sqrt(r))-ndtr(-np.sqrt(2*u)-np.sqrt(r)))<1e-7
        put("series",2,k,.125,14*u,x,s,ref,u)


def trials(k,t=.125,E=10.,x=.01):
    # Fixed reader calibrated under the full blank: projection tails or outer disk.
    crit=chi2.isf(x,k)
    for p in [1.,.12,.001]:
        rate=(1-p)*chi2.sf(crit/(1-t),k)+p*ncx2.sf(crit/(1-t),k,t*E/((1-t)*p))
        assert rate<ceiling(2,k,t,E,x)[0]
        for n in (12000,180000):
            a=(rng.random(n)<p)*np.sqrt(E/p)
            angle=rng.integers(0,2,n)*np.pi if k==1 else rng.random(n)*2*np.pi
            point=a*np.array([np.cos(angle),np.sin(angle)])
            g=rng.normal(size=point.shape)
            for tag,h,q in [("pulse",point,rate),("blank",rng.normal(size=point.shape),x)]:
                z=np.sqrt(t)*h+np.sqrt(1-t)*g
                obs=(np.sum(z[:k]**2,axis=0)>crit).mean()
                se=np.sqrt(q*(1-q)/n)
                assert abs(obs-q)<6*se+5/n
                put(tag,2,k,t,E,x,obs,q,p,se,n)


def main():
    for k in [1,2]:
        expansion(k,.01/.875)
        trials(k)
        for t in np.linspace(.01,.55,55):
            # Incident coherent mean photon number 0.25/t, plus vacuum variance.
            compare(2,k,t,1/t+2,.01,"curve")
        for m in range(2,22,2):
            compare(m,k,.125,m+8.,.01,"modes")
        z=compare(2,k,.13,11.,.012,"allowance")
        assert z<.162
        for m in [2,10,20]:
            for t in [.125,.025,.005]:
                z=ceiling(m,k,t,1/t+m,.01)[0]
                put("restore",m,k,t,1/t+m,.01,z,goal)
        # Exposing the sign or phase makes the one-sided test possible.
        t,E,x=.001,90.,.01
        leaked=ndtr((np.sqrt(t*E)-norm.isf(x))/np.sqrt(1-t))
        z=ceiling(2,k,t,E,x)[0]
        assert leaked>z
        put("leak",2,k,t,E,x,leaked,z)
    m=50000
    x=beta.ppf(.998,501,m-500)+.0004
    y=beta.ppf(.002,9473,m-9473+1)-.003
    assert x<.012 and y>.181
    put("design",2,2,.13,11.,x,y,ceiling(2,2,.13,11.,.012)[0],goal,"",m)
    for n in [10000,150000]:
        incident=rng.poisson(2.,n)
        out=rng.binomial(incident,.125)
        success=rng.binomial(out,.8)
        obs=((success>0)|(rng.random(n)<.01)).mean()
        se=np.sqrt(goal*(1-goal)/n)
        assert abs(obs-goal)<6*se
        put("coherent",2,2,.125,10.,.01,obs,goal,"",se,n)
    save("oneattenuator-data",rows)
    print(len(rows),rows[-3])


if __name__=="__main__":
    main()
