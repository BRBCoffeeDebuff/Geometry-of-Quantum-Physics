"""41P. Extra modes, arbitrary final auxiliary vector, whole-sector budget."""
from itertools import combinations
from functools import lru_cache
from math import acos,sqrt,cos,sin,pi,log,ceil,exp,prod
import numpy as np
from scipy.sparse import csr_matrix
from scipy.stats import binom
from scipy.linalg import block_diag
from common import save
from detour import setup,triples,wedge,U,d0,penalty,bound

W=setup()[2]
local=np.array(triples)


@lru_cache(None)
def register(h,k):
    d,n=h+6,k+3
    rows=list(combinations(range(d),n))
    aux=list(combinations(range(6,d),k))
    table={t:i for i,t in enumerate(rows)}
    target=np.zeros((len(rows),len(aux)))
    for idx,w in enumerate(W):
        if abs(w)>0:
            for j,s in enumerate(aux):
                target[table[triples[idx]+s],j]=w
    # Signed one-body transition table on the entire fixed-number sector.
    entries=[]
    for ix,t in enumerate(rows):
        for b,j in enumerate(t):
            rem=list(t)
            rem.remove(j)
            for i in range(d):
                if i not in rem:
                    r=sorted(rem+[i])
                    entries.append((table[tuple(r)],ix,i,j,(-1)**(b+r.index(i))))
    return np.array(rows),target,np.array(entries).T


def polynomial(M,inputs,n):
    # Spectral projectors of the number of substitutions, by Lagrange interpolation.
    result=np.zeros_like(inputs,complex)
    for a in range(3,n+1):
        v=inputs.astype(complex)
        for b in range(n+1):
            if b!=a:
                v=(M@v-b*v)/(a-b)
        result+=v
    return result


def check(h,k,Q,case,rep):
    idx,X,ops=register(h,k)
    n=k+3
    dim=len(idx)
    active=np.flatnonzero(abs(X).sum(axis=1)>0)
    # X expressed in the many-body frame in which the first n columns form D.
    minors=np.linalg.det(Q[idx[active,None,:,None],idx[None,:,None,:]])
    coeff=minors.conj().T@X[active]
    high=(idx>=n).sum(axis=1)>=3
    G=coeff[high].conj().T@coeff[high]
    A=np.outer(coeff[0].conj(),coeff[0])
    # Independent construction from dGamma(1-P) in the laboratory basis.
    out,inp,i,j,sgn=ops
    C=Q[:,:n]@Q[:,:n].conj().T
    M=csr_matrix((sgn*(np.eye(6+h)-C)[i,j],(out,inp)),shape=(dim,dim))
    other=X.T@polynomial(M,X,n)
    err=max(np.linalg.norm(other-G),np.linalg.norm(coeff.conj().T@coeff-np.eye(X.shape[1])))
    # Independent reduced occupation calculation using the principal axes.
    lam,L=np.linalg.eigh(C[:6,:6])
    lam=np.clip(lam,0,1)
    wt=np.array([prod(lam[i] if i in s else 1-lam[i] for i in range(6)) for s in triples])
    probs=np.array([abs(np.vdot(wedge(L[:,list(s)]),W))**2 for s in triples])
    P=wt.sum()
    actual=np.trace(A).real
    local_prob=wt@probs
    part=np.array([prod(lam[j] if j in s else 1-lam[j] for j in range(6))
                   for r in range(7) for s in combinations(range(6),r)])
    parity=np.prod(1-2*lam)
    slater=np.linalg.det(Q[idx,:n])
    counts=(idx<6).sum(axis=1)
    err=max(err,abs(actual-local_prob),abs(P-sum(abs(slater[counts==3])**2)),
              abs(parity-sum(abs(slater)**2*(-1.)**counts)),abs(part.sum()-1))
    lower=0.
    major=prod(np.maximum(lam,1-lam))
    if P>.75:
        assert (lam>.5).sum()==3
        comp=tuple(np.flatnonzero(lam<.5))
        lower=probs[triples.index(comp)]*np.prod(1-lam[list(comp)])
        err=max(err,lower-np.linalg.eigvalsh(G)[0],P-major-(1-P)/3)
    top=np.linalg.eigvalsh(A-G)[-1]
    assert max(err,top-1/3,actual-P*4/9)<1.e-9
    return dict(case=case,rep=rep,hidden=h,occupied_aux=k,dimension=dim,targets=len(G),
                three=P,parity=parity,major=major,local=actual,min_high=np.linalg.eigvalsh(G)[0],
                forced=lower,maximum=top,slack=1/3-top,error=err)


