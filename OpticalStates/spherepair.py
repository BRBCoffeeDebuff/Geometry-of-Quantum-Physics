"""A common classical sphere for all pure qubit binary comparisons."""
import numpy as np
from scipy.special import ellipk,ellipe
from scipy.integrate import quad
from common import save

rng=np.random.default_rng(55708)
rows=[]
pi=np.pi


def put(case,a,k,v,y,z="",se="",n=""):
    rows.append(dict(case=case,angle=a,k=k,value=v,reference=y,other=z,se=se,n=n))


def positive(x):
    return max(0.,np.cos(x))


def integrate(fun,lo,hi,pts=None):
    return quad(fun,lo,hi,points=pts,epsabs=1e-11,epsrel=1e-11,limit=200)[0]


def hinge(a,k):
    # Positive eigenvalue of the weighted matrix, using a real amplitude pair.
    x=np.array([np.cos(a/2),np.sin(a/2)])
    m=np.outer(x,x)-np.diag([k,0.])
    return np.maximum(np.linalg.eigvalsh(m),0).sum()


def root(a):
    c=np.cos(a/2)
    if a==0:
        return 1.
    return ellipe(c*c)-(1-c*c)*ellipk(c*c)


def weighted(a):
    s=np.sin(a/2)
    if s==0:
        return 1.
    # Integral of both hinge directions, k=1/r^2, rationalized at the tail.
    return 1-integrate(lambda r:2*s*s/(np.hypot(1-r*r,2*r*s)+1-r*r),0.,1.)


def check(a,k):
    # Direct classical positive-part quadrature without using optimal direction.
    b=np.arctan2(np.sin(a),np.cos(a)-k)
    pts=[x for x in [a-pi/2,pi/2,b-pi/2] if -pi/2<x<3*pi/2]
    v=integrate(lambda u:.5*max(0.,positive(u-a)-k*positive(u)),
                -pi/2,3*pi/2,pts)
    z=(1-k+np.hypot(np.cos(a)-k,np.sin(a)))/2
    assert max(abs(v-hinge(a,k)),abs(v-z))<1e-8
    put("decision",a,k,v,hinge(a,k),z)


for a in [0.,1e-4,.17,pi/3,pi/2,2*pi/3,2.8,pi-1e-4,pi]:
    for k in [0.,.01,.2,.8,1.,2.,8.,100.]:
        check(a,k)
    # Cluster evaluation near the two square-root endpoints.
    def angular(z):
        L=(pi-a)/2
        u=a/2+L*np.sin(z)
        return .5*np.sqrt(positive(u-a)*positive(u))*L*np.cos(z)
    v=integrate(angular,-pi/2,pi/2)
    assert max(abs(root(a)-v),abs(weighted(a)-v))<1e-8
    put("affinity",a,0,v,root(a),weighted(a))
    print(a,v)
for a in np.linspace(0,pi,241):
    put("curve",a,0,root(a),np.cos(a/2),np.cos(a/2)**2)
for s in np.geomspace(.25,1e-5,85):
    a=2*np.arcsin(s)
    put("small",a,s,(1-root(a))/s**2,.5*np.log(4/s)+.25,
        (1-np.cos(a/2))/s**2)

# Exact draws of directions with positive cosine density via uniform disk projection.
n=150000
for a in [.15,pi/3,pi/2,2.2]:
    for k in [.2,1.,5.]:
        D=np.array([np.sin(a),0.,np.cos(a)-k])
        D/=np.linalg.norm(D)
        for center in (0.,a):
            target=(1+D@np.array([np.sin(center),0.,np.cos(center)]))/2
            for mode in ("cosine","uniform"):
                u=rng.random(n)
                z=np.sqrt(u) if mode=="cosine" else u
                x=np.sqrt(1-z*z)*np.cos(rng.uniform(0,2*pi,n))
                proj=(x*np.cos(center)+z*np.sin(center))*D[0]+(z*np.cos(center)-x*np.sin(center))*D[2]
                v=(proj>0).mean()
                se=np.sqrt(target*(1-target)/n)
                if mode=="cosine":
                    assert abs(v-target)<=6*se+5/n
                put(mode,a,k,v,target,center,se,n)
assert max(abs(r["value"]-r["reference"]) for r in rows if r["case"]=="uniform")>.1
save("spherepair-data",rows)
print(len(rows),"rows")
