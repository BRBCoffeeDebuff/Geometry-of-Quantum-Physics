"""When can a noisy copy of the angle reproduce all six pair frequencies?"""
from itertools import combinations
from math import pi
import numpy as np
from scipy.special import roots_legendre
from scipy.stats import norm
from common import save

rng=np.random.default_rng(55804)
V=np.sqrt(3)/2
lam0=np.sinc(1/3)
rows=[]
pairs=list(combinations(range(4),2))
n=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
U=np.array([[np.sqrt((1+z)/2),(x-1j*y)/np.sqrt(2*(1+z))] for x,y,z in n])/np.sqrt(2)
phase=np.vdot(U[1],U[0])
phase/=abs(phase)


def target(x):
    A=U.copy()
    c,s=np.cos(x/2),np.sin(x/2)
    A[0]=c*U[0]+phase*s*U[1]
    A[1]=c*U[1]-phase.conjugate()*s*U[0]
    return np.array([abs(np.linalg.det(A[[i,j]]))**2 for i,j in pairs])


def programs(x,kind,A):
    y=np.sin(x)
    if kind=='box':
        orb=np.sin(x[:,None]+np.arange(3)[None,:]*2*pi/3)
        offset=1-A*lam0
        p=(offset+A*(y-orb.min(1)))/6
        q=(offset+A*(orb.max(1)-y))/6
    else:
        s=A*y
        if kind=='third':
            s+=A*np.sin(3*x)/6
        if kind=='clip':
            s=np.clip(s,-1,1)
        p,q=(1+s)/6,(1-s)/6
    r=.5-p-q
    return np.stack([r,p,p,q,q,r],axis=1)


def convolve(x,kind,A,law,e,sig,N):
    z,b=roots_legendre(N)
    result=np.zeros(6)
    if law=='zero':
        return programs(np.array([x]),kind,A)[0]
    # Integrate a box on the phase circle or an unwrapped normal to 11 sigmas.
    for length,weight in ([(pi/3,1-e),(pi,e)] if law=='box' else [(22*sig,1.)]):
        lo,hi=x-length,x+length
        knots=pi/6+np.arange(-120,121)*pi/3
        if kind=='clip' and A>1:
            knots=np.sort(np.r_[knots,(np.arange(-50,51)*pi)[:,None].repeat(2,axis=1).ravel()+
                               np.tile([np.arcsin(1/A),-np.arcsin(1/A)],101)])
        knots=np.r_[lo,knots[(knots>lo)&(knots<hi)],hi]
        width=np.diff(knots)[:,None]/2
        grid=(knots[1:]+knots[:-1])[:,None]/2+width*z
        W=b*width
        if law=='normal':
            W=W*norm.pdf((grid-x)/(2*sig))/(2*sig)
        else:
            W/=2*length
        result+=weight*(W.ravel()@programs(grid.ravel(),kind,A))
    return result


design=[('zero',0.,'ordinary'), ('normal',.20,'plain'),('normal',.35,'plain'),
        ('normal',.75,'ordinary')]
for e in [0.,.05,.11,1-V,.15]:
    for method in ['plain','box','third','ordinary']:
        design.append(('box',e,method))
for m in ['plain','clip','third','ordinary']:
    design.append(('matched',.05,m))
angles=np.r_[np.arange(12)*2*pi/12,rng.uniform(-pi,pi,8)]
for label,value,kind in design:
    e=0.
    sig=0.
    if label=='zero':
        lam=1.
    elif label=='normal':
        sig=value
        lam=np.exp(-2*sig*sig)
    else:
        e=value
        lam=lam0*(1-e)
        sig=np.sqrt(-np.log(lam)/2)
    A=V if kind=='ordinary' else V/lam
    grid=np.arange(3600)*2*pi/3600
    law='normal' if label=='matched' else label
    F=programs(grid,kind,A)
    assert np.max(abs(F.sum(1)-1))<1e-12
    legal=F.min()>=-1e-12
    for k,x in enumerate(angles):
        goal=target(x)
        b=convolve(x,kind,A,law,e,sig,12)
        p=convolve(x,kind,A,law,e,sig,24)
        err=np.max(abs(p-goal))
        refinement=np.max(abs(p-b))
        if kind=='ordinary':
            assert np.max(abs(p-(1/6+lam*(goal-1/6))))<1e-8
        if kind in ['box','plain'] or (kind=='third' and law=='box'):
            assert err<1e-8
        assert refinement<1e-8
        rows.append(dict(law=label,parameter=value,reader=kind,index=k,x=x,attenuation=lam,
                         sigma=sig if law=='normal' else '',minimum=F.min(),physical=int(legal),
                         target=goal[1],achieved=p[1],max_error=err,quadrature=refinement))
# Edge and near-silence checks independent of the angular decoder.
from scipy.integrate import quad
edges=[]
for h in np.geomspace(.0001,.5,21):
    for alpha in [0,1,2]:
        y=quad(lambda s:(alpha+1)*s**alpha,0,h)[0]
        assert abs(y-h**(alpha+1))<1e-12
        edges.append(dict(model='edge',parameter=alpha,shift=h,rate=y,reference=h**(alpha+1)))
    for baseline in [1e-5,.01]:
        observed=quad(lambda x:norm.pdf(x-h),norm.isf(baseline),np.inf,epsabs=1e-12)[0]
        goal=norm.cdf(norm.ppf(baseline)+h)
        assert abs(observed-goal)<1e-10
        edges.append(dict(model='normal',parameter=baseline,shift=h,rate=observed,reference=goal))
save('noisyangle-edge',edges)
save('noisyangle-data',rows)
for name in ['box','matched']:
    for kind in ['box','third','plain','clip','ordinary']:
        v=[r for r in rows if r["law"]==name and r["parameter"]==.05 and r["reader"]==kind]
        if v:
            print(name,kind,v[0]['minimum'],max(r['max_error'] for r in v))
print(len(rows),max(r["quadrature"] for r in rows))
