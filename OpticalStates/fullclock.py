"""48R. Keeping every arrival time while tracing out two polarizations."""
from collections import Counter
from itertools import combinations_with_replacement,permutations
from math import comb
from functools import lru_cache
import numpy as np
from scipy.stats import binom
from common import save
from parityfour import full


def patterns(m,d):
    return [t for n in range(d+1) for t in combinations_with_replacement(range(m),n)]


def conv(a,b):
    c=Counter()
    for s,r in a.items():
        for t,q in b.items():
            c[tuple(sorted(s+t))]+=r*q
    return c


@lru_cache(None)
def generating(t):
    # One label, numerator with denominator 4**n. Output times indexed from zero.
    out=Counter()
    for p in set(permutations(t)):
        row={():1}
        for i,j in zip(t,p):
            if i==j:factor={():2,(i,):1,(i+1,):1}
            elif abs(i-j)==1:factor={():-1,(max(i,j),):1}
            else:row={};break
            row=conv(row,factor)
        out.update(row)
    assert min(out.values())>=0 and sum(out.values())==4**len(t)
    return out


def witness():
    w=Counter()

    def add(p,q,c):
        w[tuple(sorted((p,q)))]+=c

    for k in range(5):add((1,)*k,(),(-1)**k*comb(4,k))
    for i in (0,2):
        for k,r in enumerate([-2,4,-2]):
            add(tuple(sorted((i,1))),(1,)*k,r)
            add((i,),(1,)*(k+1),-r)
        add(tuple(sorted((i,i,1,1))),(),1)
        add(tuple(sorted((i,i,1))),(1,),-2)
        add((i,i),(1,1),1)
    add((0,1),(1,2),-2)
    add((0,1,1),(2,),1)
    add((0,),(1,1,2),1)
    assert sum(w.values())==0
    return w


def ideal(w):
    D=sum((+w).values())
    law=np.zeros((2,5),int)
    hist=[Counter(),Counter()]
    rows=[]
    for (a,b),c in w.items():
        n=len(a)+len(b)
        side=int(c<0)
        law[side,n]+=abs(c)
        for y,k in conv(generating(a),generating(b)).items():
            hist[side][y]+=abs(c)*k*4**(4-n)
        rows.append(dict(source='AB'[side],H=str(tuple(i+1 for i in a)),
                         V=str(tuple(i+1 for i in b)),n=n,weight=abs(c),denominator=D))
    assert list(law[0]-law[1])==[1,-4,6,-4,1]
    assert hist[0]==hist[1] and sum(hist[0].values())==D*256
    save("fullclock-input",rows)
    save("fullclock-data",[dict(times=str(tuple(i+1 for i in t)),num=hist[0][t],den=256*D,
                                 probability=hist[0][t]/(256*D)) for t in patterns(4,4)])
    return law/D


def thinned(a,eta):
    out=Counter()
    for t,p in a.items():
        row={():p}
        for i in t:row=conv(row,{():1-eta[i],(i,):eta[i]})
        out.update(row)
    return out


def check(w):
    rng=np.random.default_rng(4818)
    rows=[]
    for j in range(6):
        ph=rng.uniform(-np.pi,np.pi,3)
        eta=rng.uniform(.35,1,4) if j else np.ones(4)
        for flip in [0,1]:
            rows1={t:thinned(full(t,3,ph+flip*np.pi,(1,1)),eta) for t in patterns(3,4)}
            h=[Counter(),Counter()]
            for (a,b),c in w.items():
                for t,p in conv(rows1[a],rows1[b]).items():
                    h[int(c<0)][t]+=abs(c)*p/sum((+w).values())
            err=max(abs(h[0][t]-h[1][t]) for t in patterns(4,4))
            assert err<1.e-8
            rows.append(dict(case=j,port=flip,error=err,first=sum(v for t,v in h[0].items() if 0 in t),
                             minimum_eta=min(eta),maximum_eta=max(eta)))
    save("fullclock-control",rows)


def conditioning():
    rows=[]
    for m in (2,3,4,6,8):
        for cap in range(1,5):
            inp,times=patterns(m,cap),patterns(m+1,cap)
            F=np.array([[generating(t)[y]/4**len(t) for y in times] for t in inp]).T
            sv=np.linalg.svd(F,compute_uv=False)
            assert sv[-1]>1.e-10
            rows.append(dict(M=m,cap=cap,columns=len(inp),rows=len(times),
                             largest=sv[0],smallest=sv[-1],condition=sv[0]/sv[-1]))
    save("fullclock-condition",rows)


def trial(law):
    rows=[]
    for eta in (.9,1.):
        P=np.array([[comb(n,j)*eta**j*(1-eta)**(n-j) if n>=j else 0.
                     for j in range(5)] for n in range(5)])
        q=law@P
        for i,r in enumerate(q):
            rows.extend(dict(eff=eta,source='AB'[i],n=j,prob=p) for j,p in enumerate(r))
        if eta==1.:continue
        a,b=q[0,1]+.001,q[1,1]-.001
        for N in range(50,100000,10):
            cut=int(binom.ppf(.99,N,a))+1
            alpha,beta=binom.sf(cut-1,N,a),binom.cdf(cut-1,N,b)
            if max(alpha,beta)<.01:break
        assert max(alpha,beta)<.01
        save("fullclock-test",[dict(N=N,cut=cut,upper_A=a,lower_B=b,alpha=alpha,beta=beta)])
    save("fullclock-both",rows)


if __name__=="__main__":
    w=witness()
    law=ideal(w)
    check(w)
    trial(law)
    conditioning()
