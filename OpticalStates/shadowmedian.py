"""Projected weighted median versus the spatial median for four qubit labels."""
import itertools
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
from common import save

rng=np.random.default_rng(55712)
pi=np.pi
target=np.sqrt(3)/2
pairs=list(itertools.combinations(range(4),2))
rows=[]


def put(case,n,v,w,u="",y="",se="",a="",b="",c="",d=""):
    rows.append(dict(case=case,n=n,value=v,reference=w,extra=u,other=y,se=se,a=a,b=b,c=c,d=d))


def norm(z):
    return np.linalg.norm(z,axis=-1)


def width(a,z):
    # Batch of weights and four vectors. All a_i <= .5, nondegenerate faces.
    ans=0.
    for i,j in pairs:
        k,l=sorted(set(range(4))-{i,j})
        h=z[:,j]-z[:,i]
        r=np.cross(h,z[:,k]-z[:,i])
        t=np.cross(h,z[:,l]-z[:,i])
        angle=np.arctan2(norm(np.cross(r,t)),(r*t).sum(-1))/pi
        B=np.maximum(0,a[:,i]+a[:,j]-.5)
        C=np.minimum(np.minimum(a[:,i],a[:,j]),.5-np.maximum(a[:,k],a[:,l]))
        ans=ans+norm(h)*(B*(1-angle)+C*angle)
    return ans


def half(a,z,U):
    # Direct weighted medians of all projections.
    t=U@z.T
    idx=np.argsort(t,axis=1)
    val=np.take_along_axis(t,idx,axis=1)
    w=a[idx].cumsum(1)[:,:3]
    return 2*(np.diff(val,axis=1)*np.minimum(w,1-w)).sum(1)


def planar(a,z):
    t=[]
    for i,j in pairs:
        p=z[i]-z[j]
        phi=np.arctan2(p[1],p[0])+pi/2
        t.extend([phi%(2*pi),(phi+pi)%(2*pi)])
    def f(x):
        return pi/4*half(a,z,np.array([[np.cos(x),np.sin(x),0.]]))[0]
    return quad(f,0,2*pi,points=t,epsabs=1e-10,epsrel=1e-11)[0]/(2*pi)


def area(z):
    # 2 E max_i |u . (z_0+z_i-z_j-z_k)| via triangular faces of a cross-polytope.
    V=2*(z[0]+z[1:])-z.sum(0)
    normals=np.linalg.inv(V)
    total=0.
    for i,j in itertools.combinations(range(3),2):
        k=3-i-j
        for u in (-1,1):
            for w in (-1,1):
                d=norm(u*V[i]-w*V[j])
                q=u*normals[:,i]+w*normals[:,j]
                a,b=q+normals[:,k],q-normals[:,k]
                total+=d*np.arctan2(norm(np.cross(a,b)),a@b)
    return total/(4*pi)


def chamber(a,z):
    order=np.argsort(-a)
    a=a[order]
    z=z[order]
    r=min(.5-a[0],a[3])
    b=a-r
    val=r*area(z)
    if a[0]+a[3]>=.5:
        return val+sum(b[i]*norm(z[0]-z[i]) for i in [1,2,3])
    return val+sum((.5*b.sum()-b[3-i-j])*norm(z[i]-z[j])
                   for i,j in itertools.combinations(range(3),2))


def randomtest(name,a,z,value,ref):
    n=200000
    u=rng.normal(size=(n,3))
    val=half(a,z,u/norm(u)[:,None])
    se=val.std(ddof=1)/np.sqrt(n)
    assert abs(val.mean()-value)<6*se+1e-12
    put(name,n,value,ref,val.mean(),val.std(ddof=1),se,*a)


def examples():
    t=np.arange(3)*2*pi/3
    Z=np.c_[np.cos(t),np.sin(t),np.zeros(3)]
    for name,a,z,ref in [
            ("trine",[1/3]*3+[0.],np.vstack([Z,[0.,0.,0.]]),target),
            ("line",[.25]*4,np.array([[-1.,0.,0.],[1.,0.,0.],[-1.,0.,0.],[1.,0.,0.]]),1.),
            ("heavy",[.7,.1,.1,.1],np.vstack([[0.,0.,0.],Z]),.3)]:
        a=np.array(a)
        val=planar(a,z)
        assert abs(val-ref)<1e-8
        randomtest(name,a,z,val,ref)
    z=np.array([p for p in itertools.product([-1.,1.],repeat=3) if np.prod(p)>0])/np.sqrt(3)
    a=np.full(4,.25)
    ref=np.sqrt(6)/pi*np.arccos(1/3)
    val=width(a[None,:],z[None,:,:])[0]
    assert max(abs(val-ref),abs(val-chamber(a,z)))<1e-9
    randomtest("tetra",a,z,val,ref)


def generate(v):
    # Set the geometric median to zero by construction. One vector balances three.
    n=len(v)
    b=np.zeros((n,4,3))
    b[:,0,0]=1.
    b[:,1,:2]=v[:,:2]
    b[:,2]=v[:,2:5]
    b[:,3]=-b[:,:3].sum(1)
    a=norm(b)
    a/=a.sum(1)[:,None]
    rad=np.exp(v[:,5:])
    z=(b/np.maximum(1e-16,norm(b))[:,:,None])*rad[:,:,None]
    z/=(a*rad).sum(1)[:,None,None]
    return a,z


def scan():
    for dims in [2,3]:
        v=rng.uniform(-1.5,1.5,size=(60000,9))
        if dims==2:
            v[:,4]=0.
        a,z=generate(v)
        val=width(a,z)
        print(dims,val.min(),a[val.argmin()])
        for k,d in enumerate(np.quantile(val,[0,.05,.5,.95,1])):
            put("batch"+str(dims),k,d,target)
        for j in np.argsort(val)[:4]:
            if dims==2:
                assert abs(planar(a[j],z[j])-val[j])<1e-8
            else:
                assert abs(chamber(a[j],z[j])-val[j])<1e-8
            randomtest("skew"+str(dims),a[j],z[j],val[j],1.)
        for k,j in enumerate(np.argsort(val)[:5]):
            # Refine without taking an unverified near-singular float as evidence.
            def f(u):
                b,w=generate(u[None,:])
                return width(b,w)[0]
            bounds=[(-3.,3.)]*9
            if dims==2:
                bounds[4]=(0.,0.)
            ans=minimize(f,v[j],method="Powell",bounds=bounds,
                         options={"ftol":1e-9,"xtol":1e-8,"maxiter":40})
            b,w=generate(ans.x[None,:])
            u=planar(b[0],w[0]) if dims==2 else chamber(b[0],w[0])
            print(dims,k,ans.fun,u)
            put("refined"+str(dims),k,ans.fun,u,val[j],int(ans.success),"",*b[0])
            for i,row in enumerate(w[0]):
                put("point"+str(dims),k,i,b[0,i],*row)


examples()
scan()
for q in range(1,100):
    # A symmetric tripod and a variable fourth apex, all at unit distance.
    h=q/100
    r=np.sqrt(1-h*h)
    t=np.arange(3)*2*pi/3
    z=np.vstack([np.c_[r*np.cos(t),r*np.sin(t),np.full(3,-h)],[0.,0.,1.]])
    a=np.array([1/3]*3+[h])/(1+h)
    value=width(a[None,:],z[None,:,:])[0]
    assert abs(value-chamber(a,z))<1e-8
    put("apex",q,value,target,h,a[-1])
save("shadowmedian-data",rows)
print(len(rows),"rows")
