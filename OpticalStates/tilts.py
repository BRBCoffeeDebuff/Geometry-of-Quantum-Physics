"""45B. Exact Chebyshev square integral, direct optics and trial accounting."""
from fractions import Fraction as F
from math import cos,acos,sqrt,pi,log,ceil
import numpy as np
from scipy.special import roots_legendre
from common import save


def exact(n=63):
    # Integer coefficients of 2*T_k((1+3z)/4) after multiplying by 2**k.
    old=[]
    p=[2]
    rows=[]
    for k in range(n+1):
        q=[2*v if i%2==0 else 0 for i,v in enumerate(p)]
        q[0]-=2**k
        mean=sum(F(v,i+1) for i,v in enumerate(q))/2**k
        rate=sum((F(a*b,i+j+1) for i,a in enumerate(q) if a
                  for j,b in enumerate(q) if b),F(0))/4**k
        if k!=1:
            assert rate>=F(54,35) and abs(mean)>=F(3,5)
        assert (rate==F(54,35))==(k==4)
        rows.append(dict(k=k,mean=str(mean),square=str(rate)))
        if k==0:
            old,p=p,[1,3]
        else:
            old,p=p,[a+3*b-4*c for a,b,c in zip(p+[0],[0]+p,old+[0,0])]
    save("tilts-exact",rows)
    return rows


def spectrum(rows):
    table=[]
    for n in (8,16,32,64,256,1024):
        z,w=roots_legendre(n)
        a=np.arccos(.25+.75*z)
        for k in range(201):
            m=2*np.cos(k*a)+2*np.cos(k*a[::-1])-1
            square=w@(m*m)/2
            mean=w@m/2
            if k<len(rows) and n>k:
                assert abs(square-float(F(rows[k]["square"])))<1e-8
                assert abs(mean-float(F(rows[k]["mean"])))<1e-8
            table.append(dict(k=k,n=n,mean=mean,square=square,
                              fixed=abs(4*cos(k*acos(.25))-1)))
    save("tilts-data",table)


def optics(t,u,k,indices,slot,unequal=False):
    # Beam split, phase shifters, shutters and a balanced return to the incident mode.
    a=np.arccos(u)
    b=np.arccos(.5-u)
    phases=t[:,None]+np.take_along_axis(np.column_stack((a,-a,b,-b)),indices,axis=1)
    w=np.array([2,1,1,1,1],float)/6
    if unequal:
        w[1]+=.03
        w[3]-=.03
    v=np.eye(5)[0]-np.sqrt(w)
    mixer=np.eye(5)-2*np.outer(v,v)/(v@v)
    h=np.tile(mixer[:,0],(len(t),1)).astype(complex)
    h[:,1:]*=np.exp(1j*k*phases)
    single=mixer[:,0][1+slot]**2*np.exp(1j*k*t)
    both=h@mixer[0]
    group=h[:,1:]@mixer[0,1:]
    p=abs(np.column_stack((both,group,single+w[0],single)))**2
    return .002+.998*.80*p


def simulate():
    samples=[]
    tests=[]
    for i,k in enumerate((1,2,3,4,5,7,144,882768,1)):
        rng=np.random.default_rng(45020+i)
        for count in (2048,16384,131072):
            u=rng.uniform(-.5,1,count)
            t=rng.uniform(0,2*pi,count)
            pi4=rng.random((count,4)).argsort(axis=1)
            slot=rng.integers(0,4,count)
            p=optics(t,u,k,pi4,slot,i==8)
            diff=p@[1.,-1.,-1.,1.]
            loss=diff**2
            if i!=8:
                target=.7984/9*np.cos(k*t)*(2*np.cos(k*np.arccos(u))+2*np.cos(k*np.arccos(.5-u))-1)
                assert np.max(abs(diff-target))<1e-8
            samples.append(dict(k=k,unequal=int(i==8),n=count,seed=45020+i,
                                mean=loss.mean(),se=loss.std(ddof=1)/sqrt(count),rms=sqrt(loss.mean())))
            if i in (0,2,7) and count==131072:
                for length in (1,4,8):
                    a,b=rng.binomial(length,p,size=(2,count,4))@[1.,-1.,-1.,1.]/length
                    tests.append(dict(k=k,settings=count,repeats=length,true=loss.mean(),
                                   paired=np.mean(a*b),se=np.std(a*b,ddof=1)/sqrt(count),
                                   reused=np.mean(a*a)))
    save("tilts-check",samples)
    save("tilts-count",tests)


def budget():
    rows=[]
    for length in [1,2,4,6,8,12,16,32,64]:
        size=[]
        for theta,c in ((.01**2,4),(.1**2,4+.1**2)):
            g=(.1**2-.01**2)/2
            v=length**-2+(4+2/length)*theta
            size.append(ceil(2*(v+c*g/3)*log(100)/g**2))
        n=max(size)
        rows.append(dict(repeats=length,null=size[0],alternative=size[1],
                         blocks=n,launches=8*length*n))
    save("tilts-test",rows)


if __name__=="__main__":
    spectrum(exact())
    simulate()
    budget()