def frames(h,k,x,y):
    # Three equal partial rotations at probability x. Mix with hidden vacancies
    # and occupied auxiliaries with probability y in each available pair.
    I=np.eye(3)
    V=np.block([[sqrt(1-x)*I,-sqrt(x)*I],[sqrt(x)*I,sqrt(1-x)*I]])
    M=block_diag(V,np.eye(h))
    for a,b in [(i,6+k+i) for i in range(min(3,h-k))]+[(3+i,6+i) for i in range(min(3,k))]:
        M[:,[a,b]]=M[:,[a,b]]@np.array([[sqrt(1-y),-sqrt(y)],[sqrt(y),sqrt(1-y)]])
    return M[:,list(range(3))+list(range(6,6+k))+[3,4,5]+list(range(6+k,6+h))]


def random_checks():
    rng=np.random.default_rng(4119)
    def rand(d):
        return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    rows=[]
    for h,k,reps in [(1,0,16),(1,1,16),(2,1,20),(4,2,30),(6,3,8)]:
        for rep in range(reps):
            rows.append(check(h,k,rand(h+6),"complex",rep))
            Q=block_diag(rand(6),rand(h))@frames(h,k,1/3,10**rng.uniform(-4,-1.5))
            rows.append(check(h,k,Q,"near",rep))
        Q=np.eye(6+h)[:,[3,1,2]+list(range(6,6+k))+[0,4,5]+list(range(6+k,6+h))]
        rows.append(check(h,k,Q,"swap",0))
    save("helpers-data",rows)
    curve=[]
    for rep,y in enumerate(np.linspace(0,.5,51)):
        row=check(4,2,frames(4,2,1/3,y),"closest",rep)
        row["mix"]=y
        curve.append(row)
    save("helpers-curve",curve)


def norms():
    # Full six-orbital occupation basis. On disjoint pairs even flips have
    # positive signs in the interlaced ordering h1,p1,h2,p2,h3,p3.
    E=np.zeros((3,64,64))
    for m in range(64):
        for i in range(3):
            if ((m>>(2*i))&3)==1:
                E[i,m^(3<<(2*i)),m]=1.
    M=(E[1]+E[2])@E[0].T/sqrt(2)
    G=1j*(M-M.T)
    rows=[]
    for n in range(7):
        ids=[m for m in range(64) if m.bit_count()==n]
        H=G[np.ix_(ids,ids)]
        values=np.linalg.eigvalsh(H)
        assert max(abs(values))<1+1.e-12
        rows.append(dict(particles=n,dim=len(ids),minimum=values[0],maximum=values[-1]))
    save("helpers-width",rows)


def ceiling(t):
    theta=(acos(1/3)-acos(min(1.,cos(t)**2)))/2
    return cos(max(theta,0.))**2


def compare():
    rows=[]
    for t in np.sort(np.r_[np.linspace(0,U,101),d0]):
        rows.append(dict(cost=t,pairwise_cap=ceiling(t),swap=cos(U-t)**2,
            shortcut=cos(max(d0-t,0))**2,initial_resource=1.,conditioned=1.,
            accepted=4/9,kinetic=penalty(t) if t>0 else ""))
    save("helpers-time",rows)
    p=ceiling(d0)
    gap=1-p
    n=ceil(log(100)/(2*(.4*gap)**2))
    mid=1-gap/2
    save("helpers-test",[dict(cost=d0,cap=p,mid=mid,gap=gap,bias=.1*gap,n=n,
        cut=int(mid*n)+1,risk=exp(-2*n*(.4*gap)**2),previous=exp(-2*(n-1)*(.4*gap)**2))])
    # Same midpoint and bias. Refine the conservative design with the
    # Bernoulli Chernoff exponent and verify both tails independently.
    design=[]
    for name,t in [("primary",p),("fixed_start",cos(bound(U))**2)]:
        m=(1+t)/2
        low=t+(1-t)/10
        high=1-(1-t)/10
        D=lambda y:m*log(m/y)+(1-m)*log((1-m)/(1-y))
        cost=min(D(low),D(high))
        count=ceil(log(100)/cost)
        cut=int(count*m)+1
        one=binom.sf(cut-1,count,low)
        two=binom.cdf(cut-1,count,high)
        assert max(one,two)<.01
        design.append(dict(test=name,cap=t,midpoint=m,bias=(1-t)/10,count=count,cut=cut,
                           bound=exp(-count*cost),exact_false_positive=one,exact_miss=two))
    save("helpers-precision",design)
    out=[]
    rng=np.random.default_rng(4120)
    for label,q in [("bound",p),("swap",cos(U-d0)**2),("shortcut",1.),("selected",4/9)]:
        draws=rng.random(n)<q
        for k in [100,10000,n]:
            out.append(dict(case=label,success=q,n=k,rate=draws[:k].mean(),
                 se=sqrt(q*(1-q)/k),retained=draws[:k].mean() if label=="selected" else 1.))
    save("helpers-sampling",out)


if __name__=="__main__":
    random_checks()
    norms()
    compare()
