"""39H. Random pair routing, hypothetical click lists and switched detector tests."""
from itertools import product, combinations
from math import ceil, exp, log, pi, sqrt, comb
import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog
from scipy.stats import poisson
from common import read, save

records=list(product((0,1),repeat=2))  # 00,01,10,11
r=np.array([float(s["hit"]) for s in read("poisson-data") if float(s["g"])==1/128])
assert len(r)==13 and r[0]==0


def score(d, w):
    return .5*(d[1]+d[2])+(1-w)*d[3]


def response(n, eta, dark):
    h=sum(comb(n,j)*eta**j*(1-eta)**(n-j)*r[j] for j in range(n+1))
    return dark+(1-dark)*h


def counts(a,b):
    return np.array([(1-a)*(1-b),(1-a)*b,a*(1-b),a*b])


def split(n,eta=1.,dark=0.,fraction=.5,direct=False):
    # n conserved. Exponentiate the passive mixer generator on |k,n-k>.
    if direct:
        weights=np.array([comb(n,k)*fraction**k*(1-fraction)**(n-k) for k in range(n+1)])
    else:
        off=np.sqrt(np.arange(1,n+1)*np.arange(n,0,-1))
        mat=np.diag(off,-1)-np.diag(off,1)
        weights=expm(np.arcsin(sqrt(fraction))*mat)[:,0]**2
    return sum(w*counts(response(k,eta,dark),response(n-k,eta,dark)) for k,w in enumerate(weights))


def row(label,d,w=2.5,**extras):
    assert np.min(d)>-1e-12 and abs(sum(d)-1)<1e-10
    p=(d[1]+d[2])/2+d[3]
    return dict(case=label,**extras,blank=d[0],right=d[1],left=d[2],both=d[3],
                marginal=p,weight=w,score=score(d,w))


def extension(m, table):
    # Variables are weights of full lists. Enforce every event in every pair.
    patterns=np.array(list(product((0,1),repeat=m)))
    pairs=list(combinations(range(m),2))
    event=np.stack([2*patterns[:,i]+patterns[:,j] for i,j in pairs])
    matrix=(event[:,None,:]==np.arange(4)[None,:,None]).astype(float)
    opt=linprog(np.zeros(len(patterns)), A_eq=matrix.reshape(-1,len(patterns)),
                b_eq=np.tile(table,len(pairs)), bounds=(0,1),method="highs")
    assert opt.success or opt.status==2
    # Enumerate deterministic lists separately from LP feasibility.
    w=(m-1)/2
    vertex=np.array([0,.5,.5,1-w])[event].mean(axis=0)
    clicks=patterns.sum(axis=1)
    assert abs(vertex.max()-1/m)<1e-10
    rows=[]
    for k in range(m+1):
        i=np.flatnonzero(clicks==k)[0]
        d=np.bincount(event[:,i],minlength=4)/len(pairs)
        rows.append(dict(m=m,k=k,marginal=k/m,both=d[3],value=vertex[i],
                         multiplicity=int(sum(clicks==k))))
    return opt.success,rows


def design(name,m,d,w,bound):
    mean=score(d,w)
    lo,hi=min(0.,1-w),max(.5,1-w)
    margin=(mean-bound)/2-.01
    N=ceil((hi-lo)**2*log(200)/(2*margin**2)) if margin>0 else None
    risk=2*exp(-2*N*margin**2/(hi-lo)**2) if N else None
    return dict(case=name,m=m,weight=w,bound=bound,photon=mean,cut=(mean+bound)/2,
                margin=margin,width=hi-lo,N=N,risk=risk)


def main():
    data,checks,points,tests,noise=[],[],[],[],[]
    for eta,dark in [(1.,0.),(.93,.001),(.75,.005)]:
        for frac in [.5,.43,.6]:
            for n in range(3):
                q=split(n,eta,dark,frac)
                err=max(abs(q-split(n,eta,dark,frac,True)))
                assert err<1e-10
                checks.append(row("split",q,n=n,eta=eta,dark=dark,fraction=frac,err=err))
    d=split(1)
    for m in range(2,9):
        yes,vs=extension(m,d)
        points.extend(vs)
        w=(m-1)/2
        assert yes==(m*r[1]/2<=1)
        data.append(row("photon",d,w,m=m,extension=int(yes),bound=1/m))
        tests.append(design("random_pair",m,d,w,1/m))
    tests.append(design("matched_covariance",2,d,2.,1/8))
    assert tests[4]["case"]=="random_pair" and tests[4]["m"]==6
    for label,eta,dark,p0,p2 in [
            ("primary",1.,0.,0.,0.),("loss",.9,0.,0.,0.),
            ("dark",1.,.003,0.,0.),("two",1.,0.,0.,.02),
            ("vacuum",1.,0.,.05,0.),("combined",.95,.001,.02,.01),
            ("stress",.7,.01,.05,.05),("pure_two",1.,0.,0.,1.)]:
        q=p0*split(0,eta,dark)+(1-p0-p2)*split(1,eta,dark)+p2*split(2,eta,dark)
        noise.append(row(label,q,eta=eta,dark=dark,p0=p0,p2=p2,
                         score_loss=score(d,2.5)-score(q,2.5)))
    # Equal-intensity coherent halves. Deliberately break local response constraints.
    a=exp(-4)
    opposed=.5*counts(1.,0.)+.5*counts(a,1-a)
    controls=[
        row("opposed_curves",opposed,w=2.),
        row("matched_constant",counts(.25,.25),w=2.),
        row("tagged_port",.5*(counts(r[1],0.)+counts(0.,r[1]))),
        row("veto_second",np.array([0.,.5,.5,0.])),
        row("veto_thinned",np.array([1-r[1],r[1]/2,r[1]/2,0.])),
        row("six_way_split",np.array([1-r[1]/3,r[1]/6,r[1]/6,0.])),
        row("common_list",np.array([2/3,1/6,1/6,0.])),
        row("drop_neither",np.array([0.,.5,.5,0.]))]
    # A mixture of m equally likely laser intensities approximates a list
    # with exactly one uniformly placed mark. Response bins are disjoint.
    approximations=[]
    m=6
    for step in [2,4,8,16,32,64,128,256,512,1024]:
        tables=[]
        for j in range(1,m+1):
            mu=step*j
            cdf=poisson.cdf(np.arange(m+1)*step+step//2,mu)
            hits=np.diff(cdf)
            tables.extend(counts(hits[i],hits[k]) for i,k in combinations(range(m),2))
        q=np.mean(tables,axis=0)
        approximations.append(row("one_mark",q,step=step,max_input=2*step*m,
                                  gap=1/m-score(q,2.5)))
    assert controls[0]["score"]>1/8 and abs(controls[2]["score"]-score(d,2.5))<1e-10
    assert abs(approximations[-1]["gap"])<1e-9
    for suffix,rows in [("data",data),("split",checks),("vertices",points),
                        ("test",tests),("noise",noise),("controls",controls),("bins",approximations)]:
        save("pairs-"+suffix,rows)


if __name__=="__main__":
    main()
