"""30N. Local proportional responses to arbitrary normalized wave partitions."""
from math import comb,exp,log,sqrt
from itertools import combinations,product
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom
from common import save

SEED=3001401
TOL=1.e-9
COUNTS=(2,3,4,6,8,5,9)
HOLD=(5,9)


def assignments(m,factors):
    # Arbitrary, possibly correlated potential answers at the half pulse.
    X=np.array(list(product([0.,1.],repeat=m)))
    pairs=np.array(list(combinations(range(m),2)))
    A=X[:,pairs[:,0]]
    B=X[:,pairs[:,1]]
    xor=abs(A-B)
    both=A*B
    k=max(m-3,0)
    score=(xor-k*both).mean(axis=1)
    # Optimize a common multiplier on the specified relative efficiencies.
    mat=np.vstack([np.ones(len(X)),X.T,both.T])
    target=np.r_[0.,factors/2,np.zeros(len(pairs))]
    ans=linprog(np.r_[np.zeros(len(X)),-1.],A_eq=np.column_stack([mat,-target]),
                b_eq=np.r_[1.,np.zeros(len(target)-1)],bounds=(0,None),method="highs")
    assert ans.success
    half_only=ans.x[-1]
    # A full pulse must also give a legitimate local probability. Include
    # the singletons as additional settings alongside the half pulses.
    full=np.column_stack([np.zeros((m,len(X))),factors])
    ans=linprog(np.r_[np.zeros(len(X)),-1.],A_eq=np.column_stack([mat,-target]),
                b_eq=np.r_[1.,np.zeros(len(target)-1)],A_ub=full,b_ub=np.ones(m),
                bounds=(0,None),method="highs")
    assert ans.success
    predicted=min(1/max(factors),2/sum(factors))
    assert abs(predicted-ans.x[-1])<1.e-6
    assert abs(score.max()-2/m)<TOL
    return dict(m=m,held=int(m in HOLD),answers=len(X),settings=len(pairs),
                xor_max=xor.mean(axis=1).max(),penalty=k,score_max=score.max(),
                half_only=half_only,predicted_scale=predicted,optimized_scale=ans.x[-1])


def eligible(r,eta):
    # Centers r and r+1 hit at most two different intervals, each of length <= 1.
    edges=np.cumsum(eta)
    return [np.searchsorted(edges,r+j,side="right") for j in (0,1)]


def exact(eta,p):
    # Exact rectangle areas in the two independent uniform seeds.
    m=len(p)
    edges=np.unique(np.r_[0.,1.,np.cumsum(eta)%1])
    z=np.zeros(m+2)
    for l,r in zip(edges[:-1],edges[1:]):
        i,j=eligible((l+r)/2,eta)
        t=np.unique(np.r_[0.,1.,p[i] if i<m else 0.,1-p[j] if j<m else 1.])
        for a,b in zip(t[:-1],t[1:]):
            u=(a+b)/2
            hits=[s for s,v in ((i,u),(j,1-u)) if s<m and v<p[s]]
            out=m if not hits else (hits[0] if len(hits)==1 else m+1)
            z[out]+=(r-l)*(b-a)
    return z


def simulate(rng,eta,p,N):
    m=len(p)
    r,u=rng.random((2,N))
    i,j=eligible(r,eta)
    v=np.r_[p,0.]
    hit1=u<v[i]
    hit2=(1-u)<v[j]
    z=np.where(hit1,i,np.where(hit2,j,m))
    z[hit1 & hit2]=m+1
    return np.bincount(z,minlength=m+2)/N


def audit():
    rng=np.random.default_rng(SEED)
    data=[]
    tests=[]
    N=100000
    # Union bound over all simulated ports, miss and double frequencies.
    checks=2*4*sum(m+2 for m in COUNTS)
    tol=sqrt(log(2*checks/.01)/(2*N))
    for m in COUNTS:
        for tag,f in (("equal",np.ones(m)),("unequal",np.linspace(.25,1.,m))):
            row=assignments(m,f)
            data.append(dict(profile=tag,**row))
            eta=f*row["predicted_scale"]
            if tag=="unequal" and m==2:
                eta*=.9
            for name,p in (("pair",np.r_[.5,.5,np.zeros(m-2)]),
                           ("equal",np.ones(m)/m),("random",rng.dirichlet(np.ones(m))),
                           ("asymmetric",np.r_[.7,np.full(m-1,.3/(m-1))])):
                goal=np.r_[eta*p,1-eta@p,0.]
                z=exact(eta,p)
                sim=simulate(rng,eta,p,N)
                err=max(abs(z-goal))
                diff=max(abs(sim-z))
                assert err<TOL and diff<tol and sim[-1]==0.
                for s in range(m+2):
                    port=s+1 if s<m else ("none" if s==m else "multiple")
                    tests.append(dict(m=m,profile=tag,split=name,port=port,
                                      fraction=p[s] if s<m else "",eta=eta[s] if s<m else "",
                                      goal=goal[s],area=z[s],simulated=sim[s],N=N,band=tol))
    save("locality-data",data)
    save("locality-splits",tests)


