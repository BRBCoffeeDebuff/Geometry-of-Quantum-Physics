"""46S. A positive-energy constraint on two local phase comparisons."""
from math import pi,sqrt,sin,cos
from scipy.optimize import linprog
from scipy.linalg import block_diag
import numpy as np
from common import save
from averageclock import choose

q=pi/2
b=q-1
kappa=1-(1+2*b)/pi


def limits(e,delta=0.):
    r=2*sqrt(max(e,0.))  # exactly correct baseline in these examples
    off=(delta+sqrt(1+b*b)*r/q)/kappa
    return min(off,1+delta), min(2+delta,delta+2*sqrt(q*off+r))


def factor(h,active,align):
    p=sin(q*h/2)**2
    x=np.array([1-2*p-h,1-2*p+h]) if active else np.array([0.,2.])
    u=np.ones(2)/sqrt(2) if active else np.sqrt([1-p,p])
    v=np.array([-u[1],u[0]])
    s=1j if active else 1.
    raw=np.vdot(v,np.exp(1j*q*x)*u)/s
    twist=np.exp(-1j*np.angle(raw)) if align else 1.
    return x,u,np.vstack([u,twist*v])


def device(h,align=True):
    # Orthogonal storage tags. Each contains two independent energy factors.
    X=[]
    P=[]
    W=[]
    for j in range(2):
        x,u,M=factor(h,j==0,align)
        y,v,N=factor(h,j==1,align)
        X.append(np.stack([np.repeat(x,2),np.tile(y,2)]))
        P.append(np.kron(u,v))
        W.append(np.kron(M,N))
    return np.hstack(X),block_diag(*P).T,block_diag(*W)


def run(h,align=True):
    X,V,W=device(h,align)
    assert np.linalg.norm(W.conj().T@W-np.eye(8))<1.e-9
    assert np.linalg.norm(V.T@V-np.eye(2))<1.e-9
    assert X.min()>=0
    prob=(abs(V)**2).T
    means=prob@X.T
    assert max(abs(means.sum(axis=1)-1))<1.e-9
    err=prob[0]@abs(X[0]-1)
    assert abs(err-h)<1.e-9
    rates=[]
    for c in (np.zeros(2),np.eye(2)[0],np.eye(2)[1]):
        # Physical action and one fixed retrieval on the entangled input.
        Y=(W@(np.exp(1j*q*(c@X))[:,None]*V)/sqrt(2)).reshape(2,4,2)
        target=np.diag(np.exp(1j*q*c))/sqrt(2)
        proj=np.einsum('ij,ikj->k',target.conj(),Y)
        loss=Y-target[:,None,:]*proj[None,:,None]
        rates.append(np.linalg.norm(loss)**2)
        assert abs(1-np.linalg.norm(proj)**2-rates[-1])<1.e-9
    assert rates[0]<1.e-9 and abs(rates[1]-rates[2])<1.e-9
    p=sin(q*h/2)**2
    analytic=(1-2*p)**2*sin(pi*p/2)**2
    if align:
        assert abs(rates[1]-analytic)<1.e-9
    ma,md=limits(max(rates[1:]))
    assert means[0,1]<=ma+1.e-9 and means[0,1]+err<=md+1.e-9
    bypass=prob[0]@(np.sin(q*(X[0]-1)/2)**2)
    return dict(deviation=h,aligned=int(align),rare=p,off=means[0,1],whole=means[0,1]+err,
                measured=rates[1],aligned_formula=analytic,off_limit=ma,
                distance_limit=md,bypass=bypass)


def independent():
    rng=np.random.default_rng(4619)
    rows=[]
    for kind in ('grid','irregular'):
        for top in (2,5,20):
            for n in (80,320):
                a=np.linspace(0,top,n+1) if kind=='grid' else rng.uniform(0,top,n)
                x=np.unique(np.r_[0.,1.,a])
                # Independent local distributions for the active and inactive inputs.
                # The extremal phase constraint is complex, hence two real equalities.
                phase=np.exp(1j*q*x)
                z=np.r_[phase,-1j*phase]
                M=np.stack([np.r_[np.ones(len(x)),np.zeros(len(x))],
                            np.r_[np.zeros(len(x)),np.ones(len(x))],z.real,z.imag])
                obj=np.tile(x,2)
                res=linprog(obj,A_eq=M,b_eq=[1,1,0,0],bounds=(0.,None),method="highs")
                assert res.success and abs(res.fun-1)<1.e-6
                a_slack=q*x-(1-np.cos(q*x)+b*np.sin(q*x))
                i_slack=q*x-(b*(1-np.cos(q*x))-np.sin(q*x))-kappa*q*x
                assert min(a_slack.min(),i_slack.min())>-1.e-9
                rows.append(dict(grid=kind,top=top,n=n,minimum=res.fun,
                                 active_slack=a_slack.min(),inactive_slack=i_slack.min()))
    save("selfreference-lp",rows)


def main():
    rows=[run(h,a) for h in np.r_[np.geomspace(.001,.45,71),.2,.0003]
          for a in (True,False)]
    save("selfreference-data",rows)
    independent()
    t=run(.2)
    tests=[]
    for method in ('measured','bypass'):
        f=t[method]
        tests.append(dict(setting=method,deviation=.2,miss=f,bias=.0002,**choose(f)))
    save('selfreference-test',tests)
    controls=[]
    for name,P in [('correct',np.eye(2)),('one_only',np.diag([1.,0.])),
                   ('split',np.array([[.9,.1],[.1,.9]])),
                   ('extra',np.eye(2)+.4*np.ones((2,2))),
                   ('signed',np.eye(2)+np.array([[-.4,-.4],[.4,.4]]))]:
        for r,c in enumerate(np.eye(2)):
            z=np.exp(1j*q*(c@P-c))
            controls.append(dict(model=name,setting=r,cap=P.sum()/2,least=P.min(),
                                 miss=abs(z[0]-z[1])**2/4))
    save('selfreference-controls',controls)


if __name__=="__main__":
    main()
