"""A large rate acts on a vanishing initial component of an autonomous meter."""
from functools import lru_cache
import mpmath as mp
import numpy as np
from common import save

mp.mp.dps=48


@lru_cache(None)
def modes(n,kind):
    u=2*mp.pi*n
    B=mp.sqrt(n)
    R=16*mp.pi**2*n**5 if kind!="open" else mp.mpf(0)
    nu=mp.mpf("0.75") if kind!="blind" else mp.mpf(0)
    chi=mp.matrix([1,mp.sqrt(n)/mp.sqrt(n+1),-1/mp.sqrt(n+1)])/mp.sqrt(2)
    v=mp.matrix([0,1,B])
    H=u*(v*v.T)
    D=mp.matrix([[1,nu,0],[nu,1,0],[0,0,1+R]])
    M=.5*D+1j*H
    assert mp.norm(H*chi)<mp.mpf("1.e-39")
    z,V=mp.eig(M)
    assert all(x.real>0 for x in z)
    basis=np.array(V.tolist(),complex)
    c0=np.array([complex(x) for x in z])
    terms=[]
    err=0.
    for s in (1,-1):
        # Conjugating by diag(s,1,1) reverses the arm-dependent off-diagonal.
        x=chi.copy()
        x[0]*=s
        A=basis*np.array([complex(y) for y in mp.lu_solve(V,x)])
        for tt in (mp.mpf(1)/(R+1),mp.mpf("0.37"),mp.mpf(1)):
            y=mp.expm(-M*tt)*x
            err=max(err,np.max(abs(A@np.exp(-c0*float(tt))-np.array(list(y),complex))))
        A[0]*=s
        terms.append(A)
    assert err<1.e-7
    return float(R),float(nu),c0,terms,err


def run(n,kind,res,inner):
    R,nu,z,terms,err=modes(n,kind)
    u=2*np.pi*n
    cut=60/R if R else 0.
    t=np.r_[np.linspace(0,cut,60*inner,endpoint=False) if R else [],
            np.linspace(cut,1,n*res+1)]
    def integrate(a):
        return np.trapezoid(a,t)
    Y=[A@np.exp(-np.outer(z,t)) for A in terms]
    surv=[]
    rates=[]
    heat=[]
    for s,y in zip((1,-1),Y):
        prob=(abs(y)**2).sum(axis=0)
        surv.append(prob[-1])
        rates.append(prob+2*s*nu*(y[0].conj()*y[1]).real+R*abs(y[2])**2)
        heat.append(u*abs(y[1]+np.sqrt(n)*y[2])**2)
    g=(rates[0]+rates[1])/2
    f=(rates[0]-rates[1])/2
    final=np.mean(surv)
    miss=integrate((abs(Y[0]-Y[1])**2).sum(axis=0))/4
    hist=(integrate(abs(g-np.exp(-t)))+abs(final-np.exp(-1)))/2
    cons=max(abs(integrate(r)+s-1) for r,s in zip(rates,surv))
    if kind=="blind":
        assert max(abs(f))<1.e-10 and miss<1.e-17
    return dict(n=n,kind=kind,res=res,inner=inner,fast_rate=R,initial=g[0],
                energy0=np.mean(heat,axis=0)[0],energy_mean=integrate(np.mean(heat,axis=0)),
                energy_half=np.mean([h[np.argmin(abs(t-.5))] for h in heat]),
                miss=miss,histogram=hist,TV=integrate(abs(f))/2,
                score=integrate(f*np.cos(u*t)),silence=final,
                jump_error=cons,amplitude_error=err)


rows=[run(n,k,r,i) for n in (4,8,16,32,64,128,256)
      for k in ("projected","blind","open") for r,i in ((32,32),(128,32),(512,32),(512,128),(512,512))]
save("hiddenstart-data",rows)
print(len(rows),max(r["amplitude_error"] for r in rows))
for r in rows:
    if r["n"]==256 and r["kind"]=="projected" and r["inner"]==512:
        print(r)
