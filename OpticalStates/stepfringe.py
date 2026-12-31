"""Windowed cosine score for a fixed discrete stochastic delay step."""
import numpy as np
from common import save

pi=np.pi


def ceiling(d,K,n):
    assert K>=2 and K%2==0
    trivial=2/(K*np.sin(pi/K))
    if d>=K:
        return trivial
    q=2*pi/K
    u=1+2*d/(pi*pi*(1-d/K)**2)
    return min(trivial,2*(u+2*q/np.sin(pi/K))/(2*pi*n*np.cos(pi/K)))


def block(P,K,n):
    d=len(P)
    I=np.eye(d)
    A=np.block([[P*np.exp(-2j*pi/K),I],[0*I,I]])
    return np.linalg.matrix_power(A,n*K)[:d,d:]/(n*K)


def direct(P,j,b,K,n):
    mu=np.eye(len(P))[j]
    s=0j
    for r in range(n*K):
        s+=np.exp(-2j*pi*r/K)*(mu@b)
        mu=mu@P
    return s/(n*K)


def shift(d):
    return np.roll(np.eye(d),1,axis=1)


def clock(d,K):
    Q=shift(d)
    # The chord between staying put and jumping, crossed by the target ray.
    s=np.sin(2*pi/K)
    t=np.sin(2*pi*(1/d-1/K))
    p=s/(s+t)
    return (1-p)*np.eye(d)+p*Q


def cases(d,K,rng):
    P=shift(d)
    yield "permutation",P
    yield "freeze",np.eye(d)
    yield "skip",.999*(P@P)+.001*np.eye(d)
    yield "resonant",clock(d,K)
    yield "traps",np.where((np.arange(d)%5==0)[:,None],np.eye(d),P)
    jump=rng.random((d,1))
    yield "unequal",jump*P+(1-jump)*np.eye(d)
    yield "sparse",rng.dirichlet(np.ones(d)*.08,size=d)


def main():
    rng=np.random.default_rng(53025)
    rows=[]
    for K in (32,64,128,50,94,126):
        for d in (4,8,16,32,7,17,31):
            for name,P in cases(d,K,rng):
                assert abs(P.sum(axis=1)-1).max()<1e-12 and P.min()>=0
                for n in (3,16):
                    F=block(P,K,n)
                    i=abs(F.real).sum(axis=1).argmax()
                    b=np.sign(F[i].real)
                    z=F@b
                    err=abs(z[i]-direct(P,i,b,K,n))
                    assert err<1e-8 and max(abs(z))<=ceiling(d,K,n)+1e-9
                    rows.append(dict(K=K,n=n,d=d,network=name,score=z[i].real,
                                     cap=ceiling(d,K,n),difference=err))
    save("stepfringe-networks",rows)
    scan=[]
    d,n=32,16
    for K in list(range(32,322,2))+[512,1024,4096,65536,1048576]:
        Q=clock(d,K)
        F=block(Q,K,n)
        y=np.cos(2*pi*np.arange(d)/d)
        val=(F@y)[0].real
        rule=ceiling(d,K,n)
        limit=2*(5+2*d/pi**2)/(2*pi*n)
        assert val<=rule+1e-9
        scan.append(dict(K=K,n=n,d=d,score=val,bound=rule,limit=limit,
                         max_step_tv=.010/(K*n-1),settings=K*n))
    save("stepfringe-data",scan)
    assert abs(scan[0]["score"]-.5)<1e-11 and abs(scan[-1]["bound"]-limit)<1e-4
    escape=[]
    for K in (2,4,8,16,32,50,94,126,128):
        P=shift(K)
        b=np.cos(2*pi*np.arange(K)/K)
        a=direct(P,0,b,K,n)
        assert abs(a-(1 if K==2 else .5))<1e-10
        escape.append(dict(K=K,d=K,n=n,score=a.real,cap=ceiling(K,K,n)))
    save("stepfringe-escape",escape)
    B=ceiling(32,128,16)
    h=np.sqrt(2*np.log(100)/4096)
    print("bound, radius, threshold, ideal lower",B,h,B+.02+h,.48-h)
    assert B+.02+h<.48-h
    assert abs((np.cos(np.arange(2048)*2*pi/128)**2).mean()-.5)<1e-12
    print("max error",max(r["difference"] for r in rows))
    print("worst tested",max(r["score"] for r in rows if r["K"]==128 and r["n"]==16))
    print("first covered",next(r for r in scan if r["bound"]+.02+h<.48-h))


if __name__=="__main__":
    main()
