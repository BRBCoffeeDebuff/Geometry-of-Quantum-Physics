"""48V. Inference by changing the overlap of early and delayed amplitudes."""
from collections import Counter
from fractions import Fraction as Fr
from itertools import permutations
import numpy as np
from math import sqrt
from darkmode import count,threshold,delay
from fullclock import conv,patterns
from missingterm import columns,rank
from common import save


def one(t,p,r2):
    out=Counter()
    for q in set(permutations(t)):
        row={():1}
        for i,j in zip(t,q):
            if i==j:factor={():Fr(1,2),(i,):p/2,(i+1,):(1-p)/2}
            elif abs(i-j)==1:factor={():-1,(max(i,j),):1}
            else:row={};break
            row=conv(row,factor)
        if row:
            n=sum(i>j for i,j in zip(t,q))
            h=(p*(1-p)*r2/4)**n
            for key,c in row.items():out[key]+=c*h
    assert abs(sum(out.values())-1)<1.e-9
    return out


def maps(m,d,p,rho):
    t=patterns(m+1,d)
    cols=columns(m,d,2)
    P={s:one(s,p,rho*rho) for s in patterns(m,d)}
    F=np.zeros((len(t),len(cols)))
    w={s:i for i,s in enumerate(t)}
    for j,(u,v) in enumerate(cols):
        for k,g in conv(P[u],P[v]).items():
            F[w[k],j]+=float(g)
    R=np.eye(d+1)[[len(a)+len(b) for a,b in cols]].T
    even=np.array([sum(i%2==1 for i in s) for s in t])
    n=np.array(list(map(len,t)))
    E=np.unique(n*(d+1)+even,return_inverse=True)[1]
    return R,dict(time=F,parity=np.eye(E.max()+1)[E].T@F,total=np.eye(d+1)[n].T@F)


def test_ranks():
    rng=np.random.default_rng(4822)
    rows=[]
    for m in [3,5]:
        R,F=maps(m,4,.5,1.)
        _,G=maps(m,4,.5,.5)
        _,J=maps(m,4,.5,.75)
        _,S=maps(m,4,(2+sqrt(3))/4,1.)
        _,Z=maps(m,4,.5,0.)
        assert abs(S['total']-G['total']).max()<1.e-9
        for label,matrices in [('balanced',[F]),('tag2',[F,G]),('split2',[F,S]),
                               ('tag3',[F,G,J]),('marked',[Z])]:
            for kind in F:
                W=np.vstack([c[kind] for c in matrices])
                r=rank(W)
                miss=rank(np.vstack([W,R]))-r
                data=rng.dirichlet(np.ones(W.shape[1]),10).T
                gain=err=''
                if not miss:
                    L=R@np.linalg.pinv(W,rcond=1.e-11)
                    err=abs(L@(W@data)-R@data).max()
                    gain=np.linalg.norm(L[1])
                    assert err<1.e-8 and abs(L@W-R).max()<1.e-8
                if label in ('tag3','marked') or (label=='tag2' and kind!='total'):
                    assert not miss
                rows.append(dict(M=m,design=label,readout=kind,patterns=W.shape[1],
                                 rank=r,missing=miss,gain=gain,maxerr=err))
    save('visibility-data',rows)


def test_mix():
    C=delay(np.zeros(3))
    A=np.eye(4,3)/2
    D=C-A
    rows=[]
    for rho in np.linspace(0,1,41):
        tagged=np.vstack((A+rho*D,np.sqrt(1-rho*rho)*D))
        p=(1+np.sqrt(1-rho*rho))/2
        split=sqrt(2*p)*A+sqrt(2*(1-p))*D
        plus=count(sqrt(.9)*(A+np.exp(1j*np.arccos(rho))*D))
        minus=count(sqrt(.9)*(A+np.exp(-1j*np.arccos(rho))*D))
        Q=count(sqrt(.9)*tagged)
        single=Q[:,1]
        gap=.9**4*(1-rho*rho)/120
        assert max(abs(single[1]-single[0]-gap),abs(count(sqrt(.9)*split)-Q).max(),
                   abs((plus[0]+minus[0]-plus[1]-minus[1])/2).max())<1.e-8
        rows.append(dict(overlap=rho,early_fraction=p,A=single[0],B=single[1],gap=gap,
                         randomized=(plus[0,1]+minus[0,1])/2))
        if rho==.5:save('visibility-test',[threshold(*single,.001)])
    save('visibility-clicks',rows)


def exact():
    # Sums of independently labeled groups implement products of signed laws.
    # Each dictionary below is a signed combination of physical polynomials.
    rows=[]
    for rho in [Fr(1,2),Fr(2,3),Fr(1)]:
        p=Fr(1,2)
        X=one((0,1),p,rho**2)
        Y=one((1,2),p,rho**2)
        B=one((1,),p,rho**2)
        A=one((0,),p,rho**2)
        C=one((2,),p,rho**2)
        def comb(*terms):
            s=Counter()
            for a,b in terms:
                for k,v in b.items():s[k]+=a*v
            return {k:v for k,v in s.items() if v}
        def square(a):return conv(a,a)
        J=comb((1,B),(-1,{():1}))
        U=comb((1,X),(-1,conv(A,B)))
        V=comb((1,Y),(-1,conv(B,C)))
        for d in [1,2,3]:
            acc={():1};tot={():1}
            for val in [Fr(1,2),Fr(2,3),Fr(1)][:d]:
                z=1/(val*val)
                T=comb((1,square(J)),(-z,U),(-z,V))
                Q=comb((1,square(J)),(-4*z,U))
                Q1=Counter()
                for k,c in Q.items():Q1[(0,)*len(k)]+=c
                tot=conv(tot,Q1)
                acc=conv(acc,comb((1,square(T)),(-4*z*z,conv(U,V))))
            size=sum(abs(v) for v in acc.values())
            mass=sum(abs(v) for v in tot.values())
            assert (size==mass==0)==(rho in [Fr(1,2),Fr(2,3),Fr(1)][:d])
            rows.append(dict(settings=d,probe=str(rho),cap_clock=4*d,clock_residual=str(size),
                             cap_total=2*d,total_residual=str(mass)))
    save('visibility-exact',rows)


if __name__=="__main__":
    exact()
    test_ranks()
    test_mix()
