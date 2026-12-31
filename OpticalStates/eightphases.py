"""46H. Sharp population compatible with a finite circle of quiet tests."""
from math import exp,sqrt,factorial,log,ceil,pi
import numpy as np
from common import save

t=sqrt(2)
a=t*exp(-t)


def weights(M):
    q=np.array([exp(-t)*t**k/factorial(k) for k in range(90)])
    b=max(sum(q[k::M]) for k in range(M) if k!=1)
    c=sum(q[M+1::M])
    D=a-b+a*c/(b-c)
    F=(a-b)/D if a>b else 0.
    return b,c,D,F


def direct(M,N):
    # Actual probes, no number class reduction.
    ph=np.arange(M)*2*pi/M
    W=np.array([np.exp(-t/2)*(sqrt(t)*np.exp(1j*ph))**k/sqrt(factorial(k))
                for k in range(N+1)]).T
    A=W.conj().T@W/M
    P=np.zeros_like(A)
    P[1,1]=1
    def objective(k):
        return np.linalg.eigvalsh(k*A-P)[-1]-k*a
    # Convex dual has a corner. Shrink an enclosing interval directly.
    left,right=0.,36.
    for _ in range(94):
        x=(2*left+right)/3
        y=(left+2*right)/3
        if objective(x)<objective(y):
            right=y
        else:
            left=x
    return W,A,P,max(0.,-objective((left+right)/2))


def adversary(M,W,b,c,D,F):
    N=W.shape[1]-1
    indices=np.arange(N+1)
    Y=W[0].real*(indices%M==0)
    Y=Y/np.linalg.norm(Y)
    X=np.zeros_like(Y)
    if b>=a:
        X[0],X[M]=W[0,M].real,-W[0,0].real
        X/=np.linalg.norm(X)
        states=[sqrt(a/b)*Y,sqrt(1-a/b)*X]
    else:
        X[1]=sqrt(F)
        X+=sqrt(a*F)/(b-c)*W[0].real*((indices%M==1)&(indices>1))
        states=[X,sqrt(max(0.,1-F-a*F*c/(b-c)**2))*Y]
    trace=sum(np.vdot(v,v).real for v in states)
    quiet=sum(abs(W@v)**2 for v in states)
    return abs(trace-1),max(abs(quiet-a))


def evaluate():
    checks=[]
    cases=[]
    for m in [2,3,4,5,6,7,8,9,10,12]:
        b,c,D,F=weights(m)
        cases.append(dict(phases=m,a=a,b=b,c=c,slope=D,population=F,
                          deficit=1-F))
        for N in (m,m+1,m+4,2*m+4,24,46):
            W,A,P,opt=direct(m,N)
            trace,err=adversary(m,W,b,c,D,F)
            violation=np.linalg.eigvalsh(A-b*np.eye(N+1)-D*P)[-1]
            if N>=24:
                assert max(trace,err,abs(opt-F),violation)<1.e-9
            checks.append(dict(phases=m,cutoff=N,dual=opt,dual_error=abs(opt-F),
                             trace_error=trace,quiet_error=err,max_eig=violation))
    save("eightphases-data",cases)
    save("eightphases-checks",checks)


def exposure():
    rows=[]
    for u in np.linspace(.5,2.5,251):
        q=np.array([exp(-u)*u**j/factorial(j) for j in range(32)])
        rows.append(dict(t=u,first=q[1],rival=max(q[0],max(q[2:])),gap=q[1]-max(q[0],max(q[2:]))))
    save("eightphases-gap",rows)
    b,c,D,F=weights(8)
    upper=b+.5*D+.007
    lower=a-.007
    assert upper<lower
    n=ceil(2*log(100)/(lower-upper)**2)
    midpoint=(upper+lower)/2
    save("eightphases-test",[dict(lower=lower,upper=upper,threshold=midpoint,
                                   launches=n,cut=ceil(n*midpoint))])


if __name__=="__main__":
    evaluate()
    exposure()
