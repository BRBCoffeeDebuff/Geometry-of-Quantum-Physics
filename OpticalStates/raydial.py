"""51I. Intrinsic speed for a turn, without a photon cost."""
from math import pi
import numpy as np
from scipy.integrate import quad
from common import save


def state(t,m,eps=0.,twist=0.):
    if m==2:
        x=np.stack([np.cos(t/2),np.sin(t/2)],axis=-1)
        dx=.5*np.stack([-np.sin(t/2),np.cos(t/2)],axis=-1)
    else:
        u=np.asarray(t)[...,None]-2*pi*np.arange(m)/m
        c=np.cos(u)
        good=c>1.e-14
        v=np.where(good,c,1.)
        a=np.exp(-eps/v)
        f=np.where(good,v*a,0.)
        df=np.where(good,-np.sin(u)*a*(1+eps/v),0.)
        n=np.linalg.norm(f,axis=-1,keepdims=True)
        x=f/n
        dx=(df-x*(x*df).sum(axis=-1,keepdims=True))/n
    phase=np.exp(1j*twist*np.asarray(t))[...,None]
    return phase*x,phase*(dx+1j*twist*x)


def speed(t,m,eps,twist):
    x,dx=state(t,m,eps,twist)
    return (abs(dx)**2).sum(axis=-1)-abs((x.conj()*dx).sum(axis=-1))**2


def run(N,m,eps,twist):
    step=2*pi/N
    t=(np.arange(N)+.317)*step
    x,dx=state(t,m,eps,twist)
    prob=abs(x)**2
    opp=np.roll(prob,N//2,axis=0)
    late=np.minimum(prob,opp).sum(axis=1).mean()/2
    early=(abs((x.conj()*np.roll(x,N//2,axis=0)).sum(axis=1))**2).max()
    # Chord length after optimal phase alignment, converted to FS arc.
    y=np.roll(x,-1,axis=0)
    inner=(x.conj()*y).sum(axis=1)
    dist=np.linalg.norm(x-y*(inner.conj()/abs(inner))[:,None],axis=1)
    fs=(2*np.arcsin(dist/2)/step)**2
    value=np.mean(speed(t,m,eps,twist))
    norm=np.mean((abs(dx)**2).sum(axis=1))
    if m==2:
        assert abs(value-.25)<1.e-8 and (N<6000 or abs(late-(.5-1/pi))<1.e-7)
    else:
        assert max(late,early)<1.e-10
    assert abs(norm-value-twist**2)<1.e-9
    if N>=98304 and (m==2 or eps>0):
        assert abs(fs.mean()-value)<1.e-7
    return dict(N=N,m=m,epsilon=eps,twist=twist,energy=value,lift=norm,
                chord=fs.mean(),discrepancy=abs(fs.mean()-value),late_error=late,early_overlap2=early)


def main():
    rows=[]
    for N in [96,384,1536,6144,24576,98304]:
        for m,eps,twist in [(2,0.,0.),(3,0.,0.),(4,0.,0.),(4,0.,2.375),
                             (4,.1,.2),(3,.1,0.),(4,.01,0.)]:
            rows.append(run(N,m,eps,twist))
    save("raydial-data",rows)
    tests=[]
    for m in [3,4]:
        for eps in [0.,.001,.01,.1,.5]:
            value=quad(lambda x:speed(x,m,eps,0.),0,2*pi,
                       points=np.arange(1,12)*pi/6,epsabs=1.e-10,epsrel=1.e-10,limit=500)[0]/(2*pi)
            assert value>=1-1.e-8
            if m==4 and eps==0:
                assert abs(value-1)<1.e-9
            tests.append(dict(m=m,epsilon=eps,energy=value))
    save("raydial-smooth",tests)
    t=np.linspace(0,2*pi,721)
    x,dx=state(t,4)
    save("raydial-ports",[dict(turn=a/(2*pi),**{"p"+str(i):r for i,r in enumerate(v)})
                          for a,v in zip(t,abs(x)**2)])
    print(tests,rows[-4])


if __name__=="__main__":
    main()
