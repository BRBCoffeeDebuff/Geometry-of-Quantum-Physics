"""28H. Pair records, reconstruction, ambiguity and a conservative error budget."""
from itertools import product
from math import pi, sqrt, log, expm1
import numpy as np
from check import save
from train import temporal, marginal
from robust import S, FLAGS, AREAS, state, score, perturb

PAIRS=((0,1),(0,2),(1,2))
PATHS=list(product(range(3),repeat=3))
R=sqrt(.0977160812572243/.0401637158866262)  # frozen 28E probabilities
K=(R+1)/(R-1)
ROOT3=sqrt(3)/2
SEED=281208
TOL=1.e-9


def pair_record(p,r=R):
    # Direct model of three instruments acting on a physical two-register marginal.
    u=np.eye(9)[[3,6]].T          # one transfer at earlier site
    v=np.eye(9)[[1,2]].T          # or at later site
    anti=(np.eye(9)[5]-np.eye(9)[7])/sqrt(2)
    def weight(z):
        return np.trace(z.conj().T @ p @ z).real
    first,second=weight(u),weight(v)
    real=(weight((u+v)/sqrt(2))-weight((u-v)/sqrt(2)))/2
    imag=(weight((u-1j*v)/sqrt(2))-weight((u+1j*v)/sqrt(2)))/2
    assert abs(real+1j*imag-sum(p[3*j,j] for j in (1,2)))<TOL
    return np.array([first,second,real,imag,weight((u-r*v)/sqrt(1+r*r)),
                     np.vdot(anti,p@anti).real,p[0,0].real,1-p[0,0].real-first-second])


def boundary(rho,r=R):
    return np.array([pair_record(marginal(rho,3,g),r) for g in PAIRS])


def recover(b,r=R):
    d=b[:,0]+b[:,1]
    q=(d[1]+d[2]-d[0])/2
    base=-.5-.25*d[0]+.25*q+.5*b[0,2]
    k=(r+1)/(r-1)
    inferred=base+ROOT3*k*(b[1,2]-b[2,2])
    early=abs(k-1)*sqrt(max(0.,(1+r*r)*b[0,4]*q))
    anti=2*abs(k)*sqrt(max(0.,b[0,5]*b[2,5]))
    one=2*abs(k)*sqrt(max(0.,b[0,5]*b[2,7]))
    return inferred,ROOT3*(early+anti),ROOT3*(early+one),q


def observe(name,rho):
    assert abs(np.trace(rho)-1.)<TOL and np.linalg.eigvalsh(rho)[0]>-TOL
    b=boundary(rho)
    value,err,one,q=recover(b)
    actual=score(rho)
    assert abs(value-actual)<=err+TOL and err<=one+TOL
    if name in ("primary","saturated"):
        assert abs(value-actual)<TOL
    complete=np.array([sum(rho[i,i].real for i,z in enumerate(FLAGS) if tuple(z)==x)
                       for x in product(range(2),repeat=3)])
    return dict(case=name,score=actual,from_fringe=value,difference=value-actual,bound=err,
                one_check=one,lower=value-err,Q=q,alignment=b[0,4],
                anti12=b[0,5],anti23=b[2,5],**{f"p{i:03b}":p for i,p in enumerate(complete)},
                **{f"{n}{label}":b[j,k] for j,label in enumerate(("12","13","23"))
                   for k,n in enumerate(("earlier","later","re","im"))})


def embed(u,d,vac=0.,triple=0.):
    # Ordered labels for each placement, with independent total sectors.
    a=np.zeros((27,4),complex)
    for i,path in enumerate(PATHS):
        occupied=tuple(int(j!=0) for j in path)
        s=sum(occupied)
        if s==1:
            a[i,1]=u[occupied.index(1)][max(path)-1]
        if s==2:
            v=[j-1 for j in path if j]
            a[i,2]=d[occupied.index(0)][2*v[0]+v[1]]
    a[0,0],a[-1,-1]=sqrt(vac),sqrt(triple)
    return a@a.conj().T


def same_hops(delta):
    tau,_=temporal(2,0,AREAS)
    p=np.diag(tau).real
    a,b,c=np.sqrt(p[[4,2,1]])
    l,h,j=np.sqrt(p[[3,5,6]])
    x,y=np.eye(2)
    u=[a*x,b*x,c*((1-delta)*x+sqrt(2*delta-delta*delta)*y)]
    A=-1+delta*b*c/(h*j)
    B=-1+delta*a*c/(l*j)
    alpha,beta=(A+B)/2,(A-B)/2
    e,f,g,z=np.eye(4)
    minus=(f-g)/sqrt(2)
    t=sqrt(1-abs(beta))
    w=t*e+sqrt(abs(beta))*minus
    v=alpha/t*e+np.sign(beta)*sqrt(abs(beta))*minus+sqrt(max(0,t*t-(alpha/t)**2))*z
    assert abs(w@v-A)<TOL and abs(w@v[[0,2,1,3]]-B)<TOL
    return embed(u,[l*w,h*w,j*v],p[0],p[7])


def balanced(c):
    # c is coherence between alternatives with and without the last transfer.
    u=np.eye(2)[0]/sqrt(6)
    v=np.eye(4)[0]/sqrt(6)
    rho=embed([u,u,u],[v,v,-v])
    same=FLAGS[:,None,2]==FLAGS[None,:,2]
    return rho*np.where(same,1.,c)


