"""48K. Passive collection and the upstream one-excitation condition."""
from math import pi,sqrt,cos,ceil,exp
from itertools import combinations_with_replacement,product
from collections import defaultdict
import numpy as np
from scipy.stats import binom
from common import save


def lift(B,n,psi):
    # Original creation operators propagated individually through the full network.
    m=B.shape[0]
    state=defaultdict(complex)
    for coeff,word in zip(psi,combinations_with_replacement(range(B.shape[1]),n)):
        start=np.zeros(B.shape[1])
        partial={(0,)*m:coeff}
        for port in word:
            start[port]+=1
            new=defaultdict(complex)
            for occ,v in partial.items():
                for j in range(m):
                    y=list(occ)
                    y[j]+=1
                    new[tuple(y)]+=v*B[j,port]*sqrt(y[j]/start[port])
            partial=new
        for occ,v in partial.items():state[occ]+=v
    return state


def matrix_power_on_bosons(B,n):
    states=list(combinations_with_replacement(range(len(B)),n))
    words=np.array(states)
    K=np.ones((len(states),len(states)),complex)
    norms=[]
    from math import factorial
    from itertools import permutations
    for word in words:
        norms.append(sqrt(np.prod([factorial(i) for i in np.bincount(word)])))
    K*=0
    for order in permutations(range(n)):
        K+=np.prod([B[words[:,k,None],words[None,:,j]] for k,j in enumerate(order)],axis=0)
    return K/np.outer(norms,norms)


def weight(t):
    y=np.array([1.])
    for p in t:y=np.convolve(y,[1-p,p])
    one=y[1] if len(y)>1 else 0.
    high=sum(z>.5 for z in t)
    direct=float(high==1)*np.prod([max(z,1-z) for z in t])
    assert direct-1.e-12<=one<=.5*(1+direct)+1.e-12
    return one,direct,high


def verify():
    rng=np.random.default_rng(4811)
    def unit(m):
        return np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))[0]
    rows=[]
    for spectrum in ([1.,.5,0.],[.86,.38,.18],[.12,.24,.37],[.93,.72,.69]):
        W=unit(3)
        B=np.vstack([unit(3)@np.diag(np.sqrt(spectrum)),
                     unit(3)@np.diag(np.sqrt(1-np.array(spectrum)))])@W
        T=B[:3].conj().T@B[:3]
        for n in range(1,5):
            words=list(combinations_with_replacement(range(3),n))
            psi=rng.normal(size=len(words))+1j*rng.normal(size=len(words))
            psi/=np.linalg.norm(psi)
            final=lift(B,n,psi)
            actual=sum(abs(z)**2 for occ,z in final.items() if sum(occ[:3])==1)
            click=sum(abs(z)**2 for occ,z in final.items() if sum(occ[:3])>=1)
            assert abs(sum(abs(z)**2 for z in final.values())-1)<1.e-9
            # Independent evaluation via polynomial on input space, no output wavefunctions.
            roots=np.exp(2j*pi*np.arange(n+1)/(n+1))
            values=[np.vdot(psi,matrix_power_on_bosons(np.eye(3)+(r-1)*T,n)@psi) for r in roots]
            generated=np.mean(values/roots).real
            prob=abs(matrix_power_on_bosons(W,n)@psi)**2
            weights=[weight([spectrum[i] for i in w]) for w in words]
            sector=prob@np.array([h==1 for p,a,h in weights])
            main=prob@np.array([a for p,a,h in weights])
            spectral=prob@np.array([p for p,a,h in weights])
            assert max(abs(spectral-actual),abs(generated-actual))<1.e-8
            assert 2*actual-1<=main+1.e-8 and main<=sector+1.e-8
            rows.append(dict(t1=spectrum[0],t2=spectrum[1],t3=spectrum[2],n=n,exact=actual,
                             generating=generated,spectral=spectral,one_high=sector,matched=main,
                             threshold=click))
    save("collectone-check",rows)


def delay(M):
    C=(np.eye(M+1,M)+np.eye(M+1,M,k=-1))/2
    T=C.T@C
    vals,U=np.linalg.eigh(T)
    theta=pi/(2*(M+1))
    h=cos(theta)**2
    x=np.arange(1,M+1)
    shape=np.sin(2*theta*x)*sqrt(2/(M+1))
    cost=np.sum(np.diff(np.r_[0,shape,0])**2)/4
    assert abs(abs(U[:,-1]@shape)-1)<1.e-9 and abs(1-cost-h)<1.e-9
    assert abs(vals[-1]-h)<1.e-9 and abs(vals[0]-(1-h))<1.e-9
    pair=weight([vals[-1],vals[0]])[0]
    return dict(M=M,maximum=h,minimum=vals[0],loss=cost,pair=pair,second=vals[-2],
                uniform=np.linalg.norm(C@np.ones(M)/sqrt(M))**2,coherent=exp(-1))


def trial(h):
    a=.5+.005
    b=h-.005
    for n in range(1,500):
        k=int(binom.ppf(.99,n,a))+1
        x=binom.sf(k-1,n,a)
        y=binom.cdf(k-1,n,b)
        if max(x,y)<.01:break
    assert max(x,y)<.01
    save("collectone-test",[dict(n=n,cut=k,alpha=x,beta=y,weak=a,sine=b)])


if __name__=="__main__":
    verify()
    save("collectone-data",[delay(m) for m in range(2,65)])
    trial(delay(8)["maximum"])
    rows=[]
    for s in [[],[.5],[.5,.5],[.5001,.5001],[1.,0.,0.],[.2]*5,[.2]*32,
              [1.,1.],[.999,.001],[.9,.05,.05]]:
        p,r,h=weight(s)
        rows.append(dict(modes=str(s),one=p,high=h,matched=r,mean=sum(s),click=1-np.prod(1-np.array(s))))
    save("collectone-controls",rows)
