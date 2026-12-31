"""50T. Hold the metric plane fixed while varying the optical phase area."""
from math import exp,sqrt,pi,erf,sin,sinh
import numpy as np
from common import save
from pulsebits import coherent,weights,measurement,early,optimum,project


def direct(n,c,N):
    m=c*n
    plus=coherent((n+m)/2,N)
    minus=coherent((n-m)/2,N).conj()
    states=np.array([np.kron(a,b) for a,b in zip(plus,minus)])
    G=states.conj()@states.T
    Q=np.fft.fft(states,axis=0)/4
    p=(abs(Q)**2).sum(axis=1)
    Q=Q/np.sqrt(p[:,None])
    rho=project(states@Q.conj().T)
    pay=(rho+np.roll(rho,-1,axis=0))/4
    effects=measurement(weights(n,m))
    Y=sum(a@b for a,b in zip(pay,effects))
    score=np.trace(Y).real
    err=max(abs(Y-Y.conj().T).ravel())
    Y=(Y+Y.conj().T)/2
    slack=np.linalg.eigvalsh(Y[None,:,:]-pay).min()
    goal=optimum(weights(n,m))[0]
    # Integral of boundary primitives with pi F^2 / a0 = 1.
    t=2*pi*np.arange(72)/72
    u=np.array([sqrt((n+m)/2),sqrt((n-m)/2)])[:,None]*np.cos(t)
    dv=np.array([sqrt((n+m)/2),-sqrt((n-m)/2)])[:,None]*np.cos(t)
    area=2*np.mean((u*dv).sum(axis=0))
    assert abs(area-m)<1.e-9
    target=np.array([[np.exp(-2*n*(1-np.cos((a-b)*pi/2))) for b in range(4)] for a in range(4)])
    metric=max(abs(abs(G)**2-target).ravel())
    phase=abs(G[0,1]*G[1,2]*G[2,0]-np.exp(-4*n+2j*m))
    if N>=36:
        assert max(abs(score-goal),err,-slack,metric,phase,max(abs(p-weights(n,m))))<1.e-9
    return dict(n=n,hand=c,cutoff=N,area=area,metric_error=metric,cycle_error=phase,
                score=score,goal=goal,late_error=abs(score-goal),slack=slack,hermiticity=err)


def displacement(n,d=1/sqrt(2)):
    return .5+.5*(exp(-(sqrt(n)-d)**2)-exp(-(sqrt(n)+d)**2))


def main():
    tests=[direct(n,c,N) for n in [.01,.1,.25,.7,.85,1.75,3.]
           for c in [-1,-.42,0.,.42,1.] for N in [8,18,36]]
    save("areacost-checks",tests)
    rows=[]
    for n in np.linspace(0,1.2,241):
        single=optimum(weights(n))[0]
        zero=optimum(weights(n,0))[0]
        assert abs(zero-early(n))<1.e-9
        rows.append(dict(n=n,single=single,balanced=zero,homodyne=(1+erf(sqrt(2*n)))/2,
                         displaced=displacement(n),gap=zero-single))
    save("areacost-data",rows)
    sweep=[]
    for n in [.1,.25,.5,.75,.8]:
        for c in np.linspace(0.,1.,201):
            p=optimum(weights(n,c*n))[0]
            assert abs(p-optimum(weights(n,-c*n))[0])<1.e-9
            if abs(sin(c*n))<=sinh(n)**2:
                assert abs(p-early(n))<1.e-9
            sweep.append(dict(n=n,hand=c,late=p,loss=early(n)-p))
    save("areacost-area",sweep)
    print(rows[20])


if __name__=="__main__":
    main()
