"""Dense signed expansions, a finite-mixture counterexample and an optical test."""
from math import log, ceil, sqrt, exp, factorial
import numpy as np
from common import save


def trnorm(A):
    return np.sum(np.linalg.svd(A,compute_uv=False))


def expansion():
    rng=np.random.default_rng(360624)
    table=[]
    for d in (5,13,21):
        psi=rng.standard_normal((2,d))+1j*rng.standard_normal((2,d))
        psi/=np.linalg.norm(psi,axis=1)[:,None]
        H=np.outer(psi[0],psi[0].conj())-np.outer(psi[1],psi[1].conj())
        exact=2*sqrt(1-abs(np.vdot(*psi))**2)
        assert abs(trnorm(H)-exact)<1e-12
        for eps in (0.,.001,.05):
            w=np.sqrt(1+eps*np.arange(d))
            start=trnorm(w[:,None]*H*w[None,:])
            for eta in (.1,.02):
                residual=H.copy()
                cost=mean=imbalance=0.
                for j in range(1,13):
                    A=w[:,None]*residual*w[None,:]
                    r,U=np.linalg.eigh(A)
                    delta=np.zeros_like(A)
                    for s in (1.,-1.):
                        weights=np.maximum(s*r,0)
                        Z=weights.sum()
                        if Z==0:
                            continue
                        # Approximate an intended spectral part by a slightly mixed one.
                        V=(U*(weights/Z))@U.conj().T
                        V=(1-eta)*V+eta*np.eye(d)/d
                        P=V/w[:,None]/w[None,:]
                        norm=np.trace(P).real
                        coeff=Z*norm
                        P=P/norm
                        cost+=coeff
                        mean+=coeff*(np.diag(P).real@np.arange(d))
                        imbalance+=s*coeff
                        delta+=s*coeff*P
                    residual-=delta
                    current=trnorm(residual*w[:,None]*w[None,:])
                    assert current<=(2*eta)**j*start+1e-12
                    assert cost+eps*mean<=start/(1-2*eta)+1e-11
                    assert abs(imbalance+np.trace(residual).real)<1e-12
                    table.append(dict(d=d,eps=eps,eta=eta,step=j,trace_norm=exact,
                                      initial_weighted=start,residual=trnorm(residual),
                                      residual_weighted=current,mass=cost,
                                      joint_energy=mean,balance=imbalance,
                                      upper=start/(1-2*eta)))
    save("mixing-data",table)


def controls():
    rows=[]
    for M in range(1,41):
        p=2.**(-np.arange(1,M+1))
        tail=2.**-M
        dist=(np.abs(p-p/p.sum()).sum()+tail)/2
        en=p@np.arange(M)/p.sum()
        price=(p@4.**np.arange(M))/p.sum()
        assert abs(dist-tail)<1e-14 and abs(price/2**(M-1)-1)<1e-12
        rows.append(dict(labels=M,distance=dist,tail=tail,
                         flag_difference=1,energy=en,cost=price))
    save("mixing-tail",rows)
    transpose=[]
    for theta in (0.,.17,.41,np.pi/4):
        for phase in (0.,.69,1.84):
            v=np.array([np.cos(theta),0.,0.,np.exp(1j*phase)*np.sin(theta)])
            rho=np.outer(v,v.conj())
            PT=rho.reshape(2,2,2,2).transpose(2,1,0,3).reshape(4,4)
            eig=np.linalg.eigvalsh(PT)
            assert abs(eig[0]+np.cos(theta)*np.sin(theta))<1e-12
            transpose.append(dict(angle=theta,phase=phase,minimum=eig[0],
                                  trace=np.trace(PT).real,trace_norm=trnorm(PT)))
    save("mixing-transpose",transpose)


def trials():
    table=[]
    for alpha in (.125,.25,.5):
        for a in (.5,.85):
            for g in (1.,2.,3.,4.):
                bound=sqrt(1-exp(-4*alpha*alpha))
                label=1-exp(-4*a*g*g*alpha*alpha)
                A=2+a*(g*g-1)
                B=2+a*(g**-2-1)
                peak=2/sqrt(A*B)
                unitary=peak*(1-exp(-8*a*g*g*alpha**2/A))
                assert 0<=unitary<=bound+1e-12
                table.append(dict(amplitude=alpha,a=a,gain=g,contractive=bound,
                                  label=label,stretch=unitary,stretch_peak=peak))
    save("mixing-probes",table)
    row=next(z for z in table if z["amplitude"]==.25 and z["a"]==.5 and z["gain"]==3.)
    x,y=row["contractive"],row["label"]
    cut=(x+y)/2
    N=ceil(log(100)/((y-x)/2-.004)**2)
    save("mixing-test",[dict(bound=x,label=y,midpoint=cut,per_arm_bias=.002,
                             risk=.01,per_arm=N,total=2*N)])
    trial=[]
    for m in (1,2,4,8,16,32):
        r=np.array([.25**j*exp(-.25**2/2)/sqrt(factorial(j)) for j in range(m+1)])
        z=r*(-1.)**np.arange(len(r))
        score=trnorm(np.outer(r,r)-np.outer(z,z))/2
        trial.append(dict(cutoff=m,matrix=score,exact=x,error=abs(score-x)))
    assert abs(score-x)<1e-13
    save("mixing-cut",trial)


if __name__=="__main__":
    expansion()
    controls()
    trials()
