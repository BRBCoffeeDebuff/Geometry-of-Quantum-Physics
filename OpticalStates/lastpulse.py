"""53V. Keeping one energy-conserving source for an unknown number of pulses."""
from math import sqrt
import numpy as np
from energywalk import transitions,target
from common import save


def rule(p,J,H):
    K=transitions(p,J,H)
    ev,V=np.linalg.eig(K)
    u=np.argmax(ev.real)
    lam=ev[u].real
    r=V[:,u].real/V[H,u].real
    assert min(r)>0 and np.max(abs(K@r-lam*r))<1e-11
    Q=K*r[None,:]/(lam*r[:,None])
    Q/=Q.sum(axis=1)[:,None]
    pi=np.linalg.solve(np.eye(len(K))-Q.T+np.ones_like(Q),np.ones(len(K)))
    assert min(pi)>0 and abs(pi.sum()-1)<1e-10
    return K,lam,r,Q,pi


def small(K,Q,H,m):
    # Enumerate all branches via direct scalar amplitudes.
    paths=[(H,1.,1.)]
    for _ in range(m):
        paths=[(j,v*sqrt(K[i,j]),w*sqrt(Q[i,j]))
               for i,v,w in paths for j in np.flatnonzero(K[i])]
    assert abs(sum(w*w for i,v,w in paths)-1)<1e-10
    return sum(w*v for i,v,w in paths)**2/sum(v*v for i,v,w in paths)


def run():
    p=target()[1]
    data=[]
    controls=[]
    readings=[]
    for name,w,J,H in [("nine",p,4,4),("asymmetric",p,3,7),("wide",p,16,16),
                       ("biased",np.array([.2,.3,.5]),3,2),
                       ("periodic",np.array([.5,0.,.5]),2,2)]:
        K,lam,r,Q,pi=rule(w,J,H)
        L=K/K.sum(axis=1)[:,None]
        i=np.arange(len(r))
        effect=np.where(L[H]>Q[H],1,0)
        readings.append(dict(name=name,J=J,H=H,event=" ".join(str(v-H) for v in i[effect>0]),
                             one=L[H]@effect,perron=Q[H]@effect,
                             distance=.5*sum(abs(L[H]-Q[H]))))
        bound=(pi@(1/np.sqrt(r)))**2/(pi@(1/r))
        affinity=sum(np.sqrt(L[H]*Q[H]))
        A=np.sqrt(L*Q)
        sign=np.where(i[:,None]==i[None,:],1,-1)
        # Flip all nonzero shifts. With no waits that can be an overall phase.
        B=sign*Q
        controls.append(dict(name=name,rate=lam,limit_if_primitive=bound,
                             first_then_perron=affinity**2*bound,
                             repeating_affinity_rate=max(abs(np.linalg.eigvals(A)))**2,
                             phase_rate=max(abs(np.linalg.eigvals(B)))**2))
        e=np.eye(len(r))[H]
        h=np.ones(len(r))
        for m in [1,2,3,4,8,16,32,64,128,256,512,1024,2048,4096,8192,8193,32768]:
            # Matrix powers in the stochastic normalization avoid rare-event underflow.
            law=e@np.linalg.matrix_power(Q,m)
            denom=law@(1/r)
            def score(a):
                return (abs(a)@(1/np.sqrt(r)))**2/denom
            optimum=score(law)
            local=score(e@np.linalg.matrix_power(A,m))
            early=score(e@A@np.linalg.matrix_power(Q,m-1))
            phase=score(e@np.linalg.matrix_power(B,m))
            # A distinct calculation using killed paths divided by lambda each step.
            survival=np.linalg.matrix_power(K/lam,m)@h
            backward=(np.linalg.matrix_power(K/lam,m)@np.sqrt(r))[H]**2/survival[H]
            err=abs(backward-optimum)
            if m<=3:
                err=max(err,abs(small(K,Q,H,m)-optimum))
            assert err<1e-9 and max(optimum,local,early,phase)<1+1e-9
            data.append(dict(name=name,m=m,perron=optimum,local=local,early=early,
                             phase=phase,log_survival=m*np.log(lam)+np.log(denom),error=err))
        if name!="periodic":
            assert abs(early-affinity**2*bound)<1e-8 and abs(optimum-bound)<1e-8
    save("lastpulse-data",data)
    save("lastpulse-rules",controls)
    save("lastpulse-first",readings)
    print(controls[0],max(t["error"] for t in data),readings[3])


if __name__=="__main__":
    run()
