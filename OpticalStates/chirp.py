"""39B. Integrate the full chirped ladder in a rotating frame, without a crossing formula."""
from math import pi,log,ceil,exp,sqrt
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from scipy.linalg import eigh_tridiagonal
from common import save

W=.5
F=W*log(2)/pi
labels=['matched','shifted','wider']


def spec(label,g):
    c=W/4 if label=='shifted' else 0.
    h=sqrt(g/8) if label=='wider' else 0.
    return c,W+2*h


def local_steps(left,dt,rate,g,M,order):
    """Batch propagators from the Taylor recurrence for H(t)=H0+t H1."""
    n=np.arange(M+1)
    eye=np.eye(M+1)
    b=np.diag(-g*np.sqrt(n[1:]),1)
    H=np.broadcast_to(n*(n-1)*eye+b+b.T,(len(dt),M+1,M+1)).copy()
    idx=np.arange(M+1)
    H[:,idx,idx]+=2*left[:,None]*idx
    # Remove a fixed scalar across the whole interval. Only probabilities are used.
    H[:,idx,idx]-=M*(M-1)/2
    A=-1j*dt[:,None,None]*H
    B=-2j*rate*dt[:,None,None]**2*n[None,:,None]
    prev=eye
    term=A
    total=eye+term
    for k in range(2,order+1):
        prev,term=term,(A@term+B*prev)/k
        total+=term
    return total


def sweep(label,g,q,M=6,cfl=1.9,order=26,drive=True,amplitudes=False):
    """Use the same fundamental solution for all time-translated sweeps."""
    q=np.array(q)
    c,width=spec(label,g)
    T=F/g**2
    rate=width/T
    endpoints=np.r_[c-width/2-q,c+width/2-q]
    knots,indices=np.unique(endpoints,return_inverse=True)
    nsteps=np.maximum(1,np.ceil(np.diff(knots)/rate*(M*(M-1)/2+1.5*M+1)/cfl)).astype(int)
    pos=np.repeat(np.arange(len(nsteps)),nsteps)
    ends=np.cumsum(nsteps)
    intervals=np.diff(knots)[pos]/nsteps[pos]
    left=knots[pos]+intervals*(np.arange(len(pos))-(ends-nsteps)[pos])
    steps=intervals/rate
    U=np.eye(M+1,dtype=complex)
    V=np.empty((len(knots),M+1,M+1),complex)
    V[0]=U
    t=0
    for i in range(0,len(steps),768):
        a=slice(i,i+768)
        mats=local_steps(left[a],steps[a],rate,g if drive else 0.,M,order)
        for j,B in enumerate(mats,i+1):
            U=B@U
            if j==ends[t]:
                t+=1
                V[t]=U
    assert t==len(knots)-1
    lo,hi=np.split(indices,2)
    z=(V[hi]@V[lo,1,:].conj()[:,:,None])[:,:,0]
    p=abs(z)**2
    assert np.max(abs(p.sum(axis=1)-1))<1.e-9
    if amplitudes:
        return z*np.exp(-1j*T*M*(M-1)/2),len(steps)
    return p,len(steps)


def flat(g,q,M=6):
    n=np.arange(M+1)
    out=[]
    for x in q:
        e,V=eigh_tridiagonal(n*(n-1-2*x),-g*np.sqrt(n[1:]))
        z=V@(V[1]*np.exp(-1j*e*F/g**2))
        out.append(abs(z)**2)
    return np.array(out)


def validate(label,g,q,M,tol):
    # Direct time solve in the original complex drive, free diagonal removed.
    c,width=spec(label,g)
    T=F/g**2
    n=np.arange(M+1)
    d=n*(n-1-2*q)
    def rhs(t,z):
        phi=(2*c-width+width*t/T)*t
        u=1j*g*np.sqrt(n[1:])*np.exp(1j*((d[:-1]-d[1:])*t-phi))
        y=np.zeros_like(z)
        y[:-1]=u*z[1:]
        y[1:]-=u.conj()*z[:-1]
        return y
    r=solve_ivp(rhs,(0,T),np.eye(M+1,dtype=complex)[:,1],rtol=tol,atol=tol/25,method='DOP853')
    assert r.success
    return len(r.t)-1,abs(r.y[:,-1])**2


