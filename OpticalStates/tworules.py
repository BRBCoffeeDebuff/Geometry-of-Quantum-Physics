"""Build and replay finite mixtures of two readers for noisy qubit analyzers."""
from itertools import combinations
import numpy as np
from scipy.optimize import linprog
from common import save

rng=np.random.default_rng(55714)
alpha=np.sqrt(3)/2
rows=[]
library=[]


def norm(x):
    return np.linalg.norm(x,axis=-1)


def normalize(b):
    return b/norm(b)[...,None]


def put(name,test,n,v,u,p="",s="",k="",j=""):
    rows.append(dict(name=name,case=test,n=n,value=v,reference=u,extra=p,se=s,setting=k,label=j))


def rule(n,kind,index,T):
    E=np.zeros((n,4))
    if kind=="fixed":
        E[index[0],0]=1.
    if kind=="binary":
        i,j=index
        E[i,0]=E[j,0]=.5
        E[i,1:]=T[0]/2
        E[j,1:]=-T[0]/2
    if kind=="rank":
        E[:,0]=.25
        # Integrate top-two labels over the uniform sphere by edge angles.
        for i,j in combinations(range(4),2):
            k,l=sorted(set(range(4))-{i,j})
            v=T[i]-T[j]
            r=np.cross(v,T[k]-T[i])
            t=np.cross(v,T[l]-T[i])
            angle=np.arctan2(norm(np.cross(r,t)),r@t)
            E[i,1:]+=normalize(v)*angle/(4*np.pi)
            E[j,1:]-=normalize(v)*angle/(4*np.pi)
    return (E,kind,index,T)


def solve(L,E):
    A=np.array([c[0].ravel() for c in L]).T
    p=linprog(np.zeros(len(L)),A_eq=A,b_eq=E.ravel(),bounds=(0,None),
              method="highs",options={"primal_feasibility_tolerance":1e-9})
    if not p.success:
        assert p.status==2
        return []
    assert np.max(abs(A@p.x-E.ravel()))<1e-7
    selected=[(w,c) for w,c in zip(p.x,L) if w>1e-12]
    assert len(selected)<=4*len(E)-3
    return selected


def store(name,L):
    for l,(w,(_,kind,idx,T)) in enumerate(L):
        for j,x in enumerate(T):
            library.append(dict(name=name,branch=l,weight=w,kind=kind,i=idx[0],j=idx[-1],
                                vector=j,x=x[0],y=x[1],z=x[2]))


def replay(name,L,E):
    err=np.max(abs(sum(w*c[0] for w,c in L)-E))
    assert err<1e-7
    put(name,"recipe",len(L),err,0.,sum(w for w,c in L if c[1]=="rank"))
    store(name,L)
    n=120000
    for j,x in enumerate(normalize(rng.normal(size=(6,3)))):
        e=normalize(np.cross(x,[0.,1.,0.]))
        t=rng.uniform(0,2*np.pi,n)
        r=np.sqrt(rng.random(n))
        U=(np.outer(np.sqrt(1-r*r),x)+np.outer(r*np.cos(t),e)
           +np.outer(r*np.sin(t),np.cross(x,e)))
        choices=rng.choice(len(L),size=n,p=[w for w,c in L])
        answer=np.zeros(n,dtype=int)
        for l,(_,(_,kind,idx,T)) in enumerate(L):
            mask=choices==l
            u=U[mask]
            if kind=="fixed":
                answer[mask]=idx[0]
            elif kind=="binary":
                answer[mask]=np.where(u@T[0]>=0,idx[0],idx[1])
            elif kind=="rank":
                order=np.argsort(u@T.T,axis=1)
                answer[mask]=order[np.arange(len(u)),rng.integers(2,4,len(u))]
        for k,p in enumerate(E@np.r_[1,x]):
            se=np.sqrt(p*(1-p)/n)
            val=(answer==k).mean()
            assert abs(val-p)<6*se+5/n
            put(name,"heldout",n,val,p,"",se,j,k)


def fit(name,b):
    n=len(b)
    a=norm(b)/norm(b).sum()
    X=normalize(b)
    E=np.c_[a,alpha*X*a[:,None]]
    for i,t in enumerate(E):
        put(name,"target",i,*t)
    pairs=list(combinations(range(n),2))
    B=[rule(n,"fixed",(i,),np.zeros((1,3))) for i in range(n)]
    for i,j in pairs:
        B.append(rule(n,"binary",(i,j),normalize(X[i]-X[j])[None,:]))
    R=[rule(4,"rank",(0,3),X)] if n==4 else []
    chosen=[]
    for m in [0,8,48,192,768]:
        if m:
            for i,j in pairs:
                for v in normalize(rng.normal(size=(m,3))):
                    B.append(rule(n,"binary",(i,j),v[None,:]))
            if n==4:
                for s in range(m):
                    T=normalize(X+rng.normal(size=(4,3))*rng.uniform(.03,1.5))
                    R.append(rule(4,"rank",(0,3),T))
        q=solve(B,E)
        p=solve(B+R,E)
        full=solve(B+R,np.c_[a,X*a[:,None]])
        put(name,"fits",len(B+R),int(bool(q)),int(bool(p)),int(bool(full)),len(R))
        if not chosen and p:
            chosen=p
    assert chosen
    print(name,[(u["n"],u["value"],u["reference"],u["extra"]) for u in rows
                if u["name"]==name and u["case"]=="fits"])
    replay(name,chosen,E)


t=np.arange(3)*2*np.pi/3
fit("trine",np.c_[np.cos(t),np.sin(t),np.zeros(3)])
z=np.array([[1.,1.,1.],[-1.,-1.,1.],[-1.,1.,-1.],[1.,-1.,-1.]])
fit("tetra",z)
fit("skew",z@np.array([[1.,.14,.03],[0.,.84,.12],[.05,0.,1.11]]))
fit("axes",np.vstack([np.eye(3),-np.ones(3)]))
save("tworules-data",rows)
save("tworules-library",library)
print(len(rows),len(library))
