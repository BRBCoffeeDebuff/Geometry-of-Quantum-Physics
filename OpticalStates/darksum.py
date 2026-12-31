"""45E. Finite dark-list constraints in the absence of a Born rule."""
from itertools import combinations, combinations_with_replacement
from math import exp,pi
import numpy as np
from scipy.sparse import coo_matrix
from scipy.optimize import linprog
from common import save


def build(n,paths):
    # Units w=1/8, with 2n halvings. K depends on magnitudes and relative sign.
    w=4**n
    terms=[2**j for j in range(2*n+2)]
    symbols=[(v,) for v in terms]
    for x,y in combinations_with_replacement(terms,2):
        symbols.extend([(x,y,-1),(x,y,1)])
    codes={q:j for j,q in enumerate(symbols)}
    def row(S):
        idx=[codes[abs(x),] for x in S]
        for x,y in combinations(S,2):
            idx.append(codes[min(abs(x),abs(y)),max(abs(x),abs(y)),1 if x*y>0 else -1])
        return idx
    lists=set()
    def include(S):
        for k in range(1,min(paths,len(S))+1):
            for part in combinations(S,k):
                if sum(abs(x) for x in part)>8*w:
                    continue
                lists.add(min(tuple(sorted(part)),tuple(sorted(-x for x in part))))
    N=(w,w,-2*w)
    for v in terms:
        T=(v,v,-2*v)
        include((v,)*min(paths,8*w//v))
        include(N+(v,-v))
        for u in terms:
            include((v,-v,u,-u))
        if 2*v in terms:
            include(T)
            include(N+T)
        if 4*v in terms:
            include(T+(2*v,2*v,-4*v))
            include((-v,-v,4*v))
    i,j,dark=[],[],[]
    for S in sorted(lists):
        z=row(S)
        i.extend([len(dark)]*len(z))
        j.extend(z)
        dark.append(sum(S)==0)
    M=coo_matrix((np.ones(len(j)),(i,j)),shape=(len(dark),len(codes))).tocsr()
    target=np.zeros(len(codes))
    for s in N:
        target[row((s,w))[-1]]+=1
    trial=np.array([s[0]**2 if len(s)==1 else 2*s[0]*s[1]*s[2] for s in symbols],float)/(8*w)**2
    val=M@trial
    assert max(abs(val[dark]))<1e-10 and min(val)>=-1e-10 and max(val)<=1+1e-10
    assert abs(target@trial)<1e-10
    return M,np.array(dark),target


def finite():
    from scipy.sparse import vstack
    out=[]
    for paths in (4,5,6):
        for n in range(6):
            M,dark,c=build(n,paths)
            for eps in ((0.,1e-6,1e-4) if paths==6 else (0.,)):
                def fit(t):
                    r=linprog(t,A_ub=vstack((M,-M)),
                              b_ub=np.r_[np.where(dark,eps,1.),np.zeros(len(dark))],
                              bounds=(None,None),method="highs",
                              options={"primal_feasibility_tolerance":1e-9,
                                       "dual_feasibility_tolerance":1e-9})
                    assert r.success
                    return r.fun
                low=fit(c)
                high=-fit(-c)
                if paths==6:
                    bound=min(2.**(-m)*(1+30*eps)/36+14*4**m*eps for m in range(n+1))
                    assert max(abs(low),abs(high))<=bound+1e-8
                out.append(dict(paths=paths,n=n,levels=2*n+2,min_amp=1/(8*4**n),
                        constraints=M.shape[0],coefficients=M.shape[1],
                        eps=eps,lower=low,upper=high,proof=bound if paths==6 else ""))
    save("darksum-lp",out)


def hypothetical(z):
    # A modified isolated response on contributions beyond the cancellation limit.
    return .5*abs(np.sum(z,axis=1))**2+2*(np.maximum(0,2*abs(z)-1)*(1-abs(z))).sum(axis=1)


def checks():
    rows=[]
    for n in (256,4096,32768):
        rng=np.random.default_rng(4505)
        for k in (2,3,4,5,6):
            z=rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))
            z[:,-1]=-z[:,:-1].sum(axis=1)
            z/=abs(z).sum(axis=1)[:,None]
            dark=max(hypothetical(z))
            assert dark<1e-8
            w=rng.dirichlet(np.ones(k)*.3,size=n)
            z=w*np.exp(2j*pi*rng.random((n,k)))
            q=hypothetical(z)
            assert max(q)<=1+1e-8 and min(q)>=0
            A,B,C=z[:,:1],z[:,1:2],z[:,2:]
            I=q-hypothetical(z[:,:2])-hypothetical(np.column_stack((A,C)))-hypothetical(z[:,1:])
            I+=hypothetical(A)+hypothetical(B)+hypothetical(C)
            assert max(abs(I))<1e-8
            rows.append(dict(seed=4505,n=n,paths=k,max_dark=dark,third=max(abs(I)),
                             largest=max(q),largest_change=max(abs(q-.5*abs(z.sum(axis=1))**2))))
    save("darksum-check",rows)
    t=np.linspace(0.,1.,401)
    save("darksum-data",[dict(r=x,ordinary=.5*x*x,example=q) for x,q in zip(t,hypothetical(t[:,None]))])
    p=.002+.7984*.5*(.75**2)
    q=p+.7984*.25
    gap=(q-p)/2-.005
    save("darksum-test",[dict(n=n,standard=p,other=q,cut=(p+q)/2,
                             gap=gap,tail=exp(-2*n*gap**2)) for n in (200,300,400,500)])
    save("darksum-depth",[dict(eps=e,n=n,weak=.125/4**n,limit=2.**(-n)*(1+30*e)/36+14*4**n*e)
                           for e in (0.,1e-9,1e-6,1e-4) for n in range(16)])


if __name__=="__main__":
    finite()
    checks()
