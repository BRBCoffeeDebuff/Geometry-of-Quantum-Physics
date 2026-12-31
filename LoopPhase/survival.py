"""29W. Actual blank inspections, residual interference, and dated flags."""
from math import asin,sqrt,pi
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.stats import unitary_group
from common import save
from null_cost import gate
from speed import histogram,poisson_matrix
from when import kernel

NS=(2,3,4,8,5,12)
SEED=2912501


def hazard(n,s):
    if s==0:
        return {2:1.,3:.75}.get(n,0.)
    p=histogram(n,s)
    h=n//2
    return n*(p[h-1]+p[(h+1)%n]-2*p[h])/(4*(1-n*p[h]))


def scheme(n,m,variant="full",S=4.):
    u=np.linspace(0.,1.,m+1)
    times=S*(u**2 if variant=="quadratic" else u)
    p=poisson_matrix(n,times)
    R=n*p[:,n//2]
    if variant=="half":
        R*=.5
    if variant=="unread":
        R[:]=0
    if variant=="late":
        R[:-1]=0
    residual=p-R[:,None]/n
    assert np.min(residual)>-1.e-13 and np.min(np.diff(R))>-1.e-13
    x=np.sqrt(np.maximum(residual,0))
    # Stable chord between the two conditional states, including the new flag.
    jump=np.maximum(0,np.diff(R))/(1-R[:-1])
    chord2=jump+np.sum(np.diff(x,axis=0)**2,axis=1)/(1-R[:-1])
    angles=2*np.arcsin(np.minimum(1.,.5*np.sqrt(chord2)))
    return times,p,R,x,jump,angles


def meshes(n):
    limit=quad(lambda s: sqrt(hazard(n,s)),0,4,epsabs=1.e-12,epsrel=1.e-12)[0]
    for m in (1,2,4,8,16,64,256,1024,4096):
        for variant in ("full","half","unread","late","quadratic"):
            times,p,R,x,jump,a=scheme(n,m,variant)
            prob_only=np.arcsin(np.sqrt(jump)).sum()
            assert a.sum()>=prob_only-1.e-9
            if n in (2,3) and variant=="full":
                rate=1. if n==2 else .75
                assert abs(a.sum()-m*np.arccos(np.exp(-2*rate/m)))<1.e-8
            yield dict(n=n,m=m,variant=variant,final=R[-1],angle=a.sum(),
                       jump_only=prob_only,peak=max(a/np.diff(times)),
                       first=a[0],last=a[-1],scaled=a.sum()*sqrt(4/m),
                       limit=limit if variant=="full" else "")


def propagate(n,m,variant,rng):
    # Fixed arrival-controlled blocks on a blank n-space plus one fresh
    # n-dimensional label register per interval. No projections used here.
    times,p,R,x,jump,a=scheme(n,m,variant)
    dim=n*(m+1)
    V=np.eye(dim,dtype=complex)[:,np.zeros(n,dtype=int)]
    F=np.exp(2j*pi*np.outer(np.arange(n),np.arange(n))/n)
    rows=[]
    for k in range(m):
        prev=np.sqrt(1-R[k])
        H=np.zeros((n,dim,dim),complex)
        for j in range(n):
            left=np.zeros(dim,complex)
            right=np.zeros(dim,complex)
            left[:n]=F[j]*x[k]/prev
            right[:n]=F[j]*x[k+1]/prev
            right[n*(k+1)+j]=sqrt(jump[k])
            overlap=left.conj()@right
            perp=right-overlap*left
            theta=np.arctan2(np.linalg.norm(perp),overlap.real)
            if theta>1.e-13:
                d=perp/np.linalg.norm(perp)
                H[j]=1j*theta*(np.outer(d,left.conj())-np.outer(left,d.conj()))
            V[:,j]=expm(-1j*H[j])@V[:,j]
        spectrum=np.linalg.eigvalsh(H)
        cost=.5*(spectrum.max()-spectrum.min())
        reports=V[n:].reshape(m,n,n)
        dated=np.zeros_like(reports)
        for i in range(k+1):
            dated[i]=sqrt(R[i+1]-R[i])*np.eye(n)
        err=np.max(abs(V.conj().T@V-kernel(n,times[k+1])))
        blank_err=np.max(abs(V[:n].conj().T@V[:n]-
                             (kernel(n,times[k+1])-R[k+1]*np.eye(n))))
        report_err=np.max(abs(reports-dated))
        assert max(abs(cost-a[k]),err,blank_err,report_err)<1.e-9
        # Rotate only the surviving blank block in a random basis. Keeps
        # its Gram, so it offers a valid competing direction at this step.
        old=x[k][:,None]*F
        new=x[k+1][:,None]*F
        best=pi
        for _ in range(24):
            Y=unitary_group.rvs(n,random_state=rng)@new
            best=min(best,np.arccos(min(1.,abs(np.vdot(old,Y))/(n*prev**2))))
        assert best>=cost-1.e-9
        rows.append(dict(n=n,m=m,variant=variant,step=k+1,price=a[k],angle=cost,
                         channel_err=err,blank_err=blank_err,dated_err=report_err,
                         best_random_angle=best))
    return rows


def reuse(m):
    # Binary saturation at each isolated stop. Read the same two-level flag
    # repeatedly, once retaining the first result and once re-reading it.
    angles=np.arccos(np.exp(-np.linspace(0.,1.,m+1)/2))
    population=np.array([1.,0.])
    amp=np.array([1.,0.])
    blank=1.
    for d in np.diff(angles):
        c,s=np.cos(d),np.sin(d)
        U=np.array([[c,-s],[s,c]])
        amp=U@amp
        population=(U*U)@population
        blank*=c*c
    return dict(m=m,unchecked=amp[1]**2,any_report=1-blank,
                final_report=population[1],ever_then_blank=population[0]-blank,
                peak=m*max(np.diff(angles)))


def trials():
    m,g=16,2.
    bad=1-np.cos(g/m)**(2*m)
    good=1-np.exp(-1.)
    plan=gate("any_report",bad+.005,good-.005,.01,.95,.005)
    rng=np.random.default_rng(SEED+1)
    rows=[]
    for name,theta in (("bounded",g/m),("target",np.arccos(np.exp(-.5/m)))):
        # Sequentially test unresolved members of many independent cohorts.
        U=expm(np.array([[0.,-theta],[theta,0.]]))
        p=abs(U[1,0])**2
        size=50000
        blank=np.full(size,plan["launches"],dtype=int)
        for _ in range(m):
            blank-=rng.binomial(blank,p)
        adverse=(rng.binomial(blank,.005/(1-bad)) if name=="bounded" else
                 -rng.binomial(plan["launches"]-blank,.005/good))
        hits=plan["launches"]-blank+adverse
        rows.append(dict(**plan,case=name,conditional=p,peak=m*theta,
                         nominal=1-(1-p)**m,simulated=np.mean(hits)/plan["launches"],
                         replications=size,rejected=np.mean(hits>=plan["cutoff"])))
    return rows


if __name__=="__main__":
    save("survival-data",[r for n in NS for r in meshes(n)])
    rng=np.random.default_rng(SEED)
    save("survival-check",[r for n in NS for v in ("full","half","unread","late","quadratic")
                           for r in propagate(n,4,v,rng)])
    save("survival-reuse",[reuse(m) for m in (1,2,4,8,16,64,256,1024,4096)])
    save("survival-cost",trials())
