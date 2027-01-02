"""49C. Cost of keeping all pairs compatible with independent dial responses."""
import numpy as np
from itertools import product,combinations
from math import sqrt,pi,ceil,log,exp
from common import save

X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
I=np.eye(2)
pairs=list(combinations(range(3),2))
phases=np.arange(6)*pi/3


def kron(*xs):
    v=np.array([1])
    for x in xs:v=np.kron(v,x)
    return v


def local(o):
    return kron(*(o.get(j,I) for j in range(3)))


def pure(t):
    a=np.array([1,np.exp(1j*t)])/sqrt(2)
    return np.outer(a,a.conj())


def m(t):
    return np.cos(t)*X+np.sin(t)*Y


def D(j):
    x=np.array([int(i).bit_count()==j for i in range(8)],float)
    return x/np.linalg.norm(x)


def maps():
    central=np.column_stack([D(1),D(2)])
    k=[np.column_stack([D(0)/2,sqrt(3)*D(1)/4]),3*central/4,
       np.column_stack([sqrt(3)*D(2)/4,D(3)/2])]
    return {"pair":k,"central":[central]}


def reduced(w,j,k):
    order=[j,k,3-j-k]
    z=w.reshape([2]*6).transpose(order+[i+3 for i in order]).reshape(4,2,4,2)
    return np.trace(z,axis1=1,axis2=3)


def op():
    # Empirical six-phase operators. Reference transposition is necessary.
    F=np.zeros((16,16),complex)
    for t in phases:
        for j in range(3):
            F+=2*kron(pure(t).T,local({j:m(t)}))/18
    C=sum(kron(I,local({j:s,k:s})) for j,k in pairs for s in [X,Y])/6
    G=sum(kron(X,local({j:X}))-kron(Y,local({j:Y})) for j in range(3))/6
    assert np.max(abs(F-G))<1.e-10
    table=[]
    for name,A,target in [("free",F,2/3),("trade",F-C/4,.5)]:
        e=np.linalg.eigvalsh(A)
        assert abs(e[-1]-target)<1.e-10
        for i,x in enumerate(e):table.append(dict(name=name,i=i,value=x))
    save("phaseprice-spectrum",table)
    return F,C


def out(k,t):
    return sum(a@pure(t)@a.conj().T for a in k)


def choi(k):
    return sum(np.outer(a.T.ravel(),a.T.ravel().conj()) for a in k)/2


def diagnostics(F,C,rng):
    table=[]
    cases=maps()
    for l in range(100):
        n=1+l%7
        v=rng.normal(size=(8*n,2))+1j*rng.normal(size=(8*n,2))
        cases["asym"+str(l)]=np.split(np.linalg.qr(v)[0],n)
    for name,k in cases.items():
        assert np.max(abs(sum(a.conj().T@a for a in k)-I))<1.e-10
        J=choi(k)
        r=np.trace(F@J).real
        c=np.trace(C@J).real
        scores=[];cost=[]
        for t in phases:
            w=out(k,t)
            scores.extend(np.trace(local({j:m(t)})@w).real for j in range(3))
            cost.extend(np.trace(local({i:s,j:s})@w).real for i,j in pairs for s in [X,Y])
        assert max(abs(r-np.mean(scores)),abs(c-np.mean(cost)))<1.e-9
        assert r-c/4<=.5+1.e-10
        if name=="pair":assert max(abs(r-5/8),abs(c-.5))<1.e-10
        if name=="central":assert max(abs(r-2/3),abs(c-2/3))<1.e-10
        table.append(dict(name=name,R=r,C=c,slack=.5+c/4-r,rank=len(k)))
    save("phaseprice-data",table)


def pair_check(rng):
    rows=[]
    for t in [*phases,.312,2.636,4.184]:
        z=out(maps()["pair"],t)
        # Two diagonal directions and their antipodes, with adjustable bias.
        mix=np.zeros((4,4),complex)
        for h,s in product([1,-1],repeat=2):
            p=(1+h*5*sqrt(2)/8)/4
            v=pure(t+s*pi/4+(h<0)*pi)
            mix+=p*kron(v,v)
        gap=signerr=0.
        for i,j in pairs:
            w=reduced(z,i,j)
            gap=max(gap,np.max(abs(mix-w)))
            for a,b in rng.uniform(0,2*pi,(7,2)):
                for h,s in product([1,-1],repeat=2):
                    pr=np.trace(kron(I+h*m(a),I+s*m(b))@w).real/4
                    pred=(1+5*(h*np.cos(t-a)+s*np.cos(t-b))/8+h*s*np.cos(a-b)/2)/4
                    signerr=max(signerr,abs(pr-pred))
        contract=sum(np.trace(kron(m(t),s,s)@z).real for s in [X,Y])
        assert max(gap,signerr,abs(contract-.75))<1.e-8
        rows.append(dict(phase=t,pair_error=gap,sign_error=signerr,contraction=contract,
                         one=np.trace(kron(m(t),I,I)@z).real))
    save("phaseprice-pairs",rows)


def labels():
    rows=[]
    for name in ("estimate","label","pair","central"):
        values=[]
        for t in phases:
            if name=="estimate":
                z=sum(np.trace(pure(t)@pure(u)).real*kron(*([pure(u)]*3))/3 for u in phases)
            elif name=="label":z=kron(*([pure(t)]*3))
            else:z=out(maps()[name],t)
            values.append([np.trace(kron(m(t),I,I)@z).real,
                           sum(np.trace(kron(I,s,s)@z).real for s in [X,Y])/2])
        r,c=np.mean(values,axis=0)
        if name=="label":assert r-c/4>.5+.2
        if name=="estimate":assert abs(r-.5)<1.e-8
        rows.append(dict(method=name,R=r,C=c,fidelity=(1+r)/2,score=.9*r))
    save("phaseprice-summary",rows)
    q=.90*5/8
    r=.90*2/3
    g=(r-q)/2-.005
    n=ceil(2*log(100)/g**2)
    save("phaseprice-test",[dict(arrow=q,quantum=r,cut=(q+r)/2,margin=g,
                                 N=n,risk=exp(-n*g**2/2))])


if __name__=="__main__":
    rng=np.random.default_rng(4903)
    diagnostics(*op(),rng)
    pair_check(rng)
    labels()
