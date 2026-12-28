"""Causal finite-displacement Gram test. The source is fixed before any outcome."""
from math import log,exp,cos,sin,pi,sqrt,ceil
import numpy as np
from scipy.special import ndtr
from scipy.integrate import quad
from common import read,save
from bins import alphabet,histogram

root2=sqrt(2.)
corr=float(read("onepeak-joint")[0]["correlation"])
response=np.array([float(row["response"]) for row in read("onepeak-meter")
                    if float(row["span"])==64 and float(row["h"])==1/64])
d=(4*log(2)-1)/pi


def grams(h,phase=True):
    r=exp(-h*h/4)
    s=exp(-h*h/2)
    z=r*np.exp(.5j*d*h*h*int(phase))
    G=np.array([[1,r,s],[r,1,z],[s,z.conjugate(),1]])
    assert min(np.linalg.eigvalsh(G))>0.
    return G


def probabilities(h,step,n=72):
    x=alphabet(step)
    mu=response*[root2*h,2*h]
    t=(x[1:]+x[:-1])/2
    # Integrate the conditional normal with a Legendre rule in the first reading.
    bounds=np.r_[-12.,t,12.]
    mid=(bounds[1:]+bounds[:-1])/2
    half=np.diff(bounds)/2
    z,w=np.polynomial.legendre.leggauss(n)
    u=mid[:,None]+half[:,None]*z-mu[0]
    weights=w*half[:,None]*np.exp(-.5*u*u)/sqrt(2*pi)
    conditional=ndtr((np.r_[-np.inf,t,np.inf]-mu[1]-corr*u[:,:,None])/sqrt(1-corr**2))
    joint=np.einsum("ij,ijk->ik",weights,np.diff(conditional,axis=2))
    return joint


def scores(h,step,L,phase=True):
    x=alphabet(step)
    mu=response*[root2*h,2*h]
    f=np.exp(-mu[0]*x/2+mu[0]**2/4)[:,None]
    g=np.exp(-mu[1]*x/2+mu[1]**2/4)[None,:]
    den=f*g-L*L
    assert den.min()>0
    t=((1+L*L)*(f+g)-4*L*L)/den
    G=grams(h,phase)
    C=2*(G[0,1]+G[0,2]).real+2*L*G[1,2].imag
    return f,g,t,f+g,C


def compare(h,step,L):
    p=probabilities(0,step)
    q=probabilities(h,step)
    f,g,t,s,C=scores(h,step,L)
    a=np.sum(t*p)
    b=np.sum(s*q)
    return dict(h=h,step=step,L=L,C=C,mean0=a,mean1=b,gap=C-a-b,
        var0=np.sum((t-a)**2*p),var1=np.sum((s-b)**2*q),
        width0=np.ptp(t),width1=np.ptp(s),min_fg=np.min(f*g))



def adaptive(h,step):
    from scipy.integrate import quad_vec
    x=alphabet(step)
    mu=response*[root2*h,2*h]
    t=(x[1:]+x[:-1])/2
    edges=np.r_[-np.inf,t,np.inf]
    # Integrate instead over the late value, using true infinite end cells.
    def density(y):
        v=y-mu[1]
        return np.diff(ndtr((edges-mu[0]-corr*v)/sqrt(1-corr**2)))*exp(-.5*v*v)/sqrt(2*pi)
    return np.array([quad_vec(density,l,r,epsabs=1.e-13,epsrel=1.e-12)[0]
                     for l,r in zip(edges,edges[1:])]).T


def matrices(h,step,L):
    f,g,t,s,C=scores(h,step,L)
    M=np.zeros(t.shape+(3,3),complex)
    M[:,:,0,0]=t
    M[:,:,1,1]=f
    M[:,:,2,2]=g
    M[:,:,1,0]=-(1-1j*L)
    M[:,:,2,0]=-(1+1j*L)
    M[:,:,0,1]=M[:,:,1,0].conj()
    M[:,:,0,2]=M[:,:,2,0].conj()
    M[:,:,1,2]=-1j*L
    M[:,:,2,1]=1j*L
    G=grams(h)
    val=np.linalg.eigvalsh(M)
    trace=np.einsum("xyij,ji->xy",M,G).real
    assert max(abs((trace-t-s+C).ravel()))<1e-10 and val.min()>-1.e-9
    return M,val.min(),np.min(val[:,:,1])


