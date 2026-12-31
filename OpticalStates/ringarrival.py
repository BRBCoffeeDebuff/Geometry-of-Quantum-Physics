"""Circular boundary amplitudes and a causal diagonal survival realization."""
import numpy as np
from common import save


def sample(q,n,res,kind):
    a=.5 if kind=="uncapped" else n**(-.5)
    shift=3 if kind=="lifted" else 0
    K=n*res
    t=(np.arange(K)+.5)/K
    w=np.exp(2j*np.pi*n*t)
    c=np.sqrt(q/(2*(1+a*a)))
    fields=np.array([c*(1+s*a*w)*np.exp(2j*np.pi*shift*t) for s in (1,-1)])
    p=abs(fields)**2
    grade=(np.abs(np.fft.fft(fields)/K)**2 * np.arange(K)).sum()
    G=q*(shift+n*a*a/(1+a*a))
    v=2*a/(1+a*a)
    if kind=="mixture":
        p[:]=q/2
        v=0.
    # Discrete conditional survival decrements, then recombine amplitudes.
    survival=1-2*np.cumsum(p,axis=1)/K
    prev=np.column_stack((np.ones(2),survival[:,:-1]))
    conditional=2*p/(prev*K)
    amp=np.cumprod(np.sqrt(1-conditional),axis=1)
    miss_grid=np.mean((amp[0]-amp[1])**2)/4
    S=1-q*t
    x=q*v*np.sin(2*np.pi*n*t)/(2*np.pi*n)
    miss=np.mean(x*x/(2*(S+np.sqrt(S*S-x*x))))
    tv=np.mean(abs(p[0]-p[1]))/2
    exact=q*v/np.pi
    score=np.mean((p[0]-p[1])*w.real)
    err=max(abs(survival[:,-1]-(1-q)).max(),np.max(abs(amp*amp-survival)),
            abs(grade-G),abs(score-q*v/2))
    bound=3*(4*np.sqrt(np.pi*q*G)/3)**(2/3)*miss**(1/6)
    assert err < 1.e-9 and exact<=bound+1.e-12
    return dict(q=q,n=n,res=res,kind=kind,depth=v,grade=grade,miss=miss,
                miss_grid=miss_grid,TV=exact,TV_grid=tv,bound=bound,score=score,
                scaled_miss=miss*n*n/v**2 if v else 0.,
                limit_scaled=-q*np.log1p(-q)/(32*np.pi**2),error=err)


data=[sample(q,n,res,k) for q in (.2,.5,.85) for n in (2,4,8,16,32,64,128,256)
      for res in (32,128,512) for k in ("capped","uncapped","mixture","lifted")]
save("ringarrival-data",data)
print(len(data),max(r["error"] for r in data))
for res in (32,128,512):
    d=[r for r in data if r["res"]==res and r["TV"]]
    print(res,max(abs(r["miss_grid"]/r["miss"]-1) for r in d),
          max(abs(r["TV_grid"]/r["TV"]-1) for r in d))
print(next(r for r in data if r["n"]==16 and r["kind"]=="capped" and r["res"]==512 and r["q"]==.5))