def distribution(pair,source,eta,dark,m=4):
    # Ordinary number splitting followed by local on/off response for each population.
    q=np.zeros(2**m)
    for n,prob in enumerate(source):
        for j in range(n+1):
            pops=np.zeros(m,int)
            pops[list(pair)]=[j,n-j]
            yes=1-(1-dark)*(1-eta)**pops
            v=np.array([1.])
            for y in yes:
                v=np.kron(v,[1-y,y])
            q+=prob*binom.pmf(j,n,.5)*v
    return q


def scores(pair,X):
    sole=(X.sum(axis=1)==1)&(X[:,list(pair)].sum(axis=1)==1)
    return np.where(sole,1,np.where(X.sum(axis=1)==0,0,-1))


def control():
    X=np.array(list(product([0,1],repeat=4)))
    pairs=list(combinations(range(4),2))
    rows=[]
    points=[]
    for j,pair in enumerate(pairs):
        s=scores(pair,X)
        states={}
        states["quantum"]=distribution(pair,(.03,.96,.01),.75,.0001)
        # Any positive tag scale permits six distinguishable pulse delays in
        # the ideal hidden model. A shared random offset hides the setting
        # from the marginal delay histogram. Common uniforms sample whole records.
        for scale in (1.,1.e-7):
            joint=np.zeros(16)
            hist=np.zeros(6)
            for offset in range(6):
                delay=scale*((j+offset)%6)
                tag=round(delay/scale)
                hist[tag]+=1/6
                decoded=pairs[(tag-offset)%6]
                target=distribution(decoded,(.03,.96,.01),.75,0.)
                # All sites use the same quantile, taking their own bit.
                for lo,hi in zip(np.r_[0.,target.cumsum()[:-1]],target.cumsum()):
                    if hi>lo:
                        index=np.searchsorted(target.cumsum(),(lo+hi)/2)
                        # Only the two illuminated stations receive the tag.
                        raw=np.zeros(4,int)
                        raw[list(pair)]=X[index,list(pair)]
                        # Empty stations simply have their own independent dark flags.
                        noise=np.where(raw,1.,.0001)
                        joint+=(hi-lo)/6*np.prod(np.where(X,noise,1-noise),axis=1)
            assert max(abs(hist-1/6))<TOL
            assert max(abs(joint-states["quantum"]))<TOL
            states["tag_"+str(scale)]=joint
        # Independent local half-thresholds. Discarding failures would hide the problem.
        states["independent"]=np.zeros(16)
        for a,b in product((0,1),repeat=2):
            states["independent"][a*(8>>pair[0])+b*(8>>pair[1])]=.25
        # Each site has probability 1/4 at the half pulse, chosen by a common draw.
        states["switch"]=np.zeros(16)
        states["switch"][0]=.5
        for i in pair:
            states["switch"][8>>i]=.25
        states["signals_delayed"]=distribution(pair,(.03,.96,.01),.75*.55,.0001)
        for name,q in states.items():
            assert abs(q.sum()-1.)<TOL and min(q)>-TOL
            prob=q[s==1].sum()
            if name=="quantum":
                points.append(q@s)
            for bits,w,val in zip(X,q,s):
                rows.append(dict(pair="".join(str(x+1) for x in pair),model=name,
                                 bits="".join(map(str,bits)),probability=w,
                                 score=int(val),mean=q@s,retained_if_sole=prob))
    save("locality-records",rows)
    assert np.ptp(points)<TOL
    return np.mean(points)


def design(mu):
    N,k=2048,1240
    p,q=.5+.02,mu-.02
    size=exp(-(k-N*p)**2/(2*N))
    miss=exp(-(N*q-k+1)**2/(2*N))
    assert p<k/N<q and size<.01 and miss<.05
    rng=np.random.default_rng(SEED+1)
    rows=[]
    for name,mean in (("response_bound",p),("single_source",q)):
        simulation=2*rng.binomial(N,(1+mean)/2,50000)-N
        rows.append(dict(case=name,N=N,cutoff=k,adverse=mean,size=size,power=1-miss,
                         replications=len(simulation),illustrative_hit=np.mean(simulation>=k)))
    save("locality-cost",rows)


if __name__=="__main__":
    audit()
    design(control())
