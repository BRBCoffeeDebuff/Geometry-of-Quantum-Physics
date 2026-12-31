"""30D. Continuous incident energy and stationary absorption.
Discretize integrals only after choosing the physical output spectrum.
"""
from math import pi, sin, sqrt
import numpy as np
from scipy.integrate import quad
from common import save,trial_plan

SIZES=(1,2,3,0,5)
WIDTHS=(.1,.4,.23,.71)
TOL=1.e-9
SEED=3000401


def analytic(N,b,w,theta):
    f=min(1.,w/b) if b else 1.
    good=f*(N*(1+abs(sin(theta/2)))/2+.25)/(N+1)
    total=f*(N+.5)/(N+1)
    certain=f*N*(1-abs(np.cos(theta/2)))/(N+1)
    return good,total-good,1-total,certain


def readout(X,exact):
    # Columns X are the two arriving states in one sector.
    d=len(X)
    if exact:
        s=np.linalg.svd(X,compute_uv=False)
        if d==1 or s[-1]<1.e-12:
            V=np.zeros((2,d),complex)
        else:
            V=s[-1]*np.linalg.pinv(X)
    else:
        delta=np.outer(X[:,0],X[:,0].conj())-np.outer(X[:,1],X[:,1].conj())
        if d==1 or np.linalg.norm(delta)<1.e-13:
            V=np.eye(2,d,dtype=complex)
        else:
            _,basis=np.linalg.eigh(delta)
            V=basis[:,::-1].conj().T
    # Complete the two accepted report rows by a unitary dilation on blank outputs.
    l,s,rh=np.linalg.svd(V,full_matrices=True)
    assert max(s)<1+TOL
    t=np.sqrt(np.maximum(0.,1.-s*s))
    LD=(l*np.r_[t,np.ones(2-len(t))])@l.conj().T
    RD=(rh.conj().T*np.r_[t,np.ones(d-len(t))])@rh
    U=np.block([[RD,-V.conj().T],[V,LD]])
    assert np.max(abs(U.conj().T@U-np.eye(d+2)))<TOL
    return U


def physical(N,u,theta,mode="store",exact=False,phase=0.,dephase=False):
    # Energies relative to gap. Normalized conditional on incident within-band coordinate u.
    n=N+1
    ans=np.zeros(3)
    worst=0.
    for k in range(n+1):
        j=np.array([a for a in (0,1) if 0<=k-a<n])
        X=np.exp(-1j*np.outer(5+u+j,[0,theta]))/sqrt(2*n)
        if k==n or mode=="lines_only":
            ans[2]+=len(j)/(2*n)
            continue
        U=readout(X,exact)
        q=5+u if mode=="meter" else 5.
        y=1+k if mode=="meter" else 1+k+u
        E=np.r_[5+u+j+(1+k-j),q+y,q+y]
        worst=max(worst,np.max(abs((E[:,None]-E)*U)))
        for i in range(2):
            a=X[:,i]*np.exp(1j*(k-j)*phase)
            rho=np.diag(abs(a)**2) if dephase else np.outer(a,a.conj())
            R=U[:,:len(j)]@rho@U[:,:len(j)].conj().T
            probs=np.diag(R).real
            ans+=np.array([probs[-2+i],probs[-1-i],sum(probs[:-2])])/2
    assert max(abs(sum(ans)-1),worst)<TOL and min(ans)>-TOL
    if exact and not phase and not dephase:
        assert ans[1]<TOL
    return ans


def grid():
    for N in SIZES:
        for b in WIDTHS:
            for ratio in (0.,.25,.6,.8,1.,1.2):
                w=b*ratio
                for theta in (0.,.33*pi,pi,1.67*pi,2*pi):
                    pred=np.array(analytic(N,b,w,theta))
                    # Split at the physical edges. A Gaussian rule integrates the eligible part.
                    f=min(1.,ratio)
                    u,mass=np.polynomial.legendre.leggauss(3)
                    scores=[]
                    for mode in ("store","meter"):
                        s=np.array([0.,0.,1-f,0.])
                        for x,p in zip(u*f*b/2,mass*f/2):
                            if p:
                                s+=p*np.r_[physical(N,x,theta,mode),
                                           physical(N,x,theta,mode,True)[0]]
                        scores.append(s)
                    err=np.max(abs(scores-pred))
                    assert err<TOL
                    yield dict(N=N,b=b,w=w,delay=theta,correct=scores[0][0],wrong=scores[0][1],
                               blank=scores[0][2],unambiguous=scores[0][3],meter_correct=scores[1][0],
                               predicted=pred[0],error=err)


def examples():
    for desc,mode,offset,mixed in (
            ("coherent","store",0.,False),("reversed","store",pi,False),
            ("erased","store",0.,True),("line_meter_discrete_clock","lines_only",0.,False),
            ("broad_meter","meter",0.,False)):
        for u in (-.14,.06):
            good,bad,miss=physical(3,u,pi,mode,False,offset,mixed)
            if mixed:
                assert abs(good-bad)<TOL
            if mode=="lines_only":
                assert miss==1
            yield dict(case=desc,u=u,correct=good,wrong=bad,blank=miss,
                       gain=5.+u if mode=="meter" else (5 if mode=="store" else ""))
    for b in (.4,.04,.004,.00004,0.):
        for w in (0.,.004):
            g,h,a,t=analytic(3,b,w,pi)
            yield dict(case="width_"+str(b)+"_window_"+str(w),u="",correct=g,wrong=h,
                       blank=a,gain=5 if g else "")


def discretization():
    # A grid with a point exactly at the center fabricates a matched spectral line.
    for n in (9,17,33,65,129,257,513,1025,4097,16385,65537):
        for m in (n,n+1):
            u=(2*np.arange(m)+1-m)/(2*m)
            for w in (0.,.37137):
                f=np.mean(abs(u)<=w/2)
                assert abs(f-w)<=1/m+TOL
                yield dict(cells=m,ratio=w,matched=f,artificial_score=f*13/16,
                           integral=w*13/16,bias=(f-w)*13/16)


def check_continuum():
    # Flat pulse [5,6], continuous clock [0,1], accepted gain 5.5.
    def helstrom(t):
        return (t+sqrt(max(0.,t*t-(sin(pi*t)/pi)**2)))/2
    correct=2*quad(helstrom,.5,1,epsabs=1.e-13,epsrel=1.e-13)[0]
    ideal=.75-2/pi**2
    for n in (8,16,32,64,128,256,512,1024):
        # Cross-check via discretizing both independent energies and taking their convolution.
        x=(np.arange(n)+.5)/n
        p=np.ones(n)/n
        h=np.convolve(p,p)
        z=np.convolve(p*np.exp(-2j*pi*x),p)
        t=(np.arange(2*n-1)+1)/n
        # Half weight on the cutoff endpoints avoids one-cell bias.
        a=(abs(t-1)<.5).astype(float)+.5*(abs(t-1)==.5)
        C=a@((h+np.sqrt(np.maximum(h*h-abs(z)**2,0)))/2)
        D=a@(h-abs(z))
        assert abs(a@h-.75)<TOL
        err=max(abs(C-correct),abs(D-ideal))
        if n>=512:
            assert err<1.e-5
        yield dict(cells=n,correct=C,unambiguous=D,blank=.25,integral=correct,
                   exact=ideal,max_bias=err)


if __name__=="__main__":
    save("bands-data",list(grid()))
    save("bands-control",list(examples()))
    save("bands-grid",list(discretization()))
    save("bands-clock",list(check_continuum()))
    save("bands-cost",trial_plan("bandwidth",.60*13/16,.80*13/16,.005,SEED))
