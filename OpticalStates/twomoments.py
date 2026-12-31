"""Two observable averages for the noisy classical-information test."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from common import save

pi=np.pi
rt=np.sqrt(3.)
rng=np.random.default_rng(55717)
n=300000
rows=[]
kstar=(1-4**(-2/3))**(-.5)
angles=2*pi*np.arange(3)/3
marks=np.stack([np.cos(angles),np.sin(angles),np.zeros(3)])


def envelope(k):
    v=3*rt/8-k*rt/(4*pi)
    if k>1:
        t=1/k
        s=np.sqrt(1-t*t)
        v+=3*rt/pi*(k*s**3/3-(np.arccos(t)-s*t)/2)
    return v


def direct(k):
    # Integrate actual maximum of the three scores, without sorted-score formula.
    def azimuth(p):
        proj=np.cos(p-angles)
        def polar(h):
            radius=np.sin(h)
            t=radius*proj
            return np.max(t-k*(t*t-radius**2/2))*radius
        cut=[]
        if k*min(proj)<-1:
            cut=[np.arcsin(-1/(k*min(proj)))]
        return quad(polar,0,pi/2,points=cut,epsabs=1e-12)[0]
    cut=[pi/3-np.arccos(1/k)] if 1<k<2 else []
    return 3/pi*quad(azimuth,0,pi/3,points=cut,epsabs=1e-12,epsrel=1e-11)[0]


def put(case,g,k,value,ref="",se="",count="",extra=""):
    rows.append(dict(case=case,gamma=g,k=k,value=value,reference=ref,se=se,n=count,extra=extra))


def sample(case,g,k,s,ref,width):
    sd=np.std(s,ddof=1)/np.sqrt(len(s))
    assert abs(s.mean()-ref)<6*sd+5*width/len(s)
    put(case,g,k,s.mean(),ref,sd,len(s),width)


def sphere(size):
    x=rng.normal(size=(size,3))
    return x/np.linalg.norm(x,axis=1)[:,None]


def coeff(g):
    a=2*g
    b=brentq(lambda h:(np.hypot(a,h)+h*h/a*np.arcsinh(a/h))/2-1,1e-12,1,xtol=1e-15)
    d=np.hypot(a,b)
    r=a/d
    def f(z):
        return np.hypot(a*z,b)+a*z
    def kernel(t):
        return 2*(r*t/(1-r*r*t*t)+np.arctanh(r*t))
    info=.5*quad(lambda t:f(t)*np.log(f(t)),-1,1,epsabs=1e-13)[0]
    bs=quad(lambda t:kernel(t)*g*t/2,0,1,epsabs=1e-13)[0]
    assert abs(info-(bs+np.log(b)))<1e-8
    h2=quad(lambda t:np.hypot(a*t,b)*(3*t*t-1)/2,0,1,epsabs=1e-13)[0]
    c=3/a
    w=kstar/h2
    width=c+w+c*c/(4*w)
    assert c<2*w
    lo=-c-w/2
    gap=.5-envelope(kstar)
    gain=2*b/d*(gap/width)**2
    put("binary",g,kstar,info,bs,extra=b)
    put("quadrupole",g,kstar,h2,c,extra=w)
    put("bits",g,kstar,gain/np.log(2),info/np.log(2),extra=gain)
    for name,ran,limit in [("binary_design",kernel(1),gain/8),("trine_design",width,gap/8)]:
        # Round upwards with margin. Each one-sided failure allowance is .002.
        need=math.ceil(1.01*np.log(500)/2*(ran/limit)**2)
        put(name,g,kstar,limit,ran,count=need,extra=ran*np.sqrt(np.log(500)/(2*need)))
    t=np.einsum('ij,ij->i',sphere(n),sphere(n))
    yes=rng.random(n)<(1+g*t)/2
    sample("binary_mc",g,kstar,kernel(t)*(yes-.5),bs,kernel(1))
    # In the independently rotated trine frame the uniform input stays uniform.
    x=sphere(n)
    proj=x@marks
    pv=(1+g*proj)/3
    label=(pv.cumsum(1)<rng.random((n,1))).sum(1)
    points=c*proj-w*(proj**2-(1-x[:,2:]**2)/2)
    assert points.min()>=lo-1e-12 and points.max()<=lo+width+1e-12
    sample("trine_mc",g,kstar,points[np.arange(n),label],.5,width)
    # Classical reader reaches the envelope. Generate inputs given the pole
    # by independent rejection sampling, then score them in the reader frame.
    accepted=[]
    while sum(map(len,accepted))<n:
        proposal=sphere(n)
        accepted.append(proposal[rng.random(n)*f(1)<f(proposal[:,2])])
    rel=np.vstack(accepted)[:n]
    u=sphere(n)
    e=np.stack([u[:,1],-u[:,0],np.zeros(n)],axis=1)
    e/=np.linalg.norm(e,axis=1)[:,None]
    x=rel[:,:1]*e+rel[:,1:2]*np.cross(u,e)+rel[:,2:]*u
    z=u@marks
    hit=np.argmax(z-kstar*z*z,axis=1)
    y=(x@marks)[np.arange(n),hit]
    sample("classical_mc",g,kstar,c*y-w*(y*y-(1-x[:,2]**2)/2),envelope(kstar),width)
    print(g,info/np.log(2),gain/np.log(2))


for k in np.linspace(0,2,201):
    put("curve","",k,envelope(k),.5)
for k in [0,1,1.1,1.25,kstar,1.5,2]:
    ref=direct(k)
    assert abs(envelope(k)-ref)<1e-8
    put("integral","",k,ref,envelope(k),extra=abs(envelope(k)-ref))
    u=sphere(n)
    proj=u@marks
    sample("maximum_mc","",k,np.max(proj-k*(proj**2-(1-u[:,2:]**2)/2),axis=1),ref,2+k)
for g in [.9,.1,.5,.99]:
    coeff(g)
save("twomoments-data",rows)
print(len(rows),"rows")
