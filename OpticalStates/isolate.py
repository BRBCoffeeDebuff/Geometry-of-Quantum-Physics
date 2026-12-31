"""Two constructions of a clock sequence on real action coordinates."""
from functools import lru_cache
import numpy as np
from scipy.linalg import expm, svdvals
from common import save


@lru_cache(maxsize=12)
def generator(L):
    n=np.arange(1,L-1)
    D=np.diag(np.sqrt(n*(n+2))/2,2)
    A=D-D.T
    A[0,0]=.5
    return A


def matrix(t,L,sine):
    A=generator(L)
    return expm((-A.T if sine else A)*t)


def clock(t,L,sine,M):
    # Project by quadrature AFTER evaluating on the deformed time grid.
    theta=2*np.pi*np.arange(M)/M
    h=np.arctan2(np.exp(-2*t)*np.sin(theta),np.cos(theta))
    n=np.arange(1,L+1)[:,None]
    trig=np.sin if sine else np.cos
    return (trig(n*theta)@trig(n*h).T)*(2/M)*np.sqrt(n/n.T)


def power(L,r,N,sine,grid=None,both=False):
    d=r/N
    def flow(t,k):
        return matrix(t,L,k) if grid is None else clock(t,L,k,grid)
    left=flow(d/2,sine)
    center=flow(-d,not sine)
    pair=np.linalg.matrix_power(left@center@left,N)
    if both:
        return pair,np.linalg.matrix_power(flow(d,sine)@center,N)
    return pair


def series():
    rows=[]
    for gain in (2.,1.4):
        r=np.log(gain)
        for L in [16,48,96]:
            last=None
            for N in [1,2,4,8,16,32,64]:
                E,K=0.,0.
                low=[]
                for sine in [False,True]:
                    S,U=power(L,r,N,sine,both=True)
                    T=np.eye(L)
                    T[0,0]=gain**(-1 if sine else 1)
                    E+=svdvals(S-T).sum()
                    K+=svdvals(U-T).sum()
                    low.extend([S[0,0],S[2,0],np.linalg.norm(S[1:,0]),
                                np.linalg.norm((S-T)[:,1:3])])
                er,ur=(0.,0.) if last is None else (last[0]/E,last[1]/K)
                last=(E,K)
                rows.append(dict(gain=gain,modes=L,cycles=N,symmetric=E,ordinary=K,
                                 ratio_E=er,ratio_K=ur,cos1=low[0],cos3=low[1],
                                 spill_cos=low[2],other_cos=low[3],sin1=low[4],
                                 sin3=low[5],spill_sin=low[6],other_sin=low[7]))
            assert 3.7<er<4.3 and 1.8<ur<2.2
    save("isolate-data",rows)


def compare():
    rows=[]
    for gain in [2.,1.4]:
        for N in [1,8,64]:
            for L,M in [(16,256),(32,512),(64,1024),(128,256),
                        (128,512),(128,2048),(256,4096)]:
                for sine in (False,True):
                    X=power(L,np.log(gain),N,sine)
                    Y=power(L,np.log(gain),N,sine,M)
                    err=np.linalg.norm((X-Y)[:,:3],axis=0)
                    rows.append(dict(gain=gain,cycles=N,modes=L,samples=M,
                                     probe="sin" if sine else "cos",first=Y[0,0],
                                     err1=err[0],err2=err[1],err3=err[2],
                                     high=np.linalg.norm((X-Y)[:,-1])))
                    if L==256:
                        assert max(err)<1e-8
    save("isolate-cut",rows)


def delay(L,M,r,N):
    # On the sampled sine/cosine strip, conjugate by a literal translation.
    fields=[np.zeros((L,2)) for _ in range(2)]
    fields[0][0,0]=1
    fields[1][0,1]=1
    a=np.arange(1,L+1)[:,None]*np.pi/2
    def shift(z,sign):
        x,y=z
        return [x*np.cos(a)-sign*y*np.sin(a),sign*x*np.sin(a)+y*np.cos(a)]
    A=[clock(r/(2*N),L,s,M) for s in (0,1)]
    B=[clock(-r/N,L,s,M) for s in (0,1)]
    def apply(V,z):
        return [v@f for v,f in zip(V,z)]
    for _ in range(N):
        fields=apply(A,shift(apply(B,shift(apply(A,fields),-1)),1))
    return fields[0][:,0],fields[1][:,1]


def controls():
    r,N=np.log(2.),8
    rows=[]
    for L in (32,128,512):
        M=8*L
        for name,t in [("no turn",0.),("one clock",r),("twice clock",2*r),
                       ("delay",None),("common turn",None)]:
            if name=="delay":
                pair=delay(L,M,r,N)
            elif name=="common turn":
                pair=[power(L,r,N,s)[:,0] for s in (False,True)]
            else:
                pair=[clock(t,L,s,M)[:,0] for s in (False,True)]
            x,y=pair
            if name=="twice clock":
                double=pair
            if name=="delay":
                ctrl=x[0]
                error=max(np.linalg.norm(u-v) for u,v in zip(double,pair))
                if L==512:
                    assert error<1e-8
            rows.append(dict(modes=L,samples=M,control=name,cos1=x[0],cos3=x[2],
                             spill_cos=np.linalg.norm(x[1:]),sin1=y[0],sin3=y[2],
                             spill_sin=np.linalg.norm(y[1:]),
                             delay_check=error if name=="delay" else 0.))
    save("isolate-controls",rows)
    value=x[0]
    distance=abs(value-ctrl)
    systematic,sigma,alpha=.005,3.,.01
    margin=distance/2-systematic
    assert margin>0
    count=int(np.ceil(2*sigma**2*np.log(1/alpha)/margin**2))
    save("isolate-test",[dict(gain=2,cycles=N,common=value,delay=ctrl,
                              gap=distance,midpoint=(value+ctrl)/2,bias=systematic,
                              noise=sigma,risk=alpha,repeats=count)])


if __name__=="__main__":
    series()
    compare()
    controls()
