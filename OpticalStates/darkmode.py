"""48S. Measure total number behind a coherent passive filter."""
from math import sqrt, comb
from collections import Counter,defaultdict
from functools import lru_cache
import numpy as np
from scipy.stats import binom
from fullclock import witness
from common import save


def delay(phi):
    m=len(phi)
    C=np.eye(m+1,m,dtype=complex)/2
    C[1:]+=np.diag(np.exp(1j*phi))/2
    return C


def equalizer(C):
    U,s,Vh=np.linalg.svd(C,full_matrices=False)
    if s[-1]<1.e-12:return np.zeros_like(C.T)
    return (s[-1]/s[:,None])*U.conj().T


def limits(m,eff):
    return eff*np.sin(np.pi/(2*(m+1)))**2


def thin(p,eta):
    return np.array([sum(p[k]*comb(k,j)*eta**j*(1-eta)**(k-j)
                         for k in range(j,len(p))) for j in range(len(p))])


def count(U):
    # Vacuum ancillary completion, explicit bosonic amplitudes.
    r,m=U.shape
    ev,V=np.linalg.eigh(np.eye(m)-U.conj().T@U)
    assert ev.min()>-1.e-9
    B=np.vstack((U,np.sqrt(np.maximum(ev,0))[:,None]*V.conj().T))
    @lru_cache(None)
    def law(times):
        state={():1.}
        used=Counter()
        for t in times:
            used[t]+=1
            tmp=defaultdict(complex)
            for key,a in state.items():
                for j,v in enumerate(B[:,t]):
                    if abs(v)>1.e-14:
                        tmp[tuple(sorted((*key,j)))]+=a*v*sqrt((1+key.count(j))/used[t])
            state=tmp
        out=np.zeros(len(times)+1)
        for key,a in state.items():out[sum(j<r for j in key)]+=abs(a)**2
        assert abs(out.sum()-1)<1.e-8
        return out
    ret=np.zeros((2,5))
    w=witness()
    for (a,b),c in w.items():
        p=np.convolve(law(a),law(b))
        ret[int(c<0),:len(p)]+=abs(c)*p/sum((+w).values())
    return ret


def threshold(p,q,err):
    a,b=p+err,q-err
    if a>=b:return dict(bias=err,feasible=0,N='',cut='',alpha='',beta='')
    N=1
    while N<=2**48:
        # Fixed midpoint threshold for the first working power of two.
        cut=int(N*(a+b)/2)+1
        alpha=binom.sf(cut-1,N,a)
        beta=binom.cdf(cut-1,N,b)
        if max(alpha,beta)<.01:break
        N*=2
    assert max(alpha,beta)<.01
    return dict(bias=err,feasible=1,N=N,cut=cut,alpha=alpha,beta=beta)


def main():
    eff=.9
    rng=np.random.default_rng(4819)
    rows=[]
    data=[]
    p=np.array([[1,0,10,8,11],[0,4,4,12,10]])/30
    for m in range(2,9):
        eta=limits(m,eff)
        c=np.r_[0,[k/eta*(-(1-eta)/eta)**(k-1) for k in range(1,5)]]
        ideal=np.array([thin(u,eta) for u in p])
        for j in range(4):
            C=delay(np.zeros(m) if not j else rng.uniform(-np.pi,np.pi,m))
            B=equalizer(C)
            T=sqrt(eff)*B@C
            err=np.linalg.norm(T.conj().T@T-eta*np.eye(m),2)
            assert err<1.e-8 and np.linalg.norm(B,2)<=1+1.e-8
            if m==3:
                actual=count(T)
                assert np.max(abs(actual-ideal))<1.e-8
                raw=count(sqrt(eff)*C)
                assert np.max(abs(raw[0]-raw[1]))<1.e-8
                for i,s in enumerate(('A','B')):
                    for k in range(5):
                        data.append(dict(mask=j,source=s,k=k,raw=raw[i,k],direct=actual[i,k],
                                         binomial=ideal[i,k]))
            if not j:
                # A transmission-free direction defeats all equalizers.
                D=C.copy()
                D[:,-1]=0
                assert np.linalg.norm(equalizer(D))<1.e-10
                rows.append(dict(M=m,survival=eta,weak=eta/eff,
                                 strong=np.linalg.norm(C,2)**2,TV_gain=np.ptp(c),
                                 gap=ideal[1,1]-ideal[0,1],power_error=err))
                assert abs(ideal[1,1]-ideal[0,1]-4*eta**4/30)<1.e-10
        if m==3:
            save("darkmode-test",[threshold(*ideal[:,1],b) for b in [.001,0.]])
    save("darkmode-data",data)
    save("darkmode-bounds",rows)
    eta=limits(3,eff)
    C=delay(np.zeros(3))
    A=equalizer(C)
    control=[]
    for theta in [0.,.0001,.001,.01,.1,1.]:
        U=sqrt(eff)*A@delay(np.array([theta,0.,0.]))
        dev=np.linalg.norm(U.conj().T@U-eta*np.eye(3),2)
        q=count(U)
        tv=np.max(np.sum(abs(q-np.array([thin(u,eta) for u in p])),axis=1)/2)
        assert tv<=1-(1-dev)**4+1.e-8
        control.append(dict(radians=theta,operator_error=dev,TV=tv,TV_bound=1-(1-dev)**4,
                            measured_gap=q[1,1]-q[0,1]))
    save("darkmode-control",control)


if __name__=="__main__":main()
