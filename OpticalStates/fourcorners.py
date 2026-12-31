"""A finite score and an arbitrary spherical reader for tetrahedral measurements."""
from itertools import permutations,product
import numpy as np
from common import save

rng=np.random.default_rng(55711)
rows=[]
pi=np.pi
N=np.array([x for x in product([-1,1],repeat=3) if np.prod(x)>0])/np.sqrt(3)
pairs=list(permutations(range(4),2))
X=np.array([N[i]-N[j] for i,j in pairs])/np.sqrt(8/3)
W=np.array([[0 if i==l else -2 if j==l else 1 for l in range(4)] for i,j in pairs])
V=np.sqrt(6)/pi*np.arccos(1/3)
B=V/np.sqrt(6)
P=np.sqrt(2/3)


def put(case,n,v,y,z,a="",b="",s="",l=""):
    rows.append(dict(case=case,n=n,v=v,value=y,reference=z,extra=a,test=b,se=s,label=l))


def score(nodes):
    # Integrate every signed permutation of a sector of the unit sphere.
    t,w=np.polynomial.legendre.leggauss(nodes)
    phi=(t[:,None]+1)*pi/8
    edge=np.arctan(1/np.cos(phi))
    theta=(t[None,:]+1)*edge/2
    weights=(w[:,None]*w[None,:]*pi/8*edge/2*np.sin(theta)).ravel()/(4*pi)
    U=np.stack([np.cos(theta),np.sin(theta)*np.cos(phi),np.sin(theta)*np.sin(phi)],-1).reshape(-1,3)
    total=mass=mean=0.
    table=np.zeros((12,4))
    for perm in permutations(range(3)):
        for signs in product([-1,1],repeat=3):
            Y=U[:,perm]*np.array(signs)
            H=4*np.maximum(0,Y@X.T)
            value=H@W/12
            total+=np.dot(weights,value.max(1))
            mass+=weights.sum()
            mean+=np.dot(weights,np.max(abs(Y),axis=1))
            order=np.argsort(Y@N.T,axis=1)
            response=(np.eye(4)[order[:,-1]]+np.eye(4)[order[:,-2]])/2
            table+=H.T@(response*weights[:,None])
    err=np.max(abs(table-(1+V*X@N.T)/4))
    put("quadrature",nodes,V,total,B,2*mean/np.sqrt(3),mass,err)
    if nodes>=16:
        assert max(abs(total-B),abs(mass-1),abs(2*mean/np.sqrt(3)-V),err)<1e-7
    print(nodes,total,err)


def spinor(x):
    return np.array([1+x[2],x[0]+1j*x[1]])/np.sqrt(2*(1+x[2]))


def draws():
    A=np.stack([spinor(x).conj() for x in N])/np.sqrt(2)
    assert np.max(abs(A.conj().T@A-np.eye(2)))<1e-12
    n=150000
    for j,x in enumerate(np.vstack([X,N,-N,[[1.,0.,0.],[0.,0.,1.]]])):
        ideal=abs(A@spinor(x))**2
        assert np.max(abs(ideal-(1+N@x)/4))<1e-10
        e=np.cross(x,[1.,0.,0.] if abs(x[0])<.9 else [0.,1.,0.])
        e/=np.linalg.norm(e)
        t=rng.uniform(0,2*pi,n)
        r=np.sqrt(rng.random(n))
        u=np.outer(np.sqrt(1-r*r),x)+np.outer(r*np.cos(t),e)+np.outer(r*np.sin(t),np.cross(x,e))
        proj=u@N.T
        order=np.argsort(proj,axis=1)
        y=order[np.arange(n),rng.integers(2,4,n)]
        i,k=np.asarray(pairs)[rng.integers(0,12,n)].T
        edge=np.where(proj[np.arange(n),i]>proj[np.arange(n),k],i,k)
        for case,out,v in [("bestpair",y,V),("binary",edge,P),("nearest",order[:,-1],V)]:
            for l in range(4):
                target=(1-v)/4+v*ideal[l]
                val=(out==l).mean()
                se=np.sqrt(target*(1-target)/n)
                if case!="nearest":
                    assert abs(val-target)<6*se+5/n
                put(case,n,v,val,target,ideal[l],j,se,l)


for count in [3,6,12,16,28]:
    score(count)
draws()
print("thresholds",P,V,B,1/np.sqrt(6))
n=1000000
line=B+.002+3*np.sqrt(np.log(1/.004)/(2*n))
for eff in [.99,.999,1.]:
    p=eff*(1+N@X[0])/4
    # Weight simulated categorical outputs by the actual first input label.
    prob=np.r_[p,1-eff]
    vals=np.r_[W[0],-2]
    v=prob@vals
    se=np.sqrt((prob@(vals**2)-v*v)/n)
    power=(rng.multinomial(n,prob,10000)@vals/n>line).mean()
    put("power",n,1,v,line,eff,power,se)
    print(eff,v,line,se,power)
for v in np.linspace(.75,1,101):
    put("curve",n,v,v/np.sqrt(6),B,P/np.sqrt(6),line)
save("fourcorners-data",rows)
print(len(rows),"rows")
