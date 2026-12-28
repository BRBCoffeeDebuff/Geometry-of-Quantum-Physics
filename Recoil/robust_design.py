"""Optional 28G design search. The independent verifier needs no optimizer."""
import argparse
from itertools import product
import numpy as np
import cvxpy as cp
from train import full
from bright import prepare

INDEX=list(product(range(3), repeat=3))
DIM=len(INDEX)
E=np.eye(DIM)
PULSES=(3*np.pi/4,15*np.pi/8,5*np.pi/8)


def blocks(cut):
    def sector(x):
        return tuple(sum((1-2*(i==cut)) for i in range(3) if x[i]==j) for j in (1,2))
    groups={}
    for i,x in enumerate(INDEX):
        groups.setdefault(sector(x),[]).append(i)
    return list(groups.values())


def matrix(cut):
    a=0
    for group in blocks(cut):
        u=E[:,group]
        a+=u@cp.Variable((len(group),)*2,symmetric=True)@u.T
    return a


def psd(a,cut):
    return [a[g,:][:,g] >> 0 for g in blocks(cut)]


def trans(a,cut):
    # Tensor transposition as a sparse permutation of matrix entries.
    axes=list(range(6))
    axes[cut],axes[cut+3]=axes[cut+3],axes[cut]
    order=np.arange(DIM**2).reshape((3,)*6).transpose(axes).flatten()
    return cp.reshape(cp.reshape(a,(DIM**2,),order="C")[order],(DIM,DIM),order="C")


def templates(kind):
    # Number-preserving, real operators insensitive to an overall rotation of modes.
    bits=np.array(INDEX)!=0
    ns=bits.sum(axis=1)
    if kind=="pair":
        yield "1",E
        for i in range(3):
            yield "n"+str(i),np.diag(bits[:,i].astype(float))
    else:
        yield "empty",np.diag((ns==0).astype(float))
        yield "full",np.diag((ns==3).astype(float))
        for n in (1,2):
            for i in range(3):
                yield f"d{n}{i}",np.diag(((ns==n)&(bits[:,i]==(n==1))).astype(float))
    for i,j in ((0,1),(0,2),(1,2)):
        perm=np.zeros((DIM,DIM))
        for row,x in enumerate(INDEX):
            y=list(x)
            y[i],y[j]=y[j],y[i]
            perm[row,INDEX.index(tuple(y))]=1.
        diff=bits[:,i]!=bits[:,j]
        both=bits[:,i]&bits[:,j]
        if kind=="pair":
            yield f"both{i}{j}",np.diag(both.astype(float))
            yield f"swap{i}{j}",perm*both
            yield f"hop{i}{j}",perm*diff
        else:
            yield f"x1{i}{j}",perm*(diff&(ns==1))
            if kind=="ordered":
                s=np.zeros_like(perm)
                for row,x in enumerate(INDEX):
                    if ns[row]==2 and diff[row]:
                        y=list(x)
                        y[i],y[j]=y[j],y[i]
                        labels=iter([c for c in x if c])
                        s[row,INDEX.index(tuple(next(labels) if c else 0 for c in y))]=1.
                yield f"x2{i}{j}",s
            else:
                yield f"x2{i}{j}",perm*(diff&(ns==2))


def target(typo=False):
    return full(2,0,(PULSES[0]/2,*PULSES[1:]) if typo else PULSES,prepare(0,2,"balanced"),"resonant",False).real


def search(kind,solver="CLARABEL",fixed=None,typo=False):
    rho=target(typo)
    coeff={}
    if fixed is not None:
        w=cp.Constant(-fixed)
        mu=cp.Variable()
        constraints=[]
        objective=cp.Maximize(mu)
    else:
        if kind=="all":
            w=matrix(-1)
        else:
            features=dict(templates(kind))
            coeff={name:cp.Variable() for name in features}
            w=sum(coeff[k]*v for k,v in features.items())
        mu=0
        constraints=psd(E+w,-1)+psd(E-w,-1)
        objective=cp.Minimize(cp.trace(rho@w))
    qs=[]
    for i in range(3):
        q=matrix(i)
        qs.append(q)
        constraints+=psd(q-mu*E,i)+psd(w-trans(q,i)-mu*E,-1)
    problem=cp.Problem(objective,constraints)
    opts={"eps":1.e-7,"max_iters":100000} if solver=="SCS" else {}
    value=problem.solve(solver=solver,**opts)
    print(kind,solver,problem.status,value,flush=True)
    if coeff:
        print({k:round(-float(v.value),6) for k,v in coeff.items()})
    return -w.value,[q.value for q in qs],value


def candidate(x,y,t):
    def entry(key):
        if key in ("empty","full"):
            return -t
        if key.startswith("d"):
            return -x if key[2]=="2" else x-1
        if key.endswith("01"):
            return x
        return y if key[1]=="1" else -y
    return sum(v*entry(key) for key,v in templates("ordered"))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--solver",choices=["CLARABEL","SCS"],default="CLARABEL")
    parser.add_argument("--typo",action="store_true")
    p=parser.parse_args()
    for k in ("pair","ordered","hop","all"):
        search(k,p.solver,typo=p.typo)
    if not p.typo:
        for t in (.50,.55,.58,.60,.625,2/3,1.):
            w=candidate(9/34,15/34,t)
            print(t,np.trace(target()@w),end=" ")
            search("rational",p.solver,fixed=w)
        w=candidate(.25,np.sqrt(3)/4,.50)
        print(np.trace(target()@w),end=" ")
        search("fixed",p.solver,fixed=w)
