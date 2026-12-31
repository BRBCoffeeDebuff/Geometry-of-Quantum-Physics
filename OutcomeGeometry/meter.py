"""Sensitivity and noise scales for a harmonic extension, without fitting an action."""
from math import ceil, exp, expm1, log, sqrt
import numpy as np
from scipy.integrate import quad_vec
from scipy.stats import poisson
from ramp import drive
from common import save

T = .5
# Each independent record is a list of (family, initial mean energy, frequency, jump).
low = ("wave",1,1,1)
high = ("wave",3,3,3)
altered = ("wave",3,3,6)
cases = dict(reference=[[low]], high=[[high]], doubled=[[altered]],
             pooled=[[low],[high]], changed_pool=[[low],[altered]],
             common_total=[[low,high]], mixed_total=[[low,altered]],
             single80=[[("single",.8,1,1)]], single35=[[("single",.35,1,1)]],
             loss=[[("wave",.35,1,1)]], gain=[[("wave",2,1,2)]],
             vacuum=[[("wave",0,1,1)]])


def law(spec,u,cap):
    # Probabilities and tangent, resolved only by total energy.
    p,dp = np.ones(1),np.zeros(1)
    for kind,mean,w,j in spec:
        r = mean*exp(-2*w*u)/j
        if kind == "wave":
            v = poisson.pmf(np.arange(cap),r)
            dv = -2*w*(np.arange(cap)-r)*v
        else:
            v,dv = np.array([1-r,r]),np.array([2*w*r,-2*w*r])
        dv = (dv-v*dv.sum()/v.sum())/v.sum()
        v = v/v.sum()
        q = np.zeros((len(v)-1)*j+1)
        dq = q.copy()
        q[::j],dq[::j] = v,dv
        p,dp = np.convolve(p,q),np.convolve(dp,q)+np.convolve(p,dq)
    return p,dp


def stat(record,u,n):
    p,dp = law(record,u,n)
    e = np.arange(len(p))
    root = np.sqrt(p)
    tangent = np.divide(dp,2*root,out=np.zeros_like(p),where=p>0)
    m = p@e
    return m,np.array([tangent@tangent,p@(e-m)**2]),root


def integrate(records,n,tol):
    y = np.zeros(3)
    for r in records:
        drop = stat(r,0,n)[0]-stat(r,T,n)[0]
        (i,v),_ = quad_vec(lambda u:stat(r,u,n)[1],0,T,epsabs=tol,epsrel=tol)
        y += [drop,i,v]
    return y


def chords(records,n,k):
    y = np.zeros(3)
    for r in records:
        m,s,h = zip(*(stat(r,u,n) for u in np.linspace(0,T,k+1)))
        i = (np.diff(h,axis=0)**2).sum()*k/T
        y += [m[0]-m[-1],i,np.trapezoid(np.array(s)[:,1],dx=T/k)]
    return y


def analytic(record):
    y = np.zeros(3)
    assert len({j/w for _,_,w,j in record})==1
    for kind,mean,w,j in record:
        p = mean/j
        q = p*exp(-2*w*T)
        d = j*(p-q)
        i,v = w*d/(2*j),j*d/(2*w)
        if kind=="single":
            i = w/2*log((1-q)/(1-p))
            v *= 1-(p+q)/2
        y += [d,i,v]
    return y


def main():
    rows,steps,checks = [],[],[]
    for name,rs in cases.items():
        target = integrate(rs,32,1e-12)
        if name != "mixed_total":
            assert np.max(abs(target-sum(map(analytic,rs))))<1e-9
        d,i,v = target
        rows.append(dict(record=name,D=d,I=i,V=v,sensitivity=d/(2*i) if d else "",
                         noise=2*v/d if d else "",minimum_slack=max(0,2*sqrt(i*v)-d),
                         unit_slack=max(0,i+v-d)))
        for cap,tol,k in [(6,1e-12,0),(12,1e-12,0),(24,1e-12,0),
                          (32,1e-4,0),(32,1e-8,0),(32,1e-12,8),
                          (32,1e-12,64),(32,1e-12,512)]:
            out = chords(rs,cap,k) if k else integrate(rs,cap,tol)
            err = abs(out-target)
            steps.append(dict(record=name,cap=cap,quadrature=tol if not k else "",
                              chords=k,D_error=err[0],I_error=err[1],V_error=err[2]))
            if k==512 or k==0 and cap>=24:
                assert max(err)<(1e-4 if k else 1e-9)
        for u in [0,T/2,T]:
            for spec in rs:
                energy = np.arange(len(law(spec,u,32)[0]))
                p,_ = law(spec,u,32)
                score = p@np.exp(-energy/3)
                independent = 1.
                for kind,mean,w,j in spec:
                    r = mean*exp(-2*w*u)/j
                    if kind=="wave":
                        independent *= drive(sqrt(r),32)@np.exp(-j*np.arange(32)/3)
                    else:
                        independent *= 1-r+r*exp(-j/3)
                assert abs(independent-score)<1e-9
                checks.append(dict(record=name,component=spec[0][3],u=u,
                                   mean=energy@p,score=score,mode_score=independent))
    save("meter-data",rows)
    save("meter-steps",steps)
    save("meter-score",checks)
    z = [next(row["mode_score"] for row in checks if row["record"]==key and row["u"]==0)
         for key in ["high","doubled"]]
    assert abs(z[0]-exp(expm1(-1)))<1e-9 and abs(z[1]-exp(.5*expm1(-2)))<1e-9
    margin = (z[1]-z[0])/2-.003
    save("meter-test",[dict(unit=z[0],doubled=z[1],boundary=sum(z)/2,bias=.003,
                            risk=.01,n=ceil(log(100)/(2*margin**2)),
                            slack_lower=6*(z[1]-z[0])**2)])
    controls = []
    for m,w in [(1,1),(3,3)]:
        k = 2*T*m/expm1(2*w*T)
        for u in [0,T/2,T]:
            gam = k/(k/m+2*u)
            expected = m*exp(-2*w*u)
            assert (abs(expected-gam)<1e-9)==(u!=T/2)
            controls.append(dict(initial=m,omega=w,shape=k,u=u,required=expected,
                                 continuous=gam))
    save("meter-gamma",controls)


if __name__=="__main__":
    main()
