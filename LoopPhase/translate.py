"""29X. Energy sectors, return tests on two delays and frequency-change probabilities."""
from math import sqrt,pi
import numpy as np
from scipy.stats import unitary_group
from common import save
from null_cost import gate

SIZES=(1,2,4,8,3,7,16)
SEED=2912601
TOL=1.e-9
X=np.array([[0.,1.],[1.,0.]])
HAD=np.array([[1.,1.],[1.,-1.]])/sqrt(2)


def labels(N):
    return np.array([j+k for j in range(2) for k in range(N+1) for _ in (0,1)])


def index(j,k,l,N):
    return 2*(j*(N+1)+k)+l


def device(up,down):
    # At each battery level, rotate a no-flip column into a distinct
    # degenerate flag state with opposite wave energy and compensating shift.
    N=len(up)-1
    assert abs(up[0])+abs(down[-1])<TOL
    U=np.eye(4*(N+1))
    for j,rates in enumerate((up,down)):
        for k,p in enumerate(rates):
            if p>0:
                a=index(j,k,0,N)
                b=index(1-j,k+2*j-1,1,N)
                c=sqrt(max(0,1-p))
                s=sqrt(p)
                U[np.ix_([a,b],[a,b])]=[[c,-s],[s,c]]
    return U


def block_device(N,rng):
    total=labels(N)
    U=np.zeros((len(total),)*2,complex)
    for t in range(N+2):
        ids=np.where(total==t)[0]
        U[np.ix_(ids,ids)]=unitary_group.rvs(len(ids),random_state=rng)
    return U


def scores(U,w,phase=0.,dephase=False):
    N=len(w)-1
    t=labels(N)
    V=U[:,::2].reshape(2,N+1,2,2,N+1)
    # Purify a classical energy mixture by attaching orthogonal reference labels.
    ref=np.eye(N+1) if dephase else np.ones((N+1,1))
    A=np.sqrt(w)[:,None]*np.exp(1j*phase*np.arange(N+1))[:,None]*ref
    amps=np.einsum("jkabm,mr->jbkar",V,A,optimize=True)
    # Directly launch and analyze the two time states.
    arrival=np.einsum("ij,jbkar,bc->ickar",HAD,amps,HAD,optimize=True)
    err=np.array([np.linalg.norm(arrival[1-j,j])**2 for j in (0,1)])
    e=float(err.mean())
    laws=np.sum(abs(amps)**2,axis=(3,4))
    A,B,C,D=laws[0,0],laws[1,0],laws[0,1],laws[1,1]
    f=.5*(B.sum()+C.sum())
    # Output histograms grouped by whether the frequency changed.
    P,Q=A+B,D+C
    vis=np.sum(np.sqrt(A*D)+np.sqrt(B*C))
    joint=.25*(np.sum((np.sqrt(A)-np.sqrt(D))**2)+
                np.sum((np.sqrt(B)-np.sqrt(C))**2))
    battery=.25*np.sum((np.sqrt(P)-np.sqrt(Q))**2)
    E=np.arange(N+1)
    pool=(P+Q)/2
    spread=sqrt(max(0,pool@((E-E@pool)**2)))
    def floor(d):
        return .5*(1-sqrt(max(0,1-d*d)))
    width=floor(2*f/N)
    variance=floor(f/spread if spread>1.e-13 else 0.)
    comm=np.max(abs((t[:,None]-t[None,:])*U))
    balance=abs((Q-P)@E-2*f)
    flux=max(np.max(abs(A+np.r_[0.,B[:-1]]-w)),
             np.max(abs(D+np.r_[C[1:],0.]-w)))
    unit=np.max(abs(U.conj().T@U-np.eye(len(U))))
    assert max(unit,abs(.5*(1-vis)-joint),joint-e,battery-joint)<TOL
    if comm<TOL:
        assert max(balance,flux,width-battery,variance-battery)<TOL
    return dict(f=f,early=err[0],late=err[1],mean_error=e,hist_floor=joint,
                energy_floor=battery,width_floor=width,spread=spread,spread_floor=variance,
                mean_balance_error=balance,flux_error=flux,unitarity=unit,commutator=comm),laws


