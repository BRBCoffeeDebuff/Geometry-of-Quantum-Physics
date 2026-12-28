"""Check a thermal gap from the transition region and its direct neighbors."""
from math import exp,log,sqrt
import numpy as np
from scipy.linalg import expm
from common import save
from swap import experiments,outcome_score,coefficients

X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
I=np.eye(2)
N=np.diag([0.,1.])
t=np.array([[0.,0.],[1.,0.]])
beta0=log(4)
eps=.25


def embed(size,sites):
    op=np.eye(1)
    for i in range(size):
        op=np.kron(op,sites.get(i,I))
    return op


def model(size,lam,kind):
    H=embed(size,{0:N})+lam*embed(size,{0:Z,1:Z})
    for i in range(1,size):
        if kind!="empty":
            H=H+.27*embed(size,{i:X})
            if i<size-1:
                H=H+.40*embed(size,{i:Z,i+1:Z})
        if kind=="complex":
            H=H+.08*i*embed(size,{i:Y})+.13*embed(size,{i:Z})
            if i<size-1:
                H=H+.24*embed(size,{i:X,i+1:Y})
    return H,embed(size,{0:t})


def marginal(matrix,d):
    k=len(matrix)//d
    return np.trace(matrix.reshape(d,k,d,k),axis1=1,axis2=3)


def residual(r,T,c):
    return r@T-c*T@r


def gap(H,T,beta):
    # Full energy eigenbasis calculation for comparison only.
    e,U=np.linalg.eigh(H)
    rates=np.abs(U.conj().T@T@U)**2
    weight=np.exp(-beta*e)
    weight/=weight.sum()
    rates*=weight[None,:]
    error=e[:,None]-e[None,:]-1
    costs=error*(-np.expm1(-beta*error))*exp(-beta)
    return rates.sum(),rates[abs(error)>=eps].sum()/rates.sum(),(rates*costs).sum()


def evaluate(size,lam,kind,beta):
    H,T=model(size,lam,kind)
    r=expm(-beta*H)
    r=r/np.trace(r)
    c=exp(-beta)
    q=marginal(r,4)
    U=np.kron(t,I)
    A,wrong,damage=gap(H,T,beta)
    y=-2*lam*np.kron(t,Z)
    assert np.linalg.norm(H@T-T@H-T-np.kron(y,np.eye(len(H)//4)))<1e-10
    xr=residual(q,U,c)
    local=-np.vdot(y,xr).real
    w=np.linalg.norm(xr)**2
    single=np.linalg.norm(residual(marginal(r,2),t,c))**2
    full=np.linalg.norm(residual(r,T,c))**2
    bound=np.linalg.norm(y)*sqrt(w)/(c*A*eps*(-np.expm1(-beta*eps)))
    P=experiments(np.kron(q,q),U)
    swap=outcome_score(P,beta)
    D=expm(.37j*np.kron(X,Y))
    rotated=np.linalg.norm(residual(D@q@D.conj().T,D@U@D.conj().T,c))**2
    assert abs(local-damage)<1e-10 and abs(w-swap)<1e-10 and abs(w-rotated)<1e-10
    assert wrong<=bound+1e-10
    if kind!="complex":
        assert single<1e-10
    if lam==0:
        assert max(w,wrong)<1e-10
    else:
        assert w>1e-10
    if kind=="empty":
        assert abs(full*2**(size-2)-w)<1e-10
    info=np.trace(q@q).real
    return dict(spins=size,lam=lam,exterior=kind,beta=beta,success=A,one_site=single,
               two_site=w,global_score=full,swap=swap,rotated=rotated,local_contraction=local,
               spectral_cost=damage,wrong_quarter=wrong,raw_bound=bound,purity_region=info),P


def broken():
    size=5
    H,T=model(size,.35,"uniform")
    H0,_=model(size,0.,"uniform")
    v=expm(-beta0*H0)
    r=v/np.trace(v)
    c=exp(-beta0)
    zero=np.linalg.norm(residual(marginal(r,4),np.kron(t,I),c))**2
    # Use identity on every exterior spin to make an exactly stationary,
    # non-Gibbs counterexample for the true interacting Hamiltonian.
    s=np.kron(np.diag([1.,c])/(1+c),np.eye(2**(size-1))/(2**(size-1)))
    rows=[]
    for name,rho in (("wrong_bath",r),("stationary",s)):
        w=np.linalg.norm(residual(marginal(rho,4),np.kron(t,I),c))**2
        assert max(w,zero)<1e-10
        rows.append(dict(case=name,score=w,stationarity_defect=np.linalg.norm(rho@H-H@rho),
                         mechanical_defect=np.linalg.norm(H@T-T@H-T,2)))
    assert rows[-1]["stationarity_defect"]<1e-10
    save("local-broken",rows)


def main():
    n=2**22
    rng=np.random.default_rng(3305001)
    data=[]
    tests=[]
    for size in range(2,7):
        for lam in (0.,.05,.35):
            for kind in ("uniform","empty","complex"):
                for beta in (.2,beta0,2.7):
                    row,P=evaluate(size,lam,kind,beta)
                    data.append(row)
                    if size==6 and kind=="uniform" and beta==beta0:
                        counts=np.array([rng.multinomial(n,p) for p in P])
                        estimate=outcome_score(counts/n,beta)
                        w=coefficients(beta)
                        margin=max(0,row["two_site"]-.0045)
                        tests.append(dict(lam=lam,N=n,score=row["two_site"],estimate=estimate,
                          reject=estimate>.004,false_alarm=exp(-n*.0035**2/(2*w@w)),
                          miss=exp(-n*margin**2/(2*w@w)),
                          **{k+"_"+j:x for k,a in zip(("reverse","up","first"),counts)
                             for j,x in zip(("pos","neg","fail"),a)}))
    save("local-data",data)
    save("local-test",tests)
    broken()


if __name__=="__main__":
    main()
