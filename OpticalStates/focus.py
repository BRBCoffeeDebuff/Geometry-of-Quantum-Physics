"""39C. Preserve phases in the sweep and compare actual target projections."""
from functools import lru_cache
from math import log,exp,ceil
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from common import save
from chirp import W,F,spec,sweep


@lru_cache(None)
def mesh(m):
    # Two half intervals. Retain exact distances to edges to evaluate
    # logarithms even when the rounded offset lands on an endpoint.
    x,w=roots_legendre(m)
    x=(1+x)/2
    e=W/2*x**4
    s=2*(w/2)*x**3
    assert abs(2*s.sum()-1)<1e-10
    a=np.r_[e,W-e[::-1]]
    b=a[::-1]
    return a-W/2,np.r_[s,s[::-1]],a,b


def phase(a,b,width):
    pair=.5*F/width*np.log(a*b)
    return pair,pair-F/width*np.log1p(-a)


def rates(label,g,m,z):
    x,w,a,b=mesh(m)
    _,width=spec(label,g)
    h=(width-W)/2
    T=F/g**2
    D=(a+h)**2*T/width
    pair,chi=phase(a+h,b+h,width)
    remove=z*np.exp(-1j*D)
    center=z*np.exp(-1j*T*x)
    # Same arbitrary input phase belongs in the bra and the ket.
    u=np.exp(1j*(16*x+53*x**2))
    h0=abs(w@remove)**2
    assert abs(abs((w*u.conj())@(u*remove))**2-h0)<1.e-12
    return dict(total=w@(abs(z)**2),center=abs(w@center)**2,quadratic=h0,
                wrong=abs(w@(z*np.exp(1j*D)))**2,pair_log=abs(w@(remove*np.exp(-1j*pair)))**2,
                ladder_log=abs(w@(remove*np.exp(-1j*chi)))**2,measured=abs(w@abs(z))**2)


def vector(label,g,x,M=6,cfl=1.9,drive=True):
    return sweep(label,g,x,M=M,cfl=cfl,drive=drive,amplitudes=True)[0][:,0]


def comparison(label,g):
    T=F/g**2
    width=spec(label,g)[1]
    offsets=np.linspace(-.24,.24,97)
    z=vector(label,g,offsets)
    a,b=width/2+offsets,width/2-offsets
    y=z*np.exp(-1j*a*a*T/width)
    i=len(y)//2
    y*=np.exp(-1j*np.angle(y[i]))
    pair,chi=phase(a,b,width)
    return [dict(pulse=label,g=g,q=q,real=y[j].real,imag=y[j].imag,relative=np.angle(y[j]),
            pred=chi[j]-chi[i],pair=pair[j]-pair[i],error=np.angle(y[j]*np.exp(1j*(chi[i]-chi[j]))))
            for j,q in enumerate(offsets)]


def independent(g,x,M,tol):
    T=F/g**2
    n=np.arange(M+1)
    # Bare energies include the q-dependent offset. Only the target reference
    # evolution is removed after solving in the interaction picture.
    E=(x+1-n)**2+n
    def rhs(t,z):
        phi=W*(t/T-1)*t
        a=1j*g*np.sqrt(n[1:])*np.exp(1j*((E[:-1]-E[1:])*t-phi))
        f=np.zeros_like(z)
        f[:-1]=a*z[1:]
        f[1:]-=a.conj()*z[:-1]
        return f
    s=solve_ivp(rhs,(0,T),np.eye(M+1,dtype=complex)[:,1],method='DOP853',rtol=tol,atol=tol/25)
    assert s.success
    return len(s.t)-1,s.y[0,-1]


def run():
    stats,grid,scans,limits,rk,refine,peaks=[],[],[],[],[],[],[]
    for m in [32,128,512,2048]:
        x,w,a,b=mesh(m)
        pair,chi=phase(a,b,W)
        limits.append(dict(nodes=2*m,nominal=.5*abs(w@np.exp(1j*chi))**2,
                     pair_only=.5*abs(w@np.exp(1j*(chi-pair)))**2,full=.5))
    for inv in [8,16,32,64,128]:
        g=1/inv
        for label in ['matched','wider']:
            print(inv,label,flush=True)
            ms=[16,32,64,128]+([256,512] if inv>=32 else [])+([1024,2048] if inv>=64 else [])
            count=1024 if inv<=32 else 8192
            uniform=W*((np.arange(count)+.5)/count-.5)
            xs=np.concatenate([mesh(m)[0] for m in ms]+[uniform])
            y=vector(label,g,xs)
            k=0
            values=[]
            for m in ms:
                values.append(rates(label,g,m,y[k:k+2*m]))
                k+=2*m
            ref=values[-1]
            for m,r in zip(ms,values):
                grid.append(dict(pulse=label,g=g,nodes=2*m,**{a:abs(b-ref[a]) for a,b in r.items()}))
            assert max(abs(ref[a]-values[-2][a]) for a in ref)<1e-9,grid[-2]
            assert ref['measured']<=ref['total']+1e-9
            # Exploratory translation scan. No continuous maximum is inferred from the FFT.
            T=F/g**2
            trace=y[k:]*np.exp(-1j*T*uniform)
            for mult in [4,16]:
                a=abs(np.fft.fft(trace,n=mult*count)/count)**2
                i=np.argmax(a)
                slope=T+2*np.pi*np.fft.fftfreq(mult*count,d=W/count)[i]
                gx,w,_,_=mesh(ms[-1])
                val=abs(w@(y[k-2*ms[-1]:k]*np.exp(-1j*slope*gx)))**2
                peaks.append(dict(pulse=label,g=g,points=count,padding=mult,slope=slope,fft=a[i],
                                  checked=val,change=abs(val-a[i])))
            stats.append(dict(pulse=label,g=g,T=T,nodes=2*ms[-1],**ref,scan_translation=slope,scan_hit=val))
            scans+=comparison(label,g)
            if inv==64:
                x=mesh(512)[0]
                z=vector(label,g,x)
                for M,cfl in [(4,1.9),(6,.95),(8,1.9)]:
                    u=vector(label,g,x,M,cfl)
                    err=max(abs(z-u))
                    refine.append(dict(pulse=label,g=g,cut=M,cfl=cfl,complex_error=err))
                    if M>=6:
                        assert err<1e-9
    assert max(abs(vector('matched',1/64,np.array([-.25,.25]),drive=False)))<1e-14
    for q in [-.17,0.,.14]:
        z=vector('matched',1/64,np.array([q]))[0]
        for tol in [1e-7,1.e-10,1.e-12]:
            steps,y=independent(1/64,q,6,tol)
            rk.append(dict(q=q,tol=tol,steps=steps,amplitude=abs(y),complex_error=abs(z-y)))
        assert abs(y-z)<1e-9
    for name,rows in [('data',stats),('grid',grid),('phase',scans),('limit',limits),('rk',rk),
                      ('time',refine),('peaks',peaks)]:
        save('focus-'+name,rows)
    b=next(r for r in stats if r['g']==1/64 and r['pulse']=='matched')
    c,h=b['center'],b['quadratic']
    d=min(.20-c,h-.20)-.02
    assert d>0
    n=ceil(log(200)/(2*d*d))
    save('focus-test',[dict(center=c,quadratic=h,threshold=.2,bias=.02,N=n,risk=2*exp(-2*n*d*d))])


if __name__=='__main__':
    run()