def recipe(N):
    k=np.arange(N+1)
    if N==1:
        w=np.array([.5,.5])
    elif N==2:
        w=np.array([.5,0.,.5])
    else:
        w=np.sin(pi*k/N)**2
        w[-1]=0.
        w/=sum(w)
    up=np.full(N+1,.4/(1-w[0]))
    up[0]=0
    return w,up,up[::-1]


def reports():
    rows=[]
    flows=[]
    tests=[]
    rng=np.random.default_rng(SEED)
    for N in (*SIZES,32,64,128):
        w,u,d=recipe(N)
        U=device(u,d)
        for name,phase,mix in (("aligned",0.,False),("quarter",pi/2,False),
                               ("scrambled",0.,True)):
            row,laws=scores(U,w,phase,mix)
            assert abs(row["f"]-.4)<TOL
            if name=="aligned":
                assert abs(row["hist_floor"]-row["mean_error"])<TOL
                for k,p in enumerate(w):
                    flows.append(dict(width=N,k=k,w=p,A=laws[0,0,k],B=laws[1,0,k],
                                      C=laws[0,1,k],D=laws[1,1,k]))
            rows.append(dict(width=N,case=name,**row))
        if N not in SIZES:
            continue
        for i in range(24):
            w=rng.dirichlet(np.ones(N+1))
            row,laws=scores(block_device(N,rng),w)
            assert row["commutator"]<TOL
            # Rebuild the very same joint histograms using only their measured fluxes.
            u=np.r_[0.,laws[1,0,:-1]]/w
            d=np.r_[laws[0,1,1:],0.]/w
            opt,F=scores(device(u,d),w)
            residual=max(np.max(abs(F-laws)),abs(opt["mean_error"]-row["hist_floor"]))
            assert residual<TOL
            tests.append(dict(width=N,sample=i,rebuilt_error=opt["mean_error"],
                              discrepancy=residual,**row))
    # An external driver rotates toward the swap without borrowing the energy.
    I=np.eye(2)
    J=np.array([[0.,-1.],[1.,0.]])
    U=sqrt(.6)*np.eye(12)+sqrt(.4)*np.kron(np.kron(X,np.eye(3)),J)
    row,_=scores(U,np.array([0.,1.,0.]))
    assert row["mean_error"]<TOL and row["commutator"]>.5
    rows.append(dict(width=2,case="external",**row))
    return rows,flows,tests


def translation():
    rows=[]
    for order in (1,2,3,5):
        # A binomial spectral packet. Evaluate cross amplitude by summing
        # modes, independently of the trigonometric formula.
        from scipy.stats import binom
        k=np.arange(order+1)
        w=binom.pmf(k,order,.5)
        for u in (0.,.02,.1,.5,1.,pi):
            amp=(w*(-1.)**k)@np.exp(-1j*u*k)
            exact=abs(np.sin(.5*u))**order
            assert abs(abs(amp)-exact)<TOL
            rows.append(dict(order=order,offset=u,overlap=abs(amp),analytic=exact,
                             energy_cross=abs((w*(-1.)**k)@k)))
    return rows


def design():
    upper=.4+.5*np.hypot(.8,.4)
    ideal=.8+.2*.4
    plan=gate("mixed",upper+.002,ideal-.002,.01,.95,.002)
    rng=np.random.default_rng(SEED+1)
    rows=[]
    for name,p in (("width_bound",upper+.002),("external",ideal-.002)):
        y=rng.binomial(plan["launches"],p,50000)
        rows.append(dict(**plan,case=name,rate=p,replications=len(y),
                         rejected=np.mean(y>=plan["cutoff"])))
    return rows


if __name__=="__main__":
    data,flows,tests=reports()
    save("translate-data",data)
    save("translate-flux",flows)
    save("translate-check",tests)
    save("translate-overlap",translation())
    save("translate-cost",design())
