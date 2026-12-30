"""44Z. Local Hermite bound, propagation and holdout budget."""
import numpy as np
from math import pi,exp,ceil,log,sqrt,log1p
from common import save


def weights(r,B):
    beta=(2*pi-B)/4
    assert beta>0
    s=np.sinc(beta*r/pi)
    w=s**4
    dw=4*s**3*(np.cos(beta*r)-s)/r
    return (w-r*dw)/(pi*r)**2,-w/(pi*pi*r)


def budget(m,B,e):
    beta=(2*pi-B)/4
    assert 4*pi/3<=B<2*pi and 0<=e<=.5
    r=np.arange(m)+.5
    a,b=weights(r,B)
    value=2*e*np.sum(abs(a))
    slope=2*B*sqrt(e*(1-e))*np.sum(abs(b))
    tail=2/(pi*pi*beta**4)*(m**-5+(4*beta+B/2)*m**-4/4)
    return dict(value=value,slope=slope,tail=tail,bound=min(1.,value+slope+tail))


def tables():
    save("fewteeth-data",[dict(m=m,B=B,e=e,**budget(m,B,e))
        for m in (2,4,8,12,16,32,64,128,256)
        for B in (4*pi/3,1.5*pi,1.8*pi,1.96*pi)
        for e in (0.,1e-7,1e-5,1e-4,1e-3)])
    result=budget(12,1.5*pi,1e-5)
    print(result)
    assert result["bound"]<.03
    p=4/9-result["bound"]
    q=1/3
    gap=(p-q)/2-.005
    assert gap>0
    rows=[]
    for e_sys in (0.,2.e-6,5.e-6):
        m=ceil(log(.004/24)/log1p(-(1.e-5-e_sys)))
        for n in (1000,2000,3000,5000):
            rows.append(dict(bias_cal=e_sys,per_tone=m,calibration=24*m,n=n,
                             lower=p,other=q,decision=(p+q)/2,margin=gap,
                             calibration_risk=24*exp(m*log1p(-(1.e-5-e_sys))),
                             test_risk=exp(-2*n*gap**2)))
    save("fewteeth-test",rows)


def column(x,offset=0.,section=0.,edge=False):
    # Direct three-arm propagation. Track derivatives by the product rule.
    k=np.arange(3)
    t=2*pi*k/3
    a=np.exp(1j*np.outer(x+offset,t))/sqrt(3)
    mat=np.exp(-1j*np.outer(k,t))/sqrt(3)
    h=a@mat
    dh=(1j*t*a)@mat
    if edge:
        s=np.array([0.,sqrt(2),1.])
        z=np.exp(2j*pi*(x[:,None]-k)/3)
        fac=(1+s+z*(1-s))/2
        dh=dh*fac+h*(1-s)*z*1j*pi/3
        h*=fac
    if section:
        # Two different weak rotations of one delayed arm into the other ports.
        for j,d in enumerate((.19,.31)):
            v=np.zeros(3,complex)
            v[j]=np.cos(section)
            v[j+1]=(1j)**j*np.sin(section)
            z=np.exp(1j*d*x[:,None])
            path=(h@v.conj())[:,None]*v
            dh+=(z-1)*(dh@v.conj())[:,None]*v+1j*d*z*path
            h+=(z-1)*path
    p=abs(h)**2
    assert max(abs(p.sum(axis=1)-1))<1e-8
    return p,2*np.real(h.conj()*dh)


def checks():
    rows=[]
    for tag,pars in [("shift",dict(offset=.0015)),("cascade",dict(section=.0007)),
                     ("large",dict(offset=.03,section=.017)),("edge",dict(edge=True))]:
        x=np.arange(-11,13,dtype=float)
        p,_=column(x,**pars)
        e=max(0.,max(1-p[np.arange(24),x.astype(int)%3]))
        held=column(np.array([.5]),**pars)[0][0,0]
        err=held-4/9
        bound=budget(12,1.5*pi,max(e,1e-5))["bound"]
        if tag in ("shift","cascade"):
            assert e<=1e-5
        assert (abs(err)>bound)==(tag=="edge")
        for m in (4,8,12,32,128,512,2048):
            n=np.arange(1-m,m+1,dtype=float)
            p,d=column(n,**pars)
            a,b=weights(n-.5,1.5*pi)
            direct=np.dot(a,p[:,0]-(n%3==0))+np.dot(b,d[:,0])
            rem=budget(m,1.5*pi,0.)["tail"]
            if tag!="edge":
                assert abs(direct-err)<rem+1e-11
                if m==2048:
                    assert abs(direct-err)<1e-8
            rows.append(dict(case=tag,m=m,cal_bad=e,held=held,change=err,limit=bound,
                             recovered=direct,error=abs(direct-err),tail=rem))
    save("fewteeth-check",rows)
    rows=[]
    for delta in np.geomspace(1e-6,.05,41):
        p,d=column(np.array([0.,.5]),offset=delta)
        e=1-p[0,0]
        v=4/9-p[1,0]
        rows.append(dict(shift=delta,e=e,change=v,ratio=v/sqrt(e),
                         endpoint_slope=d[0,0],held_slope=d[1,0]))
    save("fewteeth-shift",rows)


if __name__=="__main__":
    tables()
    checks()
