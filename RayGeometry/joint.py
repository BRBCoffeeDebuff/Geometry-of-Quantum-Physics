"""Compare all color occupations with two totals. No postselection."""
from math import comb,exp,factorial,sqrt,log,ceil
from functools import lru_cache
import numpy as np
from scipy.special import roots_jacobi,roots_genlaguerre
from scipy.stats import poisson
from common import save


@lru_cache(None)
def fraction(n,k):
    if n==0:
        return np.array([0.]),np.array([1.])
    x=[0.,1.]
    p=[2.**(-n)]*2
    for j in range(1,n):
        # Sum over all possible assignments of j signal photons.
        a,w=roots_jacobi(k,2*(n-j)-1,2*j-1)
        x.extend((a+1)/2)
        p.extend(w/w.sum()*comb(n,j)*2.**(-n))
    assert abs(sum(p)-1)<1e-11
    return np.array(x),np.array(p)


def integrated(n,k,t):
    x,p=fraction(n,k)
    # Two independent energy fractions. The Gamma total is integrated exactly.
    K=(1+.5j*t*(x[:,None]-x))**(-2*n)
    return float(p@K.real@p)


def explicit(n,k,t,l):
    # Independent real integration over total energy and the polynomial
    # mixture density via unweighted Gauss-Legendre, without the paired kernel.
    if n==0:
        return 1.
    s,q=roots_genlaguerre(l,2*n-1)
    s=s/2
    q=q/q.sum()
    x,p=np.polynomial.legendre.leggauss(k)
    x=(x+1)/2
    p=p/2
    density=np.zeros(k)
    for j in range(1,n):
        density+=comb(n,j)*(2*n-1)*comb(2*n-2,2*j-1)*x**(2*j-1)*(1-x)**(2*n-2*j-1)
    m=(1+np.exp(-1j*t*s)+np.exp(-1j*t*np.outer(s,x))@(density*p))/2**n
    return float(q@abs(m)**2)


def pair(t,k):
    # Directly remove the constant part of the bright two-photon amplitude.
    a,p=roots_genlaguerre(k,3)
    a=a/2
    p=p/p.sum()
    x,w=np.polynomial.legendre.leggauss(k)
    x=(x+1)/2
    w=w*3*x*(1-x)
    L=(1+np.exp(-1j*t*np.outer(a,x)))/2
    v=L*L[:,::-1]
    dark=np.sum(abs(v-(v@w)[:,None])**2*w,axis=1)
    # One explicit orthogonal direction with fixed spectral shape.
    u=((2*x-1)**2-.2)*sqrt(175/8)
    assert abs(w@u)<1e-10 and abs(w@(u*u)-1)<1e-10
    proj=abs(v@(w*u))**2
    return float(p@dark),float(p@proj)


def divided(t,k):
    # An unread binary flag for how unequally the two photons split the total.
    a,p=roots_genlaguerre(k,3)
    a=a/2
    p=p/p.sum()
    x,w=np.polynomial.legendre.leggauss(k)
    # Symmetric amplitudes. Integrate the lower half and double its probability.
    out=0.
    for left in (0.,.25):
        u=left+(x+1)/8
        r=w*1.5*u*(1-u)
        z=(1+np.exp(-1j*t*np.outer(a,u)))*(1+np.exp(-1j*t*np.outer(a,1-u)))/4
        rem=z-((z@r)/sum(r))[:,None]
        out+=float(p@(abs(rem)**2@r))
    return out


def calc(t,cut=16,k=20,l=72,full=False):
    c=(1+.5j*t)**(-2)
    classical=1-c.real
    copy=exp(-classical)
    number=exp(2*(abs((1+c)/2)**2-1))
    sectors=[]
    joint=0.
    check=0.
    for n in range(cut+1):
        p=exp(-2)*2**n/factorial(n)
        passive=((1+c.real)/2)**n
        j=integrated(n,k,t)
        ind=explicit(n,48,t,l)
        if full:
            assert abs(j-ind)<1e-7 and j<=passive+1e-9
        joint+=p*j
        check+=p*ind
        sectors.append(dict(t=t,n=n,weight=p,passive=passive,joint=j,other=ind,
                            gain=p*(passive-j),sum_joint=joint,tail=poisson.sf(n,2)))
    if full:
        gain,one=pair(t,80)
        w=sectors[2]["weight"]
        assert abs(w*gain-sectors[2]["gain"])<1e-9
        assert number-1e-9<=joint<=copy+1e-9
        partial=divided(t,80)
        assert -1e-12<=partial<=gain+1e-12
        return dict(t=t,pair_flag=copy-w*partial,ideal=exp(-2*classical),number=number,joint=joint,other=check,
                    pair_only=copy-w*gain,one_mode=copy-w*one,copy=copy,
                    action=classical,energy=1-((1+.5j*t)**(-3)).real,
                    improvement=copy-joint),sectors
    return dict(t=t,cut=cut,k=k,l=l,joint=joint,other=check,
                diff=abs(joint-check),tail=poisson.sf(cut,2))


def main():
    rows=[]
    sectors=[]
    grid=[]
    for t in (0.,.5,1.,2.):
        d,n=calc(t,full=True)
        rows.append(d)
        sectors.extend(n)
        for k in (2,4,8,12,20,32):
            grid.append(calc(t,k=k))
        for l in (4,8,12,24,48,96):
            grid.append(calc(t,l=l))
        for cut in (3,6,9,12,15,18):
            grid.append(calc(t,cut=cut))
    save("joint-data",rows)
    save("joint-sector",sectors)
    save("joint-grid",grid)
    d=rows[2]
    a=d["copy"]
    b=d["joint"]
    # A scheduled bypass is an exact mixture and models missing coherent tests.
    vis=[]
    for v in (0.,.1,.25,.5,.75,.9,1.):
        for delta in (0.,1e-6,1e-5,1e-4,.001):
            vis.append(dict(active=v,max_miss=delta,mixed=v*b+(1-v)*a,
                    passive_floor=max(0.,sqrt(a)-sqrt(delta))**2,
                    joint_floor=max(0.,sqrt(b)-sqrt(delta))**2))
    save("joint-loss",vis)
    m=(a-b)/2-.0005
    decision=dict(bias=.0005,cut=(a+b)/2,margin=m,
                  n=ceil(log(100)/(2*m*m)) if m>0 else -1,
                  miss_bound_closes_at=(sqrt(a)-sqrt(b))**2)
    save("joint-test",[decision])


if __name__=="__main__":
    main()
