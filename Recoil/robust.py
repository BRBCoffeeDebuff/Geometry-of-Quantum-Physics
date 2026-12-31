"""28G. One three-valued witness; core replay is independent of any SDP solver."""
from itertools import product
from math import ceil,log,pi,sqrt
import numpy as np
from scipy.optimize import brentq
from check import save
from train import full, temporal, lift_three, inspect, pt, space
from bright import prepare
from when import direction, launch

AREAS=(6*pi/8,15*pi/8,5*pi/8)
SEED=281207
EPS=1.e-8


def operators(m,x=.25,t=.5):
    d=m+1
    size=d**3
    n=np.array([sum(i!=0 for i in p) for p in product(range(d),repeat=3)])
    outer=np.diag(((n==0)|(n==3)).astype(float))
    groups=[]
    for s in (1,2):
        vectors=[]
        for labs in product(range(1,d),repeat=s):
            v=np.zeros(size)
            for j in range(3):
                active=np.zeros(3,dtype=bool)
                active[j]=True
                if s==2:
                    active=~active
                path=np.zeros(3,dtype=int)
                path[active]=labs
                amp=sqrt(x) if j!=2 else (-1)**(s+1)*sqrt(1-x)
                v[np.ravel_multi_index(tuple(path),(d,d,d))]=amp/sqrt(1+x)
            vectors.append(v)
        groups.append(np.array(vectors).T @ np.array(vectors))
    rest=np.eye(size)-outer-sum(groups)
    return x*sum(groups)-rest-t*outer,(*groups,rest,outer)


def scalar_score(tau):
    # Different calculation, using only binary histories, ordered by site and hole.
    p=0.
    for s,ids in enumerate(([4,2,1],[3,5,6])):
        b=np.array([1.,1.,(-1)**s*sqrt(3)])
        w=tau[np.ix_(ids,ids)]
        p+=np.vdot(b,w @ b).real/4-np.trace(w).real
    return p-.5*(tau[0,0].real+tau[7,7].real)


def state(areas=AREAS,k=0,prep="balanced",mode="resonant",ratio=1.,logged=False):
    rho=prepare(k,2,prep)
    if ratio==1.:
        direct=full(2,k,areas,rho,mode,logged)
        tau,_=temporal(2,k,areas,mode,logged)
        ref=lift_three(tau,2,[direction(2,k,rho,s) for s in range(4)])
        err=np.max(abs(direct-ref))
        assert err<EPS and abs(scalar_score(tau)-np.trace(S @ direct))<EPS
        return direct,err
    # Independent state for the imbalanced vacuum control.
    assert k==0 and not logged
    v=np.zeros((27,10),complex)
    for i,path in enumerate(product(range(3),repeat=3)):
        a=np.ones((1,1),complex)
        n=0
        for x,p in zip(path,areas):
            a=launch(2,n,p,mode,ratio)[x] @ a
            n+=int(x!=0)
        offset=n*(n+1)//2
        v[i,offset:offset+n+1]=a[:,0]
    return v @ v.conj().T,np.nan


S,OUT=operators(2)
FLAGS=(np.array(list(product(range(3),repeat=3)))!=0).astype(int)


def perturb(r,sd=0.,angle=0.,white=0.):
    delta=FLAGS[:,None,:]-FLAGS[None,:,:]
    phi=angle*delta[:,:,2]
    noise=np.exp(-.5*sd*sd*np.sum(delta**2,axis=2)+1j*phi)
    return (1-white)*r*noise+white*np.eye(27)/27


def score(r):
    return np.trace(S @ r).real


def row(name,r,err=np.nan):
    assert abs(np.trace(r)-1)<EPS and np.linalg.eigvalsh(r)[0]>-EPS
    prob=np.array([np.trace(h @ r).real for h in OUT])
    assert abs(sum(prob)-1.)<EPS and min(prob)>-EPS
    z=score(r)
    assert abs(z-(.25*sum(prob[:2])-prob[2]-.5*prob[3]))<EPS
    return dict(case=name,aligned_one=prob[0],aligned_two=prob[1],other=prob[2],
                neither_or_three=prob[3],ideal=z,response=.92*.96*z,reference_error=err)


def vector(a):
    a=np.asarray(a,dtype=complex)
    return a/np.linalg.norm(a)


