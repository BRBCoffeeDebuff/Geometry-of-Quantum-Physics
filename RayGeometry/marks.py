"""Record a bank configuration, then recover the pair. No conditioning on storage."""
from math import pi,sqrt,cos,ceil,log,exp
from itertools import combinations
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from common import save,read


def frontier(m,p,q):
    # p,q are lower limits for occupied-set and ordered-pair guesses.
    p=max(1/m,p)
    q=max(1/(2*m),q)
    if q<p/2:
        q=p/2
    elif p<q+(1-q)/(2*m-1):
        p=q+(1-q)/(2*m-1)
    p=min(p,1.)
    F=(sqrt(q)+sqrt(max(0.,p-q))+sqrt((2*m-2)*(1-p)))**2/(2*m)
    return F,p,q


def amplitude(m,p,q):
    # Orthogonal meter outcomes, square-root conditional probabilities.
    n=2*m
    A=np.full((n,n),sqrt(max(0.,1-p)/max(1,n-2)))
    A[np.arange(n),np.arange(n)^1]=sqrt(max(0.,p-q))
    np.fill_diagonal(A,sqrt(q))
    return A


def mark_table(m):
    n=2*m
    label=np.arange(n)
    phase=np.ones((n,1)); phase[::2]*=-1
    # Copy a perfectly correlated report or let two independent erasure flags decide.
    ans=[("energy",np.ones((n,1))),("sites",np.eye(m)[label//2]),
         ("ordered",np.eye(n)),("same_phase_kick",phase),
         ("shared_erasure",np.column_stack((np.ones(n),np.eye(n)))/sqrt(2)),
         ("independent_erasure",np.column_stack((np.ones(n),sqrt(3)*np.eye(n)))/2)]
    if m>1:
        for p,q in ((.8,.6),(.9,.3),(.47,.45)):
            _,u,v=frontier(m,p,q)
            ans.append((f"joint_{p}_{q}",amplitude(m,u,v)))
    return ans


def apparatus(M):
    # Independently number all legal locations in a single-occupancy bank.
    # 0 is outside the bank. -1,-1 denotes the extra source state.
    pairs=[p for i,j in combinations(range(1,M+1),2) for p in ((i,j),(j,i))]
    states=[(0,0),(-1,-1)]+[(i,0) for i in range(1,M+1)]+[(0,i) for i in range(1,M+1)]+pairs
    pos={s:i for i,s in enumerate(states)}
    links=[]
    for k in (0,1):
        row=[]; col=[]; vals=[]
        for j,(a,b) in enumerate(states):
            if (a,b)[k] not in (0,-1):
                continue
            other=max(0,(b,a)[k])
            for place in range(1,M+1):
                if place==other:
                    continue
                dst=(place,other) if k==0 else (other,place)
                row.append(pos[dst]); col.append(j)
                c=(sqrt(3) if k==0 else -1/sqrt(3)) if a==-1 else 1.
                vals.append(c/sqrt(M))
        X=coo_matrix((vals,(row,col)),shape=(len(states),len(states))).tocsr()
        links.append(X+X.T)
    return links,len(pairs)


def operate(links,X,back,nstep):
    A,B=links
    def rhs(t,z):
        v=z.reshape(X.shape)
        # Same prescribed angles, derivative evaluated in reversed time on readout.
        a=cos(pi/2-t if back else t)
        b=3*a*a/sqrt(1+a*a+a**4)
        return ((1j if back else -1j)*(A@v+b*(B@v))).ravel()
    sol=solve_ivp(rhs,(0.,pi/2),X.astype(complex).ravel(),rtol=3e-11,atol=3e-13,
                  method="DOP853",max_step=pi/(2*nstep))
    assert sol.success
    return sol.y[:,-1].reshape(X.shape)


def path():
    baseline={int(r["M"]):float(r["final"]) for r in read("array-data")
              if r["kind"]=="blocked" and r["r"]=="3"}
    data=[]
    grid=[]
    for M in (2,4,8,16):
        links,n=apparatus(M)
        m=n//2
        D=links[0].shape[0]
        init=np.zeros(D); init[0]=1
        x=operate(links,init,False,8)
        mass=np.linalg.norm(x[-n:])**2
        assert abs(mass**2-baseline[M])<1e-8
        for name,V in mark_table(m):
            assert max(abs((abs(V)**2).sum(axis=1)-1))<1e-11
            y=np.zeros((D,V.shape[1]),complex)
            # Only an empty first source can contribute to the final target.
            # Do not normalize this component.
            y[-n:]=x[-n:,None]*V
            if M<=8:
                z=operate(links,y,True,8)
                prob=np.linalg.norm(z[0])**2
                assert abs(np.linalg.norm(z)**2-mass)<1e-8
            else:
                # Contract with the target evolved through the adjoint read.
                prob=np.linalg.norm(operate(links,init,False,24).conj()@y)**2
            contrast=np.linalg.norm(V.mean(axis=0))**2
            expect=baseline[M]*contrast
            assert abs(prob-expect)<1e-8
            data.append(dict(M=M,kind=name,available=mass,base=baseline[M],contrast=contrast,
                             predicted=expect,direct=prob,error=abs(prob-expect)))
        if M==8:
            for k in (1,4,12,36,96):
                x=operate(links,init,False,k)
                y=np.zeros((D,n),complex)
                y[-n:]=np.diag(x[-n:])
                z=operate(links,y,True,k)
                grid.append(dict(steps=k,stored=np.linalg.norm(x[-n:])**2,
                    write_norm=abs(np.linalg.norm(x)**2-1),read_norm=abs(np.linalg.norm(y)**2-np.linalg.norm(z)**2),
                    err=abs(np.linalg.norm(z[0])**2-baseline[M]/n)))
    save("marks-data",data)
    save("marks-grid",grid)
    p=baseline[8]/28
    q=p/2
    margin=(p-q)/2-.002
    n=ceil(log(100)/(2*margin**2))
    save("marks-test",[dict(sites=p,ordered=q,bias=.002,cut=(p+q)/2,n=n,risk=exp(-2*n*margin**2))])


def guess(V,dirs,coarse):
    # Optimize an actual, finite qubit measurement by linear programming.
    # Each effect is a nonnegative multiple of (I+d.sigma)/2.
    x,y=V.T
    pts=np.column_stack((2*(x.conj()*y).real,2*(x.conj()*y).imag,abs(x)**2-abs(y)**2))
    probs=(1+pts@dirs.T)/2/len(V)
    if coarse:
        probs=probs.reshape(-1,2,len(dirs)).sum(axis=1)
    score=np.max(probs,axis=0)
    K=np.vstack((np.ones(len(dirs)),dirs.T))
    res=linprog(-score,A_eq=K,b_eq=[2.,0.,0.,0.],bounds=(0,None),method="highs")
    assert res.success
    return -res.fun


def bound_checks():
    rows=[]
    for m in (1,2,6,28,120):
        for p,q in ((.8,.6),(.9,.3),(.47,.45),(1.,.5),(.55,.34),(0.,0.),(1.,1.)):
            F,u,v=frontier(m,p,q)
            A=amplitude(m,u,v)
            fine=np.trace(A*A)/(2*m)
            coarse=fine+np.mean(A[np.arange(2*m),np.arange(2*m)^1]**2)
            same=np.linalg.norm(A.mean(axis=0))**2
            assert abs(F-same)<1e-10 and coarse>=p-1e-12 and fine>=q-1e-12
            rows.append(dict(m=m,site_min=p,ordered_min=q,site=coarse,ordered=fine,
                             bound=F,constructed=same,ordered_only=frontier(m,0.,q)[0],
                             site_only=frontier(m,p,0.)[0]))
    save("marks-curve",rows)
    seed=340221
    rng=np.random.default_rng(seed)
    d=rng.normal(size=(160,3))
    d/=np.linalg.norm(d,axis=1,keepdims=True)
    dirs=np.vstack((d,-d,np.eye(3),-np.eye(3)))
    results=[]
    for m in (2,3,6):
        for j in range(20):
            V=rng.normal(size=(2*m,2))+1j*rng.normal(size=(2*m,2))
            V[:,0]+=j%4
            V/=np.linalg.norm(V,axis=1,keepdims=True)
            p=guess(V,dirs,True)
            q=guess(V,dirs,False)
            F=frontier(m,p,q)[0]
            contrast=np.linalg.norm(V.mean(axis=0))**2
            assert F+1e-9>=contrast
            results.append(dict(seed=seed,m=m,j=j,site=p,ordered=q,bound=F,actual=contrast))
    save("marks-lp",results)
    control=[]
    for f in (1/56,.1,.5,.9,1.):
        weights=np.r_[f,np.full(55,(1-f)/55)]
        for kind,V in mark_table(28)[:4]:
            control.append(dict(first=f,kind=kind,contrast=np.linalg.norm(weights@V)**2))
    save("marks-bias",control)


if __name__=="__main__":
    path()
    bound_checks()