def ratio_example(r,c):
    # Normalized, symmetric labels, saturated early link, r tunable about 1.
    x=np.eye(2)[0]/sqrt(2*r*r+4)
    y=np.eye(4)[0]/sqrt(2*r*r+4)
    rho=embed([r*x,x,x],[y,r*y,-y])
    return rho*np.where(FLAGS[:,None,2]==FLAGS[None,:,2],1.,c)


def boundary_cost():
    # Four pair settings with n independent trials per group, zero flag protocol.
    width2=.625**2+2*(ROOT3*K)**2
    target=score(state()[0])
    def prob(n):
        return -expm1(-log(400)/n)
    def penalty(n):
        p=prob(n)
        return ROOT3*(abs(K-1)*sqrt((1+R*R)*p)+2*abs(K)*p)
    def cutoff(n,alpha):
        return sqrt(width2*log(1/alpha)/(2*n))
    def enough(n):
        return penalty(n)+cutoff(n,.005)+cutoff(n,.05)<target
    lo,hi=1,10**8
    assert enough(hi)
    while hi-lo>1:
        m=(hi+lo)//2
        if enough(m):
            hi=m
        else:
            lo=m
    print("ratio, gain, cost per group, zero bound, penalty, cutoff",R,K,hi,prob(hi),penalty(hi),
          cutoff(hi,.005)+penalty(hi))
    print("asymptotic critical flag floor if other errors vanish",
          (target/(ROOT3*abs(K-1)*sqrt(1+R*R)))**2)


def run():
    nominal=state()[0]
    hidden=same_hops(.5)
    b,d=boundary(nominal),boundary(hidden)
    assert np.max(abs(b[:,:4]-d[:,:4]))<TOL
    assert np.max(abs(nominal.diagonal() @ (FLAGS.sum(axis=1)==1)-
                      hidden.diagonal() @ (FLAGS.sum(axis=1)==1)))<TOL
    assert score(nominal)>0>score(hidden)
    cases=[("primary",nominal),("saturated",same_hops(0)),("ambiguous",hidden),
           ("balanced",balanced(1.)),("balanced_record",balanced(0.)),
           ("balanced_reversed",balanced(-1.)),("logged",state(logged=True)[0]),
           ("equal",state(areas=(29*pi/16,)*3)[0]),
           ("chirp",state(areas=(3,8,5),mode="chirp")[0]),
           ("seed",state(k=1,prep="phase")[0]),("mismatch",state(ratio=.98)[0]),
           ("last_phase",perturb(nominal,angle=.8)),("jitter",perturb(nominal,sd=.05)),
           ("mixed",perturb(nominal,white=.02))]
    rows=[observe(n,r) for n,r in cases]
    for i in range(8):
        assert abs(rows[0][f"p{i:03b}"]-rows[2][f"p{i:03b}"])<TOL
    for pair in PAIRS:
        for c in (0.,-1.):
            assert np.max(abs(marginal(balanced(1.),3,pair)-marginal(balanced(c),3,pair)))<TOL
    assert score(balanced(1.))>0>score(balanced(0.))
    save("boundary-data",rows)
    p=temporal(2,0,AREAS)[0].diagonal().real
    ratio1=sqrt(p[4]*p[1]/(p[3]*p[6]))
    ratio2=sqrt(p[2]*p[1]/(p[5]*p[6]))
    endpoint=2/max(ratio1,ratio2,1)
    points=[]
    for delta in np.linspace(0.,endpoint,101):
        candidate=same_hops(delta)
        rec=observe("matched",candidate)
        residual=max(max(abs(rows[0][f"p{i:03b}"]-rec[f"p{i:03b}"]) for i in range(8)),
                     np.max(abs(boundary(candidate)[:,:4]-b[:,:4])))
        assert residual<TOL
        points.append(dict(delta=delta,score=rec["score"],residual=residual,
                           nominal=rec["from_fringe"],swap12=rec["anti12"],swap23=rec["anti23"]))
    save("boundary-range",points)
    print("ratios",ratio1,ratio2,"endpoint",points[-1])
    lines=[]
    for r in np.r_[np.linspace(1.01,2.,100),R]:
        v,w=ratio_example(r,1.),ratio_example(r,0.)
        dv,dw=boundary(v,r),boundary(w,r)
        error=max(abs(recover(dv,r)[0]-score(v)),abs(recover(dw,r)[0]-score(w)))
        assert error<TOL
        lines.append(dict(ratio=r,gain=(r+1)/(r-1),max_pair_difference=max(np.max(abs(
            marginal(v,3,g)-marginal(w,3,g))) for g in PAIRS),
            difference_joint=score(v)-score(w),error=error))
    save("boundary-scan",lines)
    rng=np.random.default_rng(SEED)
    checks=[]
    for rank in (1,3,8,27):
        slack=[]
        for _ in range(128):
            f=rng.normal(size=(27,rank))+1j*rng.normal(size=(27,rank))
            v=f@f.conj().T/np.linalg.norm(f)**2
            w=rng.choice([.001,.02,.1,.5,1.])
            rec=observe("adversary",(1-w)*nominal+w*v)
            slack.append(rec["bound"]-abs(rec["difference"]))
        checks.append(dict(rank=rank,tests=len(slack),minimum_slack=min(slack)))
    save("boundary-checks",checks)
    print("stress",min(r["minimum_slack"] for r in checks))
    boundary_cost()


if __name__=="__main__":
    run()