@lru_cache(None)
def gauss(m):
    x,w=roots_legendre(m)
    return x*W/2,w/2


def run():
    stats,scans,grid,tests,refine=[],[],[],[],[]
    for inv in (8,16,32,64,128):
        g=1/inv
        T=F/g**2
        sizes=[8,16,32,64,128,256]+([512] if inv>=64 else [])+([1024,2048] if inv>=128 else [])
        xs=np.linspace(-W/2,W/2,2049 if inv==128 else 401)
        q=np.concatenate([xs]+[gauss(s)[0] for s in sizes])
        for label in labels+['flat']:
            print(inv,label,flush=True)
            if label=='flat':
                p=flat(g,q)
                steps=0
            else:
                p,steps=sweep(label,g,q)
            x=p[:len(xs)]
            for v,y in zip(xs,x):
                scans.append(dict(g=g,pulse=label,q=v,hit=y[0],miss=y[1],back=y[2:].sum()))
            start=len(xs)
            avg=[]
            for s in sizes:
                z=gauss(s)[1]@p[start:start+s]
                avg.append(z)
                start+=s
            for s,a in zip(sizes,avg):
                grid.append(dict(g=g,pulse=label,nodes=s,hit=a[0],error=abs(a[0]-avg[-1][0])))
            assert abs(avg[-2][0]-avg[-1][0])<1e-9,grid[-2]
            a=avg[-1]
            stats.append(dict(g=g,pulse=label,duration=T,steps=steps,nodes=sizes[-1],
                   mean=a[0],miss=a[1],back=a[2:].sum(),left=x[0,0],center=x[len(x)//2,0],right=x[-1,0],
                   grid_min=x[:,0].min(),grid_max=x[:,0].max(),unitarity=max(abs(p.sum(axis=1)-1))))
            # Time and cutoff refinements at common offset nodes.
            check=np.array([-.25,-.16,0.,.09375,.25])
            if inv==32:
                check=np.r_[check,gauss(128)[0]]
            if label!='flat':
                base=sweep(label,g,check)[0]
                for M,cfl,order in [(6,1.9,12),(6,1.9,18),(6,.95,26),(3,1.9,26),(4,1.9,26),(8,1.9,26)]:
                    if inv!=32 and (M,cfl,order) not in [(6,.95,26),(8,1.9,26)]:
                        continue
                    try:
                        other,count=sweep(label,g,check,M,cfl,order)
                        err=max(abs(other[:,0]-base[:,0]))
                        status='resolved' if err<1e-9 else 'failed'
                    except AssertionError:
                        count=err=''
                        status='norm failure'
                    refine.append(dict(g=g,pulse=label,M=M,cfl=cfl,order=order,steps=count,error=err,status=status))
                    if M>=6 and order==26:
                        assert status=='resolved',refine[-1]
                if inv==32:
                    for target in [-.25,.09375]:
                        for tol in [1e-7,1e-10,1e-12]:
                            count,v=validate(label,g,target,6,tol)
                            err=max(abs(v-base[np.where(check==target)[0][0]]))
                            tests.append(dict(pulse=label,g=g,q=target,tol=tol,steps=count,prob_error=err))
                        assert err<1e-9
            if label=='matched' and inv==32:
                assert np.max(sweep(label,g,check,drive=False)[0][:,0])<1e-15
    save('chirp-data',stats)
    save('chirp-scan',scans)
    save('chirp-grid',grid)
    save('chirp-rk',tests)
    save('chirp-time',refine)
    a,b=[d['mean'] for d in stats if d['g']==1/32 and d['pulse'] in ('matched','flat')]
    h=.3
    bias=.02
    d=min(a-h,h-b)-bias
    assert d>0
    N=ceil(log(200)/(2*d*d))
    save('chirp-test',[dict(match=a,flat=b,threshold=h,bias=bias,N=N,risk=2*exp(-2*N*d*d))])


if __name__=='__main__':
    run()
