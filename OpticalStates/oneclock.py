"""46J. Controlled local time, partial deposits and a test with one setting."""
from math import pi,cos,sin,sqrt,log,ceil
import numpy as np
from scipy.optimize import brentq,minimize_scalar
from scipy.stats import binom
from common import save

alpha=.2


def ramsey(x,p,theta,phase,local=True):
    # Coherent capture amplitudes |x>_M |1-x>_B, orthogonal labels.
    # Probe starts in +. Apply conditional gate and rotate into measured basis.
    p=np.array(p)
    m=len(p)
    z=np.kron([1+0j,1],np.diag(np.sqrt(p/2)).reshape(-1))
    u=np.exp(1j*theta*np.array(x)) if local else np.ones(m)
    z[m*m:]*=np.repeat(u,m)
    z=z.reshape(2,-1)
    rho=z@z.conj().T
    w=np.array([1,np.exp(1j*phase)])/sqrt(2)
    return np.vdot(w,rho@w).real


def scans():
    rows=[]
    for name,x,p in [('routed20',[0,1],[.86,.14]),('routed80',[0,1],[.44,.56]),
                ('split',[0,.25,.75,1],[.4,.1,.1,.4]),
                ('near_edge',[0,.0001],[.8,.2]),('beyond_budget',[0,2],[.8,.2]),
                ('cancel',[.5,1.5],[.5,.5]),('between',[.5],[1.])]:
        for t,phi,op in [(pi,pi/2,'sine'),(pi,0.,'cosine'),(2*pi,pi,'full'),
                         (4*pi,pi,'extra'),(2*pi,pi,'optical')]:
            local=op!='optical'
            num=ramsey(x,p,t,phi,local)
            pred=sum(w*(1+cos((t*y if local else 0.)-phi))/2 for w,y in zip(p,x))
            assert abs(num-pred)<1.e-10
            rows.append(dict(model=name,readout=op,theta=t,phase=phi,prob=num,error=abs(num-pred)))
    save("oneclock-gates",rows)


def gap(t,d):
    return alpha*np.sin(d*t/2)*np.sin((1-d)*t/2)


def refine():
    rows=[]
    records=[]
    for d in (.1,.25,.4):
        opt=brentq(lambda t:d/np.tan(d*t/2)+(1-d)/np.tan((1-d)*t/2),
                   pi,2*pi,xtol=1.e-14)
        for t in np.linspace(0,2*pi,241):
            # Read both models via the gate on a balanced pair of each kind.
            low=ramsey([0,1],[.5,.5],t,t/2)
            high=ramsey([0,d,1-d,1],[.4,.1,.1,.4],t,t/2)
            assert abs(high-low-gap(t,d))<1.e-10
            records.append(dict(delta=d,cycles=t/(2*pi),null=low,alternative=high,
                                contrast=high-low,affinity=sqrt(low*high)+
                                   sqrt(max(0.,(1-low)*(1-high)))))
        # Vary readout and delay separately. Null worst endpoint versus
        # smallest interior and smallest unconstrained rate.
        for nt,nphi in ((33,49),(129,49),(129,353),(513,1025)):
            def search():
                best=(-1.,0.,0.)
                phase=np.linspace(0,2*pi,nphi)
                for t in np.linspace(0,2*pi,nt):
                    x=(1+np.cos(phase))/2
                    y=(1+np.cos(t-phase))/2
                    p=(1+np.cos(d*t-phase))/2
                    q=(1+np.cos((1-d)*t-phase))/2
                    angle=(phase+pi)%(2*pi)
                    allmin=np.where(angle<=t,0.,np.minimum(x,y))
                    insidemin=np.where((d*t<=angle)&(angle<=(1-d)*t),0.,np.minimum(p,q))
                    diff=alpha*insidemin+(1-alpha)*allmin-np.maximum(x,y)
                    k=np.argmax(diff)
                    best=max(best,(diff[k],t,phase[k]))
                return best
            val,tm,ph=search()
            rows.append(dict(delta=d,time_grid=nt,angle_grid=nphi,theta=tm,readout=ph,value=val,
                             ideal_theta=opt,best=gap(opt,d),error=abs(val-gap(opt,d))))
            assert val<=gap(opt,d)+1.e-10
        def neg(t):
            return ramsey([0,1],[.5,.5],t,t/2)-ramsey(
                [0,d,1-d,1],[.4,.1,.1,.4],t,t/2)
        check=minimize_scalar(neg,bounds=(0,2*pi),method="bounded",options={"xatol":1.e-12})
        assert abs(check.fun+gap(opt,d))<1.e-9
        rows.append(dict(delta=d,time_grid=0,angle_grid=0,theta=check.x,readout=check.x/2,
                      value=-check.fun,ideal_theta=opt,best=gap(opt,d),error=abs(check.fun+gap(opt,d))))
    save("oneclock-data",records)
    save("oneclock-search",rows)


def trial():
    d=.25
    high=.01+sin(.02)**2+.003
    low=.98*alpha*sin(pi*d-.02)**2-.003
    assert high<low
    for n in range(1,2000):
        k=int(binom.ppf(.99,n,high))+1
        if binom.cdf(k-1,n,low)<=.01 and binom.sf(k-1,n,high)<=.01:
            break
    else:
        raise ArithmeticError
    save("oneclock-test",[dict(null_max=high,alt_min=low,launches=n,cut=k,
          false_alarm=binom.sf(k-1,n,high),miss=binom.cdf(k-1,n,low))])
    rows=[]
    for d in [.1,.25,.4]:
        q=alpha*sin(pi*d)**2
        expo=-log(1-q)
        rows.append(dict(delta=d,q=q,exponent=expo,necessary=ceil(-log(.0396)/expo),
                         sufficient=ceil(-log(.01)/expo)))
    save("oneclock-cost",rows)


if __name__=="__main__":
    scans()
    refine()
    trial()
