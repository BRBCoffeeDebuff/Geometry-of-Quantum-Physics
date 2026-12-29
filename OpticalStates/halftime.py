"""41I. A physical delay between the opposite shifts and a density swap."""
from itertools import combinations
from math import cos,sin,pi,sqrt,log,exp,ceil
import numpy as np
from common import save
from several import lower,inner

J=np.array([[0.,-1.],[1.,0.]])
slow=(np.eye(2)-1j*J)/2
fast=np.eye(2)-slow


def rotation(t):
    return np.eye(2)*cos(t)+J*sin(t)


def device(w,d,phase=0.,common=0.,bias=0.):
    # Omega = 1. d and common are fractions of the physical period.
    return (np.exp(2j*pi*w*common)*rotation(-pi/4+bias)@
             (fast+np.exp(1j*(2*pi*w*d+phase))*slow))


def watch(A,B,swapped=False):
    # A at the first positive level. B at the last negative level.
    # Build the occupied wedge and act with signed fermionic current moves.
    m=len(A)
    i,j=(1,0) if swapped else (0,1)
    V=np.zeros((2*m,m),complex)
    V[:m,:m-1]=np.delete(B,j,axis=1)
    V[m:,-1]=A[:,i]
    S={sum(1<<k for k in occ):np.linalg.det(V[list(occ)])
       for occ in combinations(range(2*m),m)}
    assert abs(inner(S,S)-1.)<1.e-10
    b=[lower(S,m,1,0,f) for f in np.eye(m)]
    rates=np.array([inner(t,t).real for t in b])
    assert all(abs(inner(z,z))<1.e-20 for t in b for row in np.eye(m)
               for z in [lower(t,m,1,0,row)])
    u,v=A[:,i],B[:,j]
    q=abs(u*np.conj(v))**2
    r=abs(np.vdot(u,v))
    err=max(abs(q-rates))
    assert err<1.e-9
    return rates,r,err


def maxima(d):
    a=sin(pi*min(.5,d))
    return a,((1+a)/2)**2,(1+a*a)/2


def sweep():
    rows=[]
    for d in np.arange(201)/200:
        p,s,err=watch(device(.5,d),device(-.5,d))
        a,b,c=maxima(d)
        err=max(err,s-a,p[0]-b,p.sum()-c)
        if d<=.5:
            err=max(err,abs(s-a),abs(p[0]-b),abs(p.sum()-c))
        assert err<1.e-9
        rows.append(dict(delay=d,first=p[0],second=p[1],bank=p.sum(),blank=1-p.sum(),
                           overlap=s,best_first=b,best_bank=c,error=err))
    save("halftime-data",rows)
    rows=[]
    for d in [0.,.25,.49,.5]:
        for bias,common,flip,eta in [(0.,0.,0,1.),(.15,0.,0,1.),(0.,.83,0,1.),
                                    (0.,0.,1,1.),(0.,0.,0,.9)]:
            for phi in [0.,.2,pi/2,pi]:
                A,B=[device(w,d,phi,common,bias) for w in [.5,-.5]]
                p,a,err=watch(A,B,flip)
                rows.append(dict(delay=d,phase=phi,bias=bias,common=common,exchange=flip,
                    efficiency=eta,overlap=a,first=eta*p[0],bank=eta*p.sum(),error=err))
    save("halftime-errors",rows)


def random_unitary(m,rng):
    Q,R=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))
    e=np.diag(R)
    return Q*(e/abs(e))[None,:]


def random_cascades():
    rng=np.random.default_rng(4109)
    rows=[]
    for m in [2,3,4]:
        for layers in [1,2,4]:
            for d in [.08,.175,.25,.40,.5,.7]:
                for trial in range(8):
                    P=[random_unitary(m,rng) for _ in range(layers+1)]
                    arms=rng.random((layers,m))
                    arms-=arms.min(axis=1)[:,None]
                    arms*=d/arms.max(axis=1).sum()
                    def circuit(w):
                        Y=P[0]
                        for X,t in zip(P[1:],arms):
                            Y=X@(np.exp(2j*pi*w*t)[:,None]*Y)
                        return Y
                    p,x,err=watch(circuit(.5),circuit(-.5))
                    a,b,c=maxima(d)
                    assert max(x-a,p[0]-b,p.sum()-c,err)<1.e-9
                    rows.append(dict(m=m,layers=layers,d=d,trial=trial,overlap=x,
                         first=p[0],bank=p.sum(),gap_angle=a-x,
                         gap_first=b-p[0],gap_bank=c-p.sum(),error=err))
    save("halftime-cascade",rows)


def clock():
    rows=[]
    for d in [.125,.25,.5]:
        for n in [4,8,16,32,64,128,256]:
            w=np.linspace(-.5,.5,n+1)
            data=np.array([device(x,d)*np.exp(-1j*pi*d*x) for x in w])
            speeds=np.linalg.norm(np.diff(data,axis=0)*n,ord=2,axis=(1,2))
            step_angle=np.arccos(np.clip(abs((data[1:,:,0].conj()*data[:-1,:,0]).sum(axis=1)),0,1))
            rows.append(dict(d=d,n=n,speed=max(speeds),speed_gap=pi*d-max(speeds),
                length=step_angle.sum(),angular_error=abs(step_angle.sum()-pi*d)))
            assert abs(step_angle.sum()-pi*d)<1.e-9
    save("halftime-clock",rows)
    rows=[]
    for n in [4,8,16,32,64,128,256]:
        phase=np.arange(n)*2*pi/n
        # Independently offset the optimum by an irrational fraction of a revolution.
        p=[watch(device(.5,.5,x+.417),device(-.5,.5,x+.417))[0][0] for x in phase]
        rows.append(dict(steps=n,peak=max(p),peak_deficit=1-max(p),mean=np.mean(p),
                         mean_error=abs(np.mean(p)-3/8)))
        assert abs(np.mean(p)-3/8)<1.e-9
    save("halftime-phase",rows)


def decision():
    lo=maxima(.25)[1]
    mid=(1+lo)/2
    g=1-mid-.02
    n=ceil(log(100)/(2*g*g))
    save("halftime-test",[dict(short=lo,ideal=1,threshold=mid,bias=.02,n=n,
            cut=int(n*mid)+1,risk=exp(-2*n*g*g),previous=exp(-2*(n-1)*g*g))])


if __name__=="__main__":
    sweep()
    random_cascades()
    clock()
    decision()