def adversaries():
    out=[]
    # A coherent input across 1 and 3 only. It defeats the old single-cut score.
    _,_,v,r=inspect(2,0,AREAS)
    w=space(2) @ v
    old=-pt(np.outer(w,w.conj()),3)/r
    inp=state()[0]
    assert abs(np.trace(old@inp)-.284337391246096)<EPS
    e=np.eye(27)
    u=vector(e[1]+e[9])
    alt=np.vdot(u,old@u).real
    assert alt>.2844
    out.append(dict(case="old",input="entangled_13",previous=alt,now=np.vdot(u,S@u).real))
    tau,a=temporal(2,0,AREAS)
    # Weight in the two desired pure temporal sectors versus an aligned biseparable pair.
    pair_only=sum(abs(a[[4,1]])**2)/sum(abs(a[[4,2,1]])**2)
    proj=1-tau[0,0].real-tau[7,7].real
    assert pair_only>proj
    u=vector(a[1]*e[1]+a[4]*e[9])
    out.append(dict(case="raw_overlap",input="entangled_13",previous=pair_only,now=np.vdot(u,S@u).real))
    for x,t in ((.25,.5),(9/34,.50),(9/34,.55),(9/34,.5625),(.25,.49)):
        # A product across 3|12, saturating the analytic bound or invalidating a candidate.
        val=sqrt(2*x*(1-x))/(t+x)
        a=np.zeros(9)
        a[0],a[1],a[3],a[4]=val,1/sqrt(2),1/sqrt(2),-val
        b=np.kron(vector(a),vector([1,1,0]))
        prev=np.vdot(b,operators(2,x,t)[0]@b).real
        assert (abs(prev)<EPS if abs(t-x/(1-2*x))<EPS else prev>EPS)
        out.append(dict(case=f"x{x:.6f}_t{t:.4f}",input="product_3_12",previous=prev,
                        now=np.vdot(b,S@b).real))
    rng=np.random.default_rng(SEED)
    for m in (1,2,3,5):
        d=m+1
        H=operators(m)[0]
        for cut in range(3):
            # Condition on a random pure isolated register and maximize over the other two.
            best=-np.inf
            for _ in range(80):
                w=vector(rng.normal(size=d)+1j*rng.normal(size=d))
                f=np.kron(w[:,None],np.eye(d*d)).reshape(d,d,d,d*d)
                u=np.moveaxis(f,0,cut).reshape(d**3,d*d)
                best=max(best,np.linalg.eigvalsh(u.conj().T@H@u)[-1])
            assert best<EPS
            out.append(dict(case=f"ports{m}",input=f"isolated{cut+1}",previous=np.nan,now=best))
    assert max(r["now"] for r in out)<EPS
    save("robust-attack",out)
    print("old witness biseparable",alt,"raw overlap",proj,pair_only)


def trials(ideal,conservative=False):
    gap=.92*.96*ideal-.020-(.08 if conservative else 0.)
    if gap<=0:
        return None,None
    n=ceil(2*((sqrt(log(100))+sqrt(log(20)))/gap)**2)
    return n,.010+sqrt(2*log(100)/n)


def run():
    for effect in OUT:
        assert np.max(abs(effect@effect-effect))<EPS
    r,err=state()
    cases=[row("primary",r,err)]
    for name,kwargs in (("wrong_first",dict(areas=(AREAS[0]/2,*AREAS[1:]))),
                        ("equal",dict(areas=(29*pi/16,)*3)),
                        ("chirp",dict(areas=(3,8,5),mode="chirp")),
                        ("seed",dict(k=1,prep="phase")),("logged",dict(logged=True)),
                        ("weaker_link",dict(ratio=.98)),("imbalanced",dict(ratio=.80))):
        a,e=state(**kwargs)
        cases.append(row(name,a,e))
    swap=np.kron(np.eye(9),np.eye(3)[[0,2,1]])
    cases.append(row("wrong_label",swap @ r @ swap.T))
    cases.extend([row("dephased",perturb(r,sd=.2)),row("white",perturb(r,white=.05)),
                  row("offset",perturb(r,angle=.3)),
                  row("combined",perturb(state(ratio=.98)[0],sd=.15,angle=.15,white=.03))])
    save("robust-data",cases)
    scans=[]
    for key,hi in (("sd",1.),("angle",pi/2),("white",.5)):
        def val(x):
            return score(perturb(r,**{key:x}))
        for x in np.linspace(0.,hi,81):
            y=val(x)
            scans.append(dict(control=key,value=x,score=y,nominal=.92*.96*y))
        print(key,"zero",brentq(val,0.,hi),"guaranteed gap ends",brentq(lambda x:.92*.96*val(x)-.02,0.,hi))
    for ratio in np.linspace(.7,1.3,81):
        y=score(state(ratio=ratio)[0])
        scans.append(dict(control="link",value=ratio,score=y,nominal=.92*.96*y))
    save("robust-scan",scans)
    print(cases[0],trials(score(r)),trials(score(r),True))
    print("combined",cases[-1]["ideal"],trials(cases[-1]["ideal"]))
    adversaries()


if __name__=="__main__":
    run()
