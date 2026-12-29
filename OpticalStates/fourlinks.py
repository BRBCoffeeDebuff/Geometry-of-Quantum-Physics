"""41R. The same link acts in more than one promotion sector."""
from itertools import combinations
from math import sqrt,cos,sin,pi,log,exp,ceil
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import expm_multiply,eigsh
from scipy.optimize import brentq
from scipy.stats import binom
from common import save


def speed(r):
    return sqrt((r-1)/(r*r//4))


def thresholds(r,x):
    c=speed(r)
    s,m=sin(x),cos(x)
    # 1-cos(z) and cos(z)-cos(t) evaluated without catastrophic cancellation.
    def residual(t,e):
        leak=2*sin(t/2)*sin(e+t/2)
        allowance=2*sin((t+e+x)/2)*sin((t+e-x)/2)/(m-s)
        return c*t+sqrt(max(0.,1-c*c))*leak+allowance-sin(x-e)
    hi=x/c
    if residual(x,0.)>=0:
        return x,hi,0.
    assert hi<pi/2 and residual(hi,0.)>=0
    lo=brentq(lambda t:residual(t,0.),x,hi,xtol=1.e-16)
    eta=brentq(lambda e:residual(x,e),0.,x,xtol=1.e-16)
    return lo,hi,eta


def designs():
    rows=[]
    for r in [3,4,5,6,8,12,16]:
        for x in np.unique(np.r_[np.linspace(.01,.45,45),.2,np.logspace(-5,-2,7)]):
            lo,hi,eta=thresholds(r,x)
            rows.append(dict(r=r,angle=x,lower=lo,exchange=hi,ratio=lo/x,
                limit=1/speed(r),eta=eta,cap=cos(eta)**2,achieved=cos(x*(1-speed(r)))**2))
    save("fourlinks-cost",rows)
    lo,hi,eta=thresholds(4,.2)
    gap=sin(eta)**2
    mid=1-gap/2
    p,q=1-.9*gap,1-.1*gap
    D=lambda y:mid*log(mid/y)+(1-mid)*log((1-mid)/(1-y))
    exponent=min(D(p),D(q))
    n=ceil(log(100)/exponent)
    cut=int(mid*n)+1
    save("fourlinks-test",[dict(angle=.2,lower=lo,exchange=hi,eta=eta,gap=gap,bias=gap/10,
          cap=1-gap,midpoint=mid,n=n,cut=cut,risk=exp(-n*exponent),
          actual0=binom.sf(cut-1,n,p),actual1=binom.cdf(cut-1,n,q))])
    rng=np.random.default_rng(4124)
    out=[]
    for name,v in [("at_cap",1-gap),("exchange",cos(.2*(1-speed(4)))**2),("ideal",1.)]:
        draws=rng.random(n)<v
        for k in [1000,10000,n]:
            out.append(dict(case=name,p=v,n=k,failures=k-draws[:k].sum(),
                    se=sqrt(v*(1-v)/k),rate=draws[:k].mean()))
    save("fourlinks-sampling",out)


def many(r,h=0,k=0):
    # Physical order lower0, upper0, lower1, upper1, ... , hidden.
    n,d=r+k,2*r+h
    states=list(combinations(range(d),n))
    loc={s:i for i,s in enumerate(states)}
    def hop(i):
        cols,rows,signs=[],[],[]
        for j,s in enumerate(states):
            if 2*i in s and 2*i+1 not in s:
                v=list(s)
                g=(-1)**v.index(2*i)
                v.remove(2*i)
                v.append(2*i+1)
                v=sorted(v)
                cols.append(j)
                rows.append(loc[tuple(v)])
                signs.append(g*(-1)**v.index(2*i+1))
        return csr_matrix((signs,(rows,cols)),shape=(len(states),len(states)),dtype=float)
    H=sum(hop(j) for j in range(1,r))@hop(0).T/sqrt(r-1)
    def sym(center,num,eta):
        y=np.zeros(len(states),complex)
        for J in combinations(range(1,r),num):
            v=[center]+[2*i+int(i in J) for i in range(1,r)]
            for amp,w in zip(eta,combinations(range(2*r,d),k)):
                y[loc[tuple(v)+w]]=amp
        return y/np.linalg.norm(y)
    return states,sym,1j*(H-H.T)


def spin(r,j,link):
    left=list(combinations(range(1,r),j-1))
    right=list(combinations(range(1,r),j))
    R=np.zeros((len(right),len(left)),complex)
    for k,S in enumerate(left):
        for i in range(1,r):
            if i not in S:
                R[right.index(tuple(sorted(S+(i,)))),k]=link[i-1]
    return R


def stars():
    rows=[]
    grid=[]
    for r in [2,3,4,5,6]:
        states,sym,H=many(r)
        emax=eigsh(H,k=1,which="LA",return_eigenvectors=False,v0=np.arange(1,len(states)+1))[0]
        A=sym(1,0,[1.])
        B=sym(0,1,[1.])
        J=np.array([sum(i%2 for i in v) for v in states])
        # A deliberately truncated generator, which has higher body order.
        P=diags((J==1).astype(float))
        truncated=P@H@P
        trunc_norm=eigsh(truncated,k=1,which="LA",return_eigenvectors=False,
                         v0=np.arange(1,len(states)+1))[0]
        for j in range(1,r):
            leaf=np.ones(r-1)/sqrt(r-1)
            sv=np.linalg.svd(spin(r,j,leaf),compute_uv=False)[0]
            pred=sqrt(j*(r-j)/(r-1))
            u,v=sym(1,j-1,[1.]),sym(0,j,[1.])
            amp=abs(np.vdot(v,H@u))
            cut=abs(np.vdot(v,truncated@u))
            err=max(abs(amp-pred),abs(sv-pred),abs(emax-1/speed(r)),abs(trunc_norm-1))
            assert err<1.e-9
            rows.append(dict(r=r,j=j,dim=len(A),predicted=pred,spin=sv,fermion=amp,
                         full_width=emax,cut_width=trunc_norm,cut_amp=cut,error=err))
        for x in [.2,.05,1.e-3]:
            W=cos(x)*A+sin(x)*B
            for name,K,t in [("whole",H/emax,x),("attain",H/emax,x*emax),
                             ("truncated",truncated,x)]:
                y=expm_multiply(-1j*t*K,A)
                expected=x*speed(r) if name=="whole" else x
                err=np.linalg.norm(y-A*cos(expected)-B*sin(expected))
                assert err<1.e-9
                for n in [1,4,16,64]:
                    z=A.copy()
                    G=-1j*t/n*K
                    for _ in range(n):
                        a=G@z
                        b=G@(z+a/2)
                        c=G@(z+b/2)
                        d=G@(z+c)
                        z+=(a+2*b+2*c+d)/6
                    step=np.linalg.norm(y-z)
                    grid.append(dict(r=r,x=x,driver=name,time=t,steps=n,prob=abs(np.vdot(W,y))**2,
                                     exact_error=err,step_error=step))
                assert step<1.e-8
    save("fourlinks-data",rows)
    save("fourlinks-grid",grid)


def annihilators(states,d,p):
    n=len(states[0])
    final={s:j for j,s in enumerate(combinations(range(d),n-p))}
    maps=np.zeros((len(final),len(list(combinations(range(d),p))),len(states)))
    for l,terms in enumerate(combinations(range(d),p)):
        for j,s in enumerate(states):
            if set(terms)<=set(s):
                w=list(s)
                sign=1
                for i in terms:
                    sign*=(-1)**w.index(i)
                    w.remove(i)
                maps[final[tuple(w)],l,j]=sign
    return maps


def random_tests():
    rng=np.random.default_rng(4123)
    def sample(shape):
        return rng.normal(size=shape)+1j*rng.normal(size=shape)
    out=[]
    for h,k,runs in [(0,0,36),(2,1,10)]:
        r=4
        states,sym,H=many(r,h,k)
        maps=[annihilators(states,2*r+h,p) for p in (1,2)]
        for rep in range(runs):
            eta=sample(2) if h else [1.]
            G=np.zeros(H.shape,complex)
            for M in maps:
                raw=sample((M.shape[1],)*2)
                G+=np.einsum('kpi,pq,kqj->ij',M,raw+raw.conj().T,M,optimize=True)
            phase=rng.uniform(0,2*pi)
            G+=np.cos(phase)*H.toarray()+np.sin(phase)*abs(H.toarray())
            lo,hi=np.linalg.eigvalsh(G)[[0,-1]]
            G=(2*G-(hi+lo)*np.eye(len(G)))/(hi-lo)
            a,b=sym(1,0,eta),sym(0,1,eta)
            c,d=sym(1,1,eta),sym(0,2,eta)
            direct=np.vdot(b,G@a)
            double=np.vdot(d,G@c)
            delta=abs(double-2*direct/sqrt(3))
            assert max(delta,abs(direct)-speed(r),np.linalg.norm(G-G.conj().T))<1.e-9
            out.append(dict(extra=h,rep=rep,direct=abs(direct),double=abs(double),error=delta))
    save("fourlinks-controls",out)


if __name__=="__main__":
    designs()
    stars()
    random_tests()
