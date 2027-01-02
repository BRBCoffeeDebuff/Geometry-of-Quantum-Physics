"""Fresh independent rotations, local messages, no discarded outcomes."""
from itertools import product
import numpy as np
from common import save

pi=np.pi


def factor(k,d):
    a,b=divmod(k,d)
    return ((d-b)*np.sin(pi*a/k)+b*np.sin(pi*(a+1)/k))/(k*np.sin(pi/k))


def bound(k,ds):
    return 2/(k*np.sin(pi/k))*np.prod([factor(k,d) for d in ds])


def reference(k,ds):
    return pi/k*sum(k//d-1 for d in [*ds,2])


def strategy(k,ds,rng=None):
    # A[t,x,y] is conditional on local input t and incoming label x.
    ticks=np.arange(k)[:,None]
    last=np.array([0])
    ops=[]
    for d in ds:
        if rng is None:
            assert k%d==0
            laststep=((ticks+last)%k)//(k//d)
            A=np.eye(d)[laststep]
        else:
            A=rng.dirichlet(np.full(d,.12),size=(k,len(last)))
        ops.append(A)
        last=np.arange(d)*k//d
    terminal=np.where((ticks+last)%k<k//2,1.,-1.)
    if rng is not None:
        terminal=rng.uniform(-1,1,terminal.shape)
    return ops,terminal


def propagate(k,ops,terminal):
    # Joint distribution of actual sum modulo k and the transmitted label.
    p=np.zeros((k,1))
    p[0]=1.
    for A in ops:
        p=sum(np.roll(p@a,t,axis=0) for t,a in enumerate(A))/k
        assert abs(p.sum()-1)<1e-12
    return sum(np.roll(p@b,t) for t,b in enumerate(terminal))


def fourier(k,ops,terminal):
    w=np.exp(2j*pi*np.arange(k)/k)/k
    v=w@terminal
    for A in ops[::-1]:
        v=np.einsum("t,txy,y->x",w,A,v)
    return v[0]


def exhaust(k,d,phi):
    # One link. For each possible encoder, sum the coefficient of each
    # response before setting its optimal sign, with no arc assumption.
    t=np.arange(k)
    C=np.cos(2*pi*(t[None,:]+t[:,None])/k-phi)
    best=-1.
    for seq in product(range(d),repeat=k):
        v=np.eye(d)[list(seq)].T@C
        best=max(best,np.abs(v).sum()/k**2)
    return best


def main():
    rng=np.random.default_rng(53026)
    results=[]
    curves=[]
    for k,ds in [(12,[4]*9),(4,[2]),(6,[3]),(8,[4]),(12,[2,3,4,6]),
                 (24,[3,6,8,4,12]),(12,[12]*9),(10,[5,2]),(8,[3])]:
        phi=reference(k,ds)
        cap=bound(k,ds)
        grid=2*pi*np.arange(k)/k
        ideal=np.cos(grid-phi)
        assert abs(np.mean(ideal**2)-.5)<1e-12
        exact=exhaust(k,ds[0],phi) if len(ds)==1 else ""
        if exact!="":
            assert exact<=cap+1e-10
            if k%ds[0]==0:
                assert abs(exact-cap)<1e-10
        if k==8 and ds==[3]:
            assert exact<cap-1e-6
        worst=0.
        for _ in range(30):
            ops,last=strategy(k,ds,rng)
            z=fourier(k,ops,last)
            observed=propagate(k,ops,last)
            worst=max(worst,abs(z-(np.exp(1j*grid)@observed)/k))
            assert abs(z)<=cap+1e-10
        assert worst<1e-10
        val=""
        if all(k%d==0 for d in ds):
            ops,last=strategy(k,ds)
            observed=propagate(k,ops,last)
            val=(ideal@observed)/k
            assert abs(val-cap)<1e-10 and abs(fourier(k,ops,last)-cap*np.exp(1j*phi))<1e-10
            if ds==[4]*9:
                for j in range(k):
                    curves.append(dict(tick=j,ideal=ideal[j],best_example=observed[j]))
        results.append(dict(K=k,alphabet=".".join(map(str,ds)),reference_rad=phi,ceiling=cap,
                            achieved=val,exhaustive=exact,rule_crosscheck=worst))
    save("freshphase-checks",results)
    save("freshphase-curve",curves)
    r=[]
    for k in (12,24,96):
        for d in (2,3,4,6,8,12):
            for length in range(1,41):
                r.append(dict(K=k,d=d,links=length,ceiling=bound(k,[d]*length),
                              sharp=int(k%d==0),continuous=(2/pi)*np.sinc(1/d)**length))
    save("freshphase-data",r)
    # Independent launch simulation. A leaked sum supplies a deliberate cheat.
    k=12
    phi=reference(k,[4]*9)
    m=2**18
    digits=rng.integers(k,size=(10,m))
    label=np.zeros(m,dtype=int)
    for t in digits[:-1]:
        label=((3*label+t)%k)//3
    ans=1-2*((3*label+digits[-1])%k>=6)
    truth=np.cos(2*pi*(digits.sum(axis=0)%k)/k-phi)
    st=[]
    for name,y,pred in (("quantized",ans,bound(k,[4]*9)),("wave",truth,.5),
                        ("leaked",np.sign(truth),np.mean(abs(np.cos(2*pi*np.arange(k)/k-phi))))):
        v=truth*y
        assert abs(v.mean()-pred)<.008
        st.append(dict(model=name,launches=m,predicted=pred,mean=v.mean(),standard_error=v.std(ddof=1)/np.sqrt(m)))
    save("freshphase-trials",st)
    h=(2*np.log(100)/4096)**.5
    B=bound(k,[4]*9)
    print(st)
    print("bound, reject above, required net visibility",B,B+.02+h,2*(B+.04+2*h))


if __name__=="__main__":
    main()
