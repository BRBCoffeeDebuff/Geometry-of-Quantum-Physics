"""Information cost of a single extra trine using area-spread input scores."""
import numpy as np
from itertools import permutations
from common import save

rng=np.random.default_rng(55715)
rows=[]
n=200000
base=np.arange(3)*2*np.pi/3
axes=np.c_[np.cos(base),np.sin(base),np.zeros(3)]
pairs=list(permutations(range(3),2))
X=np.array([(axes[i]-axes[j])/np.sqrt(3) for i,j in pairs])
W=np.array([[0 if i==l else -1 if j==l else 1 for l in range(3)] for i,j in pairs])
R=np.sqrt(3)/2
B=2+1/np.sqrt(8)


def put(case,v,h,u,q,w="",s="",n=""):
    rows.append(dict(case=case,v=v,h=h,value=u,reference=q,extra=w,se=s,n=n))


def sphere():
    u=rng.normal(size=(n,3))
    return u/np.linalg.norm(u,axis=1)[:,None]


def check(case,v,h,y,ref):
    se=y.std(ddof=1)/np.sqrt(n)
    assert abs(y.mean()-ref)<6*se+5/n
    put(case,v,h,y.mean(),ref,"",se,n)


def scores(p):
    Wbest=(p@W).max(1)
    error=np.zeros(len(p))
    for k in range(3):
        u=[i for i,(_,j) in enumerate(pairs) if j==k]
        error+=np.min(p[:,u],1)
    return Wbest,error


p=4*np.maximum(0,sphere()@X.T)
a,b=scores(p)
assert np.max(abs(a-b))<1e-9
check("identity",1,0,a/6,.25)
t,u=scores(np.eye(6))
assert np.min(t-u)==1
put("input_tag",1,0,t.mean(),u.mean())
p2=4*np.maximum(0,sphere()@X.T)
p3=rng.random((n,6))*4
a,b=scores(p3)
u,v=scores(p2)
diff=p3-p2
upper=np.maximum(diff,0).sum(1)+2*np.maximum(-diff,0).sum(1)
assert (a-b-u+v-upper).max()<1e-9
put("contrast",1,0,(a-b-u+v-upper).max(),0)


def spinor(x):
    return np.column_stack([1+x[:,2],x[:,0]+1j*x[:,1]])/np.sqrt(2*(1+x[:,2]))[:,None]


U=np.sqrt(2/3)*spinor(axes).conj()
for h in [(1-R)/2,.01,.025]:
    axis=sphere()
    d=rng.beta(1.5,.5,n)*h
    c=1-2*d
    s=2*np.sqrt(d*(1-d))
    ind=rng.integers(0,6,n)
    x=X[ind]
    y=x*c[:,None]+s[:,None]*np.cross(axis,x)+(1-c)[:,None]*axis*((axis*x).sum(1)[:,None])
    assert np.max(abs((y*y).sum(1)-1))<1e-9
    cap=(1-(y*x).sum(1))/(2*h)
    assert np.min(cap)>-1e-9 and np.max(cap)<=1+1e-9
    for k in [1,2,3]:
        check("moment"+str(k),1,h,cap**k,1/(k+1))
    prob=abs(spinor(y)@U.T)**2
    assert np.max(abs(prob-(1+y@axes.T)/3))<1e-9
    out=(rng.random(n)[:,None]>prob.cumsum(1)).sum(1)
    check("spinor",1,h,W[ind,out],(1-h)*np.sqrt(3)/6)
    # Sample the exact cosine record, with a random pair of lamp labels.
    z=np.tile([0.,0.,1.],(n,1))
    e=np.cross(y,z)
    e/=np.linalg.norm(e,axis=1)[:,None]
    t=rng.uniform(0,2*np.pi,n)
    r=np.sqrt(rng.random(n))
    M=(np.sqrt(1-r*r)[:,None]*y+(r*np.cos(t))[:,None]*e
       +(r*np.sin(t))[:,None]*np.cross(y,e))
    i=rng.integers(0,3,n)
    j=(i+1)%3
    answer=np.where((M*(axes[i]-axes[j])).sum(1)>0,i,j)
    check("sphere",R,h,W[ind,answer],(1-h)/4)
    for k in range(3):
        v,w=X[[l for l,(_,j) in enumerate(pairs) if j==k]]
        u=v-w
        assert abs(np.linalg.norm(u)-1)<1e-9
        yes=abs(spinor(np.stack([v,w]))@spinor(u[None,:])[0].conj())**2
        assert abs(1-yes[0]+yes[1]-.5)<1e-9

for v in np.r_[np.linspace(.80,1.,101),R]:
    h=max(0,1-R/max(v,1e-10))/2
    delta=v*np.sqrt(3)/6
    one=(max(0,delta*(1-h)-.25)*2*h/B)**2/np.log(2)
    allturns=(max(0,delta-.25)/(2*B))**2/np.log(2)
    put("extra_bits",v,h,one,allturns,delta)
    if v==1:
        print("extra bits",one,allturns,"cap",h,"fixed score",delta*(1-h))
save("extrarecord-data",rows)
print(len(rows),"rows")
