"""One-sided matched-pulse measurements with an independent number reference."""
from math import exp,sqrt,pi,log,ceil,factorial
import numpy as np
from scipy.stats import poisson
from common import save

C=.48-.64j


def dist(name,R,k):
    if name=="sine":
        f=np.sin(pi*(np.arange(2*R+1)+1)/(2*R+2))
        return f*f/np.sum(f*f)
    if name=="uniform":
        return np.ones(2*R+1)/(2*R+1)
    if name=="rare":
        a=np.zeros(32*R+1)
        a[0]=31/32
        a[-1]+=1/32
        return a
    assert name=="coherent"
    return poisson.pmf(np.arange(k+1),R)


def sector(c,r,k):
    j=np.arange(k+1)
    p=poisson.pmf(j,1.)
    a=np.convolve(r,p*c**j)
    w=np.convolve(r,p)
    live=w>0.
    ans=sum(abs(a[live])**2/w[live])
    # The retained subnormalized vectors have identical sector norms.
    return ans


def fock(c,r,k):
    # Occupations in x, its orthogonal companion and the reference.
    beta=sqrt(max(0.,1-abs(c)**2))
    cols={}
    for l,v in enumerate(r):
        for i in range(k+1):
            for j in range(k+1-i):
                t=l+i+j
                w=sqrt(v*exp(-1)/(factorial(i)*factorial(j)))
                cols.setdefault(t,[]).append((w*int(j==0),w*c**i*beta**j))
    score=0.
    for vecs in cols.values():
        ref,alt=np.array(vecs).T
        if np.linalg.norm(ref)>0:
            score+=abs(np.vdot(ref/np.linalg.norm(ref),alt))**2
    return score


def ideal(c):
    return exp(-2*(1-c.real))


def coherent(c,R):
    return ideal(c)*exp(abs(1-c)**2/(1+R))


def lower(c,R):
    q=(R+1)/(R+2)
    return ideal(c)*exp(-(1-q)**2)*abs(np.expm1((1-q)*(1-c)))**2*q**R


def splitter(c,R):
    # Transformation performed for both temporal modes.
    s=sqrt(R)
    B=np.array([[1.,s],[s,-1.]])/sqrt(1+R)
    pair=np.array([[c,sqrt(max(0.,1-abs(c)**2))],[s,0.]])
    y=B@pair
    assert abs(np.linalg.norm(y)**2-(1+R))<1e-9
    return exp(-np.linalg.norm(y[1])**2)


def network():
    rows=[]
    for c in (C,1.,0.,-1.):
        for R in (0.,1.,4.,20.,48.):
            r=sqrt(R)
            # First mode parallel to the reference pulse, second transverse, third auxiliary.
            U=np.array([[1.,0.,r],[r,0.,-1.],[0.,sqrt(1+R),0.]])/sqrt(1+R)
            assert np.allclose(U.T@U,np.eye(3))
            for same,z in ((1,1.),(0,c)):
                modes=U@np.array([z,sqrt(max(0.,1-abs(z)**2)),r])
                q=np.linalg.norm(modes[1:])**2
                assert abs(exp(-q)-coherent(z,R))<1e-10
                for eta,d in ((1.,0.),(.99,.001),(.95,.001)):
                    rows.append(dict(c=c,R=R,same=same,eta=eta,dark=d,intensity=q,
                                acceptance=(1-d)*exp(-eta*q)))
    save("reference-network",rows)


def study():
    rows=[]
    for c in (C,1.,0.,-1.):
        for R in (0,1,2,3,4,5,6,7,8,9,10,12,16,18,19,20,21,22,24,32,47,48,49,50,64,128,256,512,1024):
            for name in ("coherent","sine","uniform","rare"):
                k=ceil(R+14*sqrt(R+1)+40)
                r=dist(name,R,k)
                assert abs(r@np.arange(len(r))-R)<1e-8
                p=sector(c,r,32)
                q=splitter(c,R)
                assert abs(q-exp(-2*(1-c.real)*R/(1+R)))<1e-10
                if name=="coherent":
                    assert abs(p-coherent(c,R))<1e-9
                loss=p-ideal(c)
                if name=="sine":
                    assert loss<=pi*pi/(1+R)**2+1e-9
                assert loss>=lower(c,R)-1e-9
                rows.append(dict(c=c,R=R,reference=name,match=p,ideal=ideal(c),extra=loss,
                            coherent_split=q,dephased=exp(abs(c)**2-1),floor=lower(c,R),
                            sine_cap=pi*pi/(1+R)**2,scaled=(1+R)**2*loss))
    save("reference-data",rows)


def refine():
    rows=[]
    for c in (C,1.,0.,-1.):
        for name in ("coherent","sine"):
            for k,m in [(3,32),(6,32),(10,32),(14,32),(20,32),(20,4),(20,8),(20,12),
                        (20,16),(20,24),(20,36)]:
                r=dist(name,4,m)
                a=sector(c,r,k)
                b=fock(c,r,k)
                missing=poisson.sf(k,1.)+(poisson.sf(m,4.) if name=="coherent" else 0.)
                assert abs(a-b)<1e-11
                ref=coherent(c,4) if name=="coherent" else sector(c,r,44)
                assert abs(a-ref)<=3*missing+1e-10
                rows.append(dict(c=c,reference=name,signal=k,cut=m,sector=a,vector=b,
                         delta=abs(a-b),difference=abs(a-ref),missing=missing))
            assert abs(b-ref)<1e-8
    save("reference-cutoff",rows)


def design():
    p,q=splitter(C,4),coherent(C,4)
    margin=(p-q)/2-.005
    assert margin>0
    n=ceil(log(100)/(2*margin**2))
    save("reference-test",[dict(simple=p,optimized=q,cut=(p+q)/2,bias=.005,n=n,
             risk=exp(-2*n*margin**2))])
    rows=[]
    for R in (0,1,4,8,16,32,48,49,50,64):
        f=coherent(C,R)
        # False-rejection allowance making the lower bound reach ideal.
        d=(sqrt(f)-sqrt(ideal(C)))**2
        rows.append(dict(R=R,perfect=f,allowance=d,n_zero_fail=ceil(log(.01)/log(1-d)),
                         simple=splitter(C,R)))
    save("reference-slack",rows)


if __name__=="__main__":
    study()
    network()
    refine()
    design()
