"""A fixed incident left unit. Strict local charge, exactly one terminal unit."""
import itertools
import numpy as np
from scipy.optimize import brentq, minimize
from common import save


def candidate(K,m):
    # s[0] is the high endpoint of the physical ladder.
    if m==0:
        return 1.,np.eye(K+1)[-1]
    h=np.diag(np.full(K-1,.5),1)
    d,U=np.linalg.eigh(h+h.T)
    if m==1:
        x=np.abs(U[:,-1])
    else:
        t=.5*np.sqrt(1-m)*U[0]
        lam=brentq(lambda z: np.sum((t/(z-d))**2)-m,d[-1]+1e-14,2+1/np.sqrt(m),
                   xtol=5e-15,rtol=1e-15)
        x=U@(t/(lam-d))
        x*=np.sqrt(m)/np.linalg.norm(x)
    r=np.r_[x[::-1],np.sqrt(1-m)]
    assert np.min(r)>-1e-10
    return (1-m)**2+np.dot(r[:-1],r[1:])**2,r


def device(r,label,dest):
    # A matched input pair maps to two local output tuples (level plus multiplicity, receipt).
    K=max(label)
    out=np.zeros((2,len(label)),complex)
    for side in (0,1):
        q=np.array(label) if side==0 else K-np.array(label)
        received=[int(q[i]+1-side-q[j]) for i,j in enumerate(dest)]
        assert set(received)<={0,1} and len(set(zip(dest,received)))==len(q)
        if side:
            for i,j in enumerate(dest):
                out[received[i],j]+=r[i]
    assert abs(np.linalg.norm(out)-1)<1e-10
    return np.linalg.norm(out[1])**2,np.linalg.norm(out@r.conj())**2


def enumerate_routes(K,m):
    # Direct probabilities and constrained optimization. No secular equation.
    best=0.
    for bits in itertools.product([0,1],repeat=K):
        b=np.array((*bits,0),bool)
        if not b.any():
            continue
        D=np.zeros((2,K+1,K+1))
        for j,k in enumerate(b.astype(int)):
            D[k,j+k,j]=1
        a=(~b).astype(float)
        g=b.astype(float)
        def f(r):
            amp=(D@r)@r
            grad=-2*amp@((D+D.transpose(0,2,1))@r)
            return -amp@amp,grad
        def con(r):
            return np.array([g@(r*r)-m,a@(r*r)-(1-m)])
        def jac(r):
            return 2*np.vstack([g*r,a*r])
        start=g*np.sqrt(m/g.sum())+a*np.sqrt((1-m)/a.sum())
        sol=minimize(f,start,jac=True,method="SLSQP",bounds=[(0.,1.)]*(K+1),
                     constraints=dict(type="eq",fun=con,jac=jac),
                     options=dict(ftol=2.e-13,maxiter=400))
        assert sol.success and np.linalg.norm(con(sol.x))<1e-9,(K,m,bits,sol.message)
        best=max(best,-sol.fun)
    return best


def main():
    data=[]
    for K in (1,2,3,4,5,6,12,32,64):
        for m in sorted(set([i/50 for i in range(51)]+[.23,.71,.97,.999])):
            F,r=candidate(K,m)
            dest=list(range(1,K+1))+[K]
            rate,passed=device(r,list(range(K+1)),dest)
            assert max(abs(rate-m),abs(F-passed))<1e-9
            if m==1:
                assert abs(F-np.cos(np.pi/(K+1))**2)<1e-10
            assert F<=1-m*(1-m)+1e-10
            wrong=np.r_[np.full(K,np.sqrt(m/K)),np.sqrt(1-m)]
            control=device(wrong,list(range(K+1)),dest)[1]
            assert F>=control-1e-9
            brute=""
            if K<=6 and m in (.1,.23,.5,.71,.97):
                brute=enumerate_routes(K,m)
                assert abs(F-brute)<1e-8,(K,m,F,brute)
            extra=""
            if K==1 and m==.5:
                mr,extra=device(np.sqrt([.5,.1,.4]),[0,0,1],[2,0,2])
                assert abs(mr-m)<1e-10 and extra>F+.08
            data.append(dict(K=K,M=m,best=F,actual=passed,flat_control=control,
                             enumeration=brute,extra_label=extra))
    save("portprice-data",data)
    print([(a["K"],a["best"],a["extra_label"]) for a in data if a["M"]==.5])
    print(max(abs(a["enumeration"]-a["best"]) for a in data if a["enumeration"]!=""))


if __name__=="__main__":
    main()