def controls(h,step,L):
    f,g,t,s,C=scores(h,step,L)
    p=probabilities(0.,step)
    q=probabilities(h,step)
    prod=np.outer(p.sum(1),p.sum(0))
    idx=len(t)//2
    blank=t[idx,idx]+s[idx,idx]
    rows=[]
    for case,value,limit in (("one_classical_record",(p*t+q*s).sum(),C),
            ("no_imaginary_overlap",(p*t+q*s).sum(),scores(h,step,L,False)[-1]),
            ("two_independent_copies",(prod*t+q*s).sum(),C),
            ("erased",blank,C)):
        rows.append(dict(case=case,score=value,bound=limit,slack=value-limit))
    # A physical early quadrature alone with a late copy of the same number.
    pe=histogram(alphabet(step),0.)
    qe=histogram(alphabet(step),root2*h*response[0])
    value=pe@t.diagonal()+qe@s.diagonal()
    rows.append(dict(case="early_meter_repeated",score=value,bound=C,slack=value-C))
    assert value>C
    return rows


def random_checks(h,step,L):
    # Common measurement on three pure states. A and B need not give the
    # same early marginal here, so retain their two actual diagonals.
    rng=np.random.default_rng(3316001)
    f,g,t,s,C=scores(h,step,L)
    G=grams(h)
    R=np.linalg.cholesky(G).conj().T
    M,_,_=matrices(h,step,L)
    rows=[]
    for j in range(32):
        V=rng.standard_normal((t.size,3))+1j*rng.standard_normal((t.size,3))
        K=np.linalg.qr(V)[0]@R
        H=np.einsum("ni,nj->nij",K.conj(),K).reshape(M.shape)
        P=abs(K.reshape(t.shape+(3,)))**2
        score=np.sum(t*P[:,:,0]+f*P[:,:,1]+g*P[:,:,2])
        direct=np.einsum("xyij,xyji->xy",M,H).real
        assert np.max(abs(H.sum(axis=(0,1))-G))<1e-10
        assert direct.min()>-1e-10 and abs(direct.sum()-score+C)<1e-9
        rows.append(dict(draw=j,slack=score-C,sum_trace=direct.sum(),min_trace=direct.min()))
    return rows


def design(h,step,L,bet):
    case=compare(h,step,L)
    gap=case["gap"]
    _,_,t,s,C=scores(h,step,L)
    p=probabilities(0.,step)
    q=probabilities(h,step)
    U=2*(t-case["mean0"])
    V=2*(s-case["mean1"])
    width=max(U.max(),V.max())-min(U.min(),V.min())
    eta=.1*gap/(np.ptp(t)+np.ptp(s))
    capital0=1+bet*(.9*gap-U)
    capital1=1+bet*(.9*gap-V)
    assert min(capital0.min(),capital1.min())>0
    recip=.5*(np.sum(p/capital0)+np.sum(q/capital1))
    correction=.5*eta*(np.ptp(1/capital0)+np.ptp(1/capital1))
    mean=recip+correction
    n=ceil(log(1.e4)/(-log(mean))) if mean<1 else 0
    return dict(bet=bet,gap=gap,systematic=.1*gap,TV_per_input=eta,
                coherent_distance=sqrt(-np.log1p(-eta*eta)),max_width=width,
                hoeffding=ceil(log(100)*width**2/(2*(.4*gap)**2)),
                min_factor=min(capital0.min(),capital1.min()),inverse=recip,
                inverse_shift=correction,upper=mean,needed=n,
                miss_bound=100*mean**n if n else 1.)


def main():
    scans=[]
    grid=[]
    for h in (.5,.25):
        for step in (.25,.5,0.):
            for L in (0.,1/16,1/8,3/16,1/4):
                row=compare(h,step,L)
                M,lo,second=matrices(h,step,L)
                scans.append(dict(**row,min_eigen=lo,second=second))
    for h in (0.,.5,.25):
        for step in (.25,.5,0.):
            y=adaptive(h,step)
            previous=[v for v in read("bins-distributions") if float(v["theta"])==h]
            err=0.
            if step==.25:
                for i in (0,1):
                    marginal=np.array([float(v["probability"]) for v in previous
                                      if int(v["deadline"])==i])
                    err=max(err,max(abs(y.sum(1-i)-marginal)))
            for n in (8,16,32,72):
                z=probabilities(h,step,n)
                diff=abs(z-y).sum()
                grid.append(dict(h=h,step=step,n=n,l1=diff,mass=z.sum(),old_marginal=err))
            assert diff<1e-6 and err<1e-6
    args=(.5,.25,.125)
    f,g,t,s,C=scores(*args)
    x=alphabet(args[1])
    p=probabilities(0.,args[1])
    q=probabilities(args[0],args[1])
    cells=[dict(early=x[i],late=x[j],vacuum=p[i,j],pulse=q[i,j],score0=t[i,j],score1=s[i,j])
           for i,j in np.ndindex(t.shape)]
    save("three-data",scans)
    save("three-grid",grid)
    save("three-cells",cells)
    save("three-controls",controls(*args))
    save("three-random",random_checks(*args))
    save("three-test",[design(*args,b) for b in (.00025,.0005,.001,.0015,.002,.003)])


if __name__=="__main__":
    main()
