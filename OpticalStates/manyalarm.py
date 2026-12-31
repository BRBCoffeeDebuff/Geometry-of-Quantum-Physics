"""48M. Counting at one delayed output with an unknown common phase."""
import numpy as np
from itertools import permutations
from math import pi,cos,sqrt
from scipy.stats import binom
from common import save


def cube(f,phi):
    m=f.shape[0]
    C=(np.eye(m+1,m)+np.exp(1j*phi)*np.eye(m+1,m,k=-1))/2
    return np.linalg.norm(np.einsum("ia,jb,kc,abc->ijk",C,C,C,f,optimize=True))**2


def three():
    rng=np.random.default_rng(4813)
    rows=[]
    for m in (2,3,5,8):
        for trial in range(4):
            g=rng.normal(size=(m,m,m))+1j*rng.normal(size=(m,m,m))
            f=sum(g.transpose(p) for p in permutations(range(3)))
            f/=np.linalg.norm(f)
            a,b,c=[np.mean([cube(f,p) for p in np.arange(l)*2*pi/l]) for l in (3,4,31)]
            assert abs(b-c)<1.e-8 and b>1/32-1.e-10
            rows.append(dict(M=m,state=trial,three=a,four=b,scan=c))
    save("manyalarm-check",rows)


def packets(k,w,phase=0.):
    # One photon per separated packet. The two outputs of different packets never overlap.
    m=np.arange(w)
    z=np.arange(k)*2*pi/k+phase
    F=np.sqrt(2/(w+1))*np.sin(pi*(m+1)/(w+1))*np.exp(1j*np.outer(z+pi,m))
    a=np.pad(F,((0,0),(0,1)))
    b=np.pad(F,((0,0),(1,0)))
    def alarm(phi):
        return np.prod(np.sum(abs(a+b*np.exp(1j*phi))**2,axis=1)/4)
    p,q,r=[np.mean([alarm(t) for t in np.arange(l)*2*pi/l]) for l in (k,k+1,4*k+1)]
    y=cos(pi/(w+1))/(1+np.sin(pi/(w+1)))
    pred=(1+y**(2*k))/(2*(1+y*y))**k
    assert max(abs(pred-q),abs(q-r))<1.e-8
    return dict(k=k,width=w,count=k*w+k-1,offset=phase,few=p,full=q,dense=r,
                finite=pred,limit=2/4**k,informed=((1-cos(pi/(w+1)))/2)**k)


def trials():
    rows=[]
    for k in range(2,11):
        prob=2*(.9/4)**k
        # Ideal zero-background starts needed for one alarm with .99 probability.
        n=int(np.ceil(np.log(.01)/np.log1p(-prob)))
        rows.append(dict(k=k,ideal=2/4**k,lossy=prob,one_alarm=n,separated=prob>.002))
    save("manyalarm-cost",rows)
    a=.001
    b=2*(.9/4)**3-.001
    for n in range(1,3000):
        t=int(binom.ppf(.99,n,a))+1
        x=binom.sf(t-1,n,a)
        y=binom.cdf(t-1,n,b)
        if max(x,y)<.01:break
    assert max(x,y)<.01
    save("manyalarm-test",[dict(n=n,alarms=t,alpha=x,beta=y,low=a,high=b)])


if __name__=="__main__":
    three()
    trials()
    save("manyalarm-data",[packets(k,w,p) for k in (2,3,4,8) for w in (2,4,8,16,32,64,128,512)
                           for p in (0.,.23)])
