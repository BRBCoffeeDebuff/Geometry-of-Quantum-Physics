"""48Q. Extremal input disagreement with identical odd/even photodetection."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, permutations, product
from math import sqrt
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom
from common import save


def pgf(t):
    # Integer polynomial in the two count variables. Divide by 4**4.
    ans=Counter()
    for p in set(permutations(t)):
        row={(0,0):4**(4-len(t))}
        for i,j in zip(t,p):
            if i==j:factor={(0,0):2,(1,0):1,(0,1):1}
            elif abs(i-j)==1:
                factor={(0,0):-1,((min(i,j)%2)^1,min(i,j)%2):1}
            else:row={};break
            tmp=Counter()
            for (u,v),c in row.items():
                for (x,y),q in factor.items():
                    tmp[u+x,v+y]+=c*q
            row=tmp
        ans.update(row)
    assert min(ans.values())>=0 and sum(ans.values())==256
    return ans


def mixtures(m):
    # Positive and negative integers, with denominator 51+r_x+r_y.
    w=Counter({():3,(0,):-12,(1,1):30,(0,1):-6,(1,2):-6,
               (1,1,1):-24,(0,1,1):6,(1,1,2):6,(0,1,1,2):-3})
    u=v=0
    for i in (0,1):
        if m>=6+i:
            t=(i,i+1,i+4,i+5)
            a,b=2,0
        elif m>=4+i:
            t=(i,i+1,i+2,i+3)
            a,b=2,1
        else:
            t=(i,i,i+1,i+1)
            a,b=4,0
        w[t]+=3
        u+=a if i==0 else b
        v+=b if i==0 else a
    w[0,1,1,1]=-u
    w[1,1,1,2]=-v
    w[1,1,1,1]=u+v
    assert sum(w.values())==0 and sum((+w).values())==51+u+v
    return w


def optimize(m):
    cfg=[t for k in range(5) for t in combinations_with_replacement(range(m),k)]
    ij=[(x,y) for x in range(5) for y in range(5-x)]
    A=np.array([[r[x,y] for x,y in ij] for r in map(pgf,cfg)]).T
    w=mixtures(m)
    v=np.array([w[t] for t in cfg])
    assert not (A@v).any()
    # Two independent probability vectors, equal entire output histograms.
    n=len(cfg)
    B=np.vstack((np.hstack((A,-A)),np.repeat(np.eye(2),n,axis=1)))
    c=np.array([int(len(t)==1) for t in cfg])
    fit=linprog(np.r_[c,-c],A_eq=B,b_eq=np.r_[np.zeros(len(ij)),1.,1.],
                bounds=(0,None),method="highs")
    den=sum((+w).values())
    assert fit.success and abs(-fit.fun-12/den)<1.e-8
    hist=A@np.maximum(v,0)/(256*den)
    return (dict(M=m,basis=n,denominator=den,proposed=12/den,optimized=-fit.fun),
            [dict(M=m,times=str(tuple(i+1 for i in t)),n=len(t),weight=int(a),
                  denominator=den) for t,a in w.items()],
            [dict(M=m,even=x,odd=y,prob=p) for (x,y),p in zip(ij,hist)])


def full(t,m,ph,eff):
    # Bosonic creation, including lost and unused modes. No permanent routine.
    R=np.eye(m+1,m,dtype=complex)/2
    D=np.zeros_like(R)
    D[1:]=np.diag(np.exp(1j*ph))/2
    e=np.array([eff[(i+1)%2] for i in range(m+1)])
    U=np.vstack((np.sqrt(e[:,None])*(R+D),R-D,np.sqrt(1-e[:,None])*(R+D)))
    state={():1.}
    counts=Counter()
    for i in t:
        counts[i]+=1
        tmp=defaultdict(complex)
        for a,amp in state.items():
            for j in np.flatnonzero(U[:,i]):
                tmp[tuple(sorted((*a,j)))]+=amp*U[j,i]*sqrt((1+a.count(j))/counts[i])
        state=tmp
    row=Counter()
    for a,amp in state.items():
        row[tuple(i for i in a if i<=m)]+=abs(amp)**2
    assert abs(sum(row.values())-1)<1.e-8
    return row


def mixcheck(m,eff,ph,tag):
    w=mixtures(m)
    den=sum((+w).values())
    H=np.zeros((2,5,5))
    first=[0.,0.]
    for t,a in w.items():
        j=int(a<0)
        for r,p in full(t,m,ph,eff).items():
            mass=p*abs(a)/den
            even=sum(i%2==1 for i in r)
            H[j,even,len(r)-even]+=mass
            if 0 in r:first[j]+=mass
    diff=np.max(abs(H[0]-H[1]))
    assert diff<1.e-8 and abs(first[0]-first[1])>1.e-4
    return dict(M=m,case=tag,eff_even=eff[0],eff_odd=eff[1],error=diff,first_A=first[0],first_B=first[1])


def moment(n,sym,rng):
    m=3
    z=rng.normal(size=(m,)*n)+1j*rng.normal(size=(m,)*n)
    if sym:z=sum(z.transpose(r) for r in permutations(range(n)))
    z/=np.linalg.norm(z)
    g=np.indices((2*m+2,)*n,sparse=True)
    E=sum(((t<=m)&(t%2==1)).astype(int) for t in g)
    O=sum(((t<=m)&(t%2==0)).astype(int) for t in g)
    totals=[]
    for a,b in product([1,-1],repeat=2):
        A=np.eye(m+1,m)/2
        D=np.zeros_like(A)
        D[1:]=np.diag([a,b,a])/2
        U=np.vstack((A+D,A-D))
        y=z
        for _ in range(n):
            y=np.tensordot(y,U,axes=(0,1))
        h=abs(y)**2
        totals.append([64*np.sum(h*E*(E-1)*O),64*np.sum(h*E*(E-1)*(E-2))])
    mixed,pure=np.mean(totals,axis=0)
    result=(3*mixed-pure)/2
    assert abs(result-n*(n-1)*(n-2))<1.e-8
    return dict(n=n,symmetric=sym,naive=mixed,all_even=pure,corrected=result)


def trial(row):
    a,b=row['first_A']+.001,row['first_B']-.001
    assert a<b
    for n in range(100,100000,10):
        cut=int(binom.ppf(.99,n,a))+1
        alpha,beta=binom.sf(cut-1,n,a),binom.cdf(cut-1,n,b)
        if max(alpha,beta)<.01:break
    assert max(alpha,beta)<.01
    save("parityfour-test",[dict(N=n,cut=cut,upper_A=a,lower_B=b,alpha=alpha,beta=beta)])


if __name__=="__main__":
    rng=np.random.default_rng(4817)
    rows,weights,hist=zip(*(optimize(m) for m in range(3,9)))
    save("parityfour-max",rows)
    save("parityfour-input",sum(weights,[]))
    save("parityfour-data",sum(hist,[]))
    save("parityfour-third",[moment(n,s,rng) for n,s in product([3,4],[True,False])])
    check=[]
    for m in [3,5,7]:
        for e in [(.9,.9),(.63,.82),(1.,1.)]:
            for j in range(3):
                ph=rng.uniform(-np.pi,np.pi,m) if j else np.zeros(m)
                check.append(mixcheck(m,e,ph,j))
    save("parityfour-control",check)
    trial(check[0])
