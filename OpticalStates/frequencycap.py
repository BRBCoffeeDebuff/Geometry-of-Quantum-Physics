"""Two-path survival experiment with small, rapidly varying rate bias."""
import numpy as np
from common import save


def run(q,n,a,res):
    L = -np.log1p(-q)
    u = 2*np.pi
    N = n*res
    t = (np.arange(N)+.5)/N
    b = L*(1-np.cos(2*u*t))
    F = L*(t-np.sin(2*u*t)/(2*u))
    H = L*(np.sin(n*u*t)/(n*u)-np.sin((n-2)*u*t)/(2*(n-2)*u)
           -np.sin((n+2)*u*t)/(2*(n+2)*u))
    eta = np.mean(np.exp(-F)*np.sinh(a*H/2)**2)
    diff = 0.
    curves, waves = [],[]
    for sign in (-1,1):
        factor = np.sqrt(1+sign*a*np.cos(n*u*t))
        v = np.sqrt(2*L)*np.sin(u*t)*factor
        dv = np.sqrt(2*L)*(u*np.cos(u*t)*factor
                 -sign*a*n*u*np.sin(u*t)*np.sin(n*u*t)/(2*factor))
        waves.append(np.mean(dv**2))
        diff = max(diff,abs(np.mean(v*v)-L),abs(np.mean(v)))
        # Midpoint integral at each boundary, then square-root survival.
        amp = np.exp(-.5*np.r_[0.,np.cumsum(v*v)/N])
        curves.append(amp)
        diff = max(diff,abs(1-amp[-1]**2-q))
    x,y = curves
    eta_check = np.mean((x[1:]-y[1:])**2)/4
    p0,p1 = -np.diff(x*x),-np.diff(y*y)
    tv_step = abs(p0-p1).sum()/4
    score = np.sum(np.sign(np.cos(n*u*t))*(p1-p0))/2
    tv = np.mean(b*np.exp(-F)*abs(a*np.cos(n*u*t)*np.cosh(a*H)-np.sinh(a*H)))/2
    omega = np.sqrt(sum(waves)/(2*L))
    assert diff < 1.e-9 and tv<=2*np.sqrt(L*omega)*eta**.25+1.e-9
    expected = np.mean(b**2*np.exp(-F))/(8*u**2)
    return dict(q=q,cycles=n,depth=a,res=res,omega=omega,miss=eta,
                step_miss=eta_check,TV=tv,step_TV=tv_step,sign_score=score,certified=2*np.sqrt(L*omega)*eta**.25,
                scaled_miss=eta*n*n/(a*a) if a else 0.,limit_miss=expected,
                scaled_TV=tv/a if a else 0.,limit_TV=q/np.pi,identity=diff)


rows = []
for q in (.25,.5,.9):
    for n in 2**np.arange(2,10):
        for a in (1./n,.2):
            for res in (32,128,512):
                rows.append(run(q,n,a,res))
    zero = run(q,16,0.,128)
    assert zero["miss"]==zero["TV"]==zero["step_TV"]==0
save("frequencycap-data",rows)
print(len(rows),max(r["identity"] for r in rows))
for r in rows:
    if r["q"]==.5 and r["res"]==512 and r["cycles"]==512:
        print(r)
