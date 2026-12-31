"""All three-output qubit readers of a common cosine record."""
import numpy as np
from scipy.optimize import minimize,linprog
from scipy.sparse import kron,eye,hstack,vstack,csr_matrix
from common import save

rng=np.random.default_rng(55710)
rows=[]
pi=np.pi
edges=[(0,1),(0,2),(1,2)]


def put(case,name,n,v,u,w="",z="",q="",r="",s=""):
    rows.append(dict(case=case,name=name,n=n,value=v,reference=u,extra=w,x=z,y=q,radius=r,gap=s))


def norm(x):
    return np.linalg.norm(x,axis=-1)


def common(C,r):
    pts=list(C)
    for i,j in edges:
        d=norm(C[j]-C[i])
        if d<1e-14 or d>r[i]+r[j]+1e-11 or d<abs(r[i]-r[j])-1e-11:
            continue
        e=(C[j]-C[i])/d
        u=(r[i]**2-r[j]**2+d*d)/(2*d)
        f=np.sqrt(max(0,r[i]**2-u*u))*np.array([-e[1],e[0]])
        pts.extend([C[i]+u*e+f,C[i]+u*e-f])
    for p in pts:
        if np.all(norm(p-C)<=r+1e-11):
            return p
    return None


def disks(a,b):
    r=.5-a[::-1]
    C=np.array([[0.,0.],b[0],-b[1]])
    lo,hi=0.,1.
    for _ in range(50):
        t=(lo+hi)/2
        if common(t*C,r) is None:
            hi=t
        else:
            lo=t
    t=lo
    p=common(C*t,r)
    F=np.array([p,b[0]*t-p,b[1]*t+p])
    assert np.all(norm(F)<=r+3e-10)
    return t,p,C,r,F


def dual(a,b):
    # Fix translation, normalize target pairing. Optimize the perimeter directly.
    r=.5-a[::-1]
    def Z(u):
        return np.vstack([u.reshape(2,2),[0.,0.]])
    def fun(u):
        z=Z(u)
        return sum(w*norm(z[i]-z[j]) for (i,j),w in zip(edges,r))
    c=b[:2].ravel()
    res=minimize(fun,c/(c@c),constraints={"type":"eq","fun":lambda u:u@c-1},
                 method="SLSQP",options={"ftol":1e-13,"maxiter":2000})
    assert res.success,res.message
    z=Z(res.x)
    return res.fun,z


def witness(z,a,b):
    X=[]
    lengths=[]
    W=[]
    for i,j in edges:
        u=z[i]-z[j]
        d=norm(u)
        for s in [1,-1]:
            x=s*u/d
            w=np.ones(3)
            w[i],w[j]=(0,-1) if s==1 else (-1,0)
            X.append(x)
            lengths.append(d)
            W.append(w)
    X=np.array(X)
    prob=np.array(lengths)/sum(lengths)
    return X,prob@(((a+X@b.T)*W).sum(1))


def integrated(X,n,align):
    phi=np.arctan2(X[:,1],X[:,0])
    raw=np.linspace(0,2*pi,n+1)
    if align:
        raw=np.sort(np.r_[raw,(phi+pi/2)%(2*pi)])
    # Exact positive-cosine mass on each angular cell, including cut cells.
    P=0.
    for j in [-1,0,1]:
        A=np.clip(raw[None,:]-phi[:,None]-2*pi*j,-pi/2,pi/2)
        P=P+.5*np.diff(np.sin(A),axis=1)
    assert np.max(abs(P.sum(1)-1))<1e-12
    return np.maximum(P,0)


def fit(X,a,b,n,align):
    P=integrated(X,n,align)
    m=P.shape[1]
    A=hstack([kron(eye(m),np.ones((1,3))),csr_matrix((m,1))])
    D=hstack([kron(csr_matrix(P),eye(3)),csr_matrix(-(X@b.T).reshape(-1,1))])
    res=linprog(np.r_[np.zeros(3*m),-1.],A_eq=vstack([A,D]),b_eq=np.r_[np.ones(m),np.tile(a,len(X))],
                bounds=(0,1),method="highs",options={"primal_feasibility_tolerance":1e-9,
                                                     "dual_feasibility_tolerance":1e-9})
    assert res.success,res.message
    return -res.fun


def test(name,b):
    b=b/norm(b).sum()
    a=norm(b)
    v,p,C,r,F=disks(a,b)
    u,z=dual(a,b)
    X,score=witness(z,a,b)
    _,tight=witness(z,a,v*b)
    assert abs(v-u)<1e-6 and abs(tight-.25)<1e-7
    assert score>.25
    T=rng.normal(size=(1000,3))
    T/=norm(T)[:,None]
    exact=a+v*T[:,:2]@b.T
    made=np.zeros_like(exact)
    for (i,j),w,g in zip(edges,r,F):
        h=T[:,:2]@g
        made[:,i]+=w+h
        made[:,j]+=w-h
    assert np.max(abs(made-exact))<1e-8
    put("target",name,0,v,u,score,p[0],p[1],max(a),score-.25)
    for i in range(3):
        put("effect",name,i,a[i],norm(b[i]),r[i],*b[i],norm(F[i]))
        put("separation",name,i,z[i,0],z[i,1],norm(F[i]),*F[i],r[i])
    for n in [24,96,384]:
        estimate=fit(X,a,b,n,False)
        assert estimate<=v+1e-6
        put("free",name,n,estimate,v)
    aligned=fit(X,a,b,24,True)
    assert abs(aligned-v)<1e-6
    put("cuts",name,24,aligned,v)
    if name in ("trine","right"):
        print(name,v,u,score,aligned)
    if name=="right":
        for t in [.8,v,1.]:
            for i in range(3):
                put("draw",name,i,t,v,score,*(C[i]*t),r[i])


test("trine",np.array([[1.,0.],[-.5,np.sqrt(3)/2],[-.5,-np.sqrt(3)/2]]))
test("right",np.array([[1.,0.],[0.,1.],[-1.,-1.]]))
for j in range(12):
    a,b,c=rng.uniform(.45,1.75,3)
    B=np.array([[a,0.],[b*np.cos(c),b*np.sin(c)]])
    test("asym"+str(j),np.vstack([B,-B.sum(0)]))

for k,(a,b) in enumerate([
    ([.6,.25,.15],[[-.25,-.15],[.25,0.],[0.,.15]]),
    ([.5,.5,0.],[[.5,0.],[-.5,0.],[0.,0.]]),
    ([.4,.27,.33],[[.2,0.],[.05,0.],[-.25,0.]])]):
    a,b=np.array(a),np.array(b)
    assert np.max(norm(b)-a)<1e-10 and norm(b.sum(0))<1e-12
    if a[0]>.5:
        assert norm(b[0]+b[1]+b[2])<1e-10 and 2*(a[1]+a[2])<=1
    else:
        assert abs(disks(a,b)[0]-1)<1e-7
    put("edge",str(k),0,max(a),1)
save("threecircles-data",rows)
print(len(rows),"rows")
