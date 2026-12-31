"""Check the four-direction lemma and the discarded gradient shortcut."""
import numpy as np
import itertools
from scipy.optimize import minimize
from common import save
pairs=list(itertools.combinations(range(4),2))
rng=np.random.default_rng(55713)
norm=lambda v:np.linalg.norm(v,axis=-1)
def cg(a,z):
    g=np.zeros_like(z)
    cs=[]
    value=0.
    for i,j in pairs:
        k,l=sorted(set(range(4))-{i,j})
        h=z[:,i]-z[:,j]
        r=np.cross(h,z[:,k]-z[:,i])
        t=np.cross(h,z[:,l]-z[:,i])
        angle=np.arctan2(norm(np.cross(r,t)),(r*t).sum(-1))/np.pi
        B=np.maximum(0,a[:,i]+a[:,j]-.5)
        C=np.minimum(np.minimum(a[:,i],a[:,j]),.5-np.maximum(a[:,k],a[:,l]))
        c=B*(1-angle)+C*angle
        cs.append(c)
        v=c[:,None]*h/norm(h)[:,None]
        g[:,i]+=v
        g[:,j]-=v
        value+=c*norm(h)
    return value,g,np.stack(cs,axis=1)
def make(x):
    n=len(x)
    u=np.zeros((n,4,3))
    u[:,1,0]=1
    u[:,2,:2]=x[:,0:2]
    u[:,3]=x[:,2:5]
    y=x[:,5:]
    w=np.column_stack([y,1-y.sum(1)])
    return w,u

rows=[]
alpha=np.sqrt(3)/2
def put(case,n,val,ref,other="",se="",x="",y="",z="",tag=""):
    rows.append(dict(case=case,n=n,value=val,reference=ref,other=other,se=se,x=x,y=y,z=z,tag=tag))


# Check the fixed-weight gradient experiment, including a false shortcut.
n=120000
Z=rng.normal(size=(n,4,3))
A=rng.dirichlet([1]*4,n)
A=A[A.max(1)<.5]
Z=Z[:len(A)]
C,G,_=cg(A,Z)
ratios=norm(G)/A
for i,j in enumerate(np.argsort(ratios.max(1))[:5]):
    put("forces",len(A),ratios[j].max(),alpha,ratios[j].min(),tag=j)
    step=rng.normal(size=(1,4,3))
    expected=(G[j]*step[0]).sum()
    for h in [1e-3,1e-4,1e-5]:
        got=(cg(A[[j]],Z[[j]]+h*step)[0][0]-cg(A[[j]],Z[[j]]-h*step)[0][0])/(2*h)
        put("derivative",i,got,expected,h)
    assert abs(got-expected)<1e-6
print("lowest sampled max",ratios.max(1).min(),"individual",ratios.min())
for j,a in enumerate([[1,.25,1.,.1,.2,.25,.25,.25],[.5,.866,.5,.28,.8,.25,.25,.25],
                      [.5,.866,.9,0.,.14,.33,.33,.33]]):
    def f(v):
        w,z=make(v[None,:])
        if w.min()<=0 or w.max()>.5:
            return 1.1
        return (norm(cg(w,z)[1])/w).max()
    ans=minimize(f,a,method="Nelder-Mead",options={"maxiter":1200})
    put("local",j,ans.fun,alpha,int(ans.success))


def triangle(x,i):
    a=x[i]
    others=np.delete(x,i,0)
    v=others[0]-a*(others[0]@a)
    v/=norm(v)
    return (others@np.stack([v,np.cross(a,v)]).T)/(1-others@a)[:,None]


def sectors(w):
    # Each pair contributes two pieces of the positive half of the circle.
    lengths=[]
    for i,j in [(0,1),(1,2),(2,0)]:
        e=w[j]-w[i]
        f=-w[i]@e/(e@e)
        assert 0<f<1
        h=norm(w[i]+f*e)
        assert 0<h<1/np.sqrt(3)
        for k in (i,j):
            A=np.arcsin(np.clip(h/norm(w[k]),0,1))
            lengths.append((A,h))
    assert abs(sum(a for a,h in lengths)-np.pi)<1e-7
    g=0.
    for a,h in lengths:
        b=np.hypot(1,h/np.sin(a))
        g+=np.arctan2(b*np.sin(a),np.cos(a))/b
    return g/np.pi


def fork(t):
    # Two nearby tips separate in height while every pair stays strictly under 120 degrees.
    v=np.sqrt(1-t*t)
    c=.5*(1+t*t/4)
    w=np.sqrt(1-c*c)
    return np.array([[v,0.,t],[v,0.,-t],[-c,w,0.],[-c,-w,0.]])


def values(x):
    return (4*x*cg(np.full((1,4),.25),x[None,:,:])[1][0]).sum(1)


def draws(x,label):
    n=200000
    u=rng.normal(size=(n,3))
    u/=norm(u)[:,None]
    t=u@x.T
    signs=np.where(t>=np.partition(t,2,axis=1)[:,2:3],1.,-1.)
    y=2*t*signs
    exact=values(x)
    for i,ref in enumerate(exact):
        se=y[:,i].std(ddof=1)/np.sqrt(n)
        val=y[:,i].mean()
        assert abs(val-ref)<6*se+5/n
        put("draw",n,val,ref,i,se,tag=label)


def check(x,tag):
    a=np.linalg.solve(np.vstack([x.T,np.ones(4)]),[0,0,0,1])
    assert min(a)>0 and (x@x.T).min()>-.5
    vals=values(x)
    assert min(vals)>alpha
    for i in range(4):
        w=triangle(x,i)
        u=sectors(w)
        assert abs(u-vals[i])<1e-7
        put("balanced",tag,u,vals[i],i,"",*x[i],a[i])


for i,t in enumerate(np.geomspace(.002,.84,71)):
    x=fork(t)
    check(x,i)
    v=values(x)
    put("limit",i,v[0],v[2],t)
    if i in [0,39,70]:
        draws(x,i)
    if i==61:
        for k,p in enumerate(triangle(x,2)):
            put("diagram",k,p[0],p[1])

# Independently select unstructured examples using positive balance.
b=rng.normal(size=(180000,3,3))
b=np.concatenate([b,-b.sum(1)[:,None,:]],axis=1)
x=b/norm(b)[:,:,None]
x=x[(x@x.transpose(0,2,1)).min((1,2))>-.5]
assert len(x)>50
for i,u in enumerate(x[:80]):
    check(u,100+i)
    if i<3:
        draws(u,100+i)
print("balanced cases",len(x))
# Remove first the angle cap and then positive balance.
z=rng.normal(size=(1500,3,3))
z=np.concatenate([z,-z.sum(1)[:,None,:]],axis=1)
z/=norm(z)[:,:,None]
y=rng.normal(size=(1500,4,3))
y[:,:,2]=abs(y[:,:,2])+2
y/=norm(y)[:,:,None]
y=y[(y@y.transpose(0,2,1)).min((1,2))>-.5]
for k,arr in enumerate([z,y]):
    v,g,_=cg(np.full((len(arr),4),.25),arr)
    idx=(4*g*arr).sum(2).min(1).argmin()
    h=arr[idx]
    assert values(h).min()<alpha-.02
    print("broken",k,values(h).min(),(h@h.T).min())
    for i,u in enumerate(h):
        put("broken",k,values(h)[i],alpha,i,"",*u)
    draws(h,300+k)
save("fourforces-data",rows)
print(len(rows),"rows")
