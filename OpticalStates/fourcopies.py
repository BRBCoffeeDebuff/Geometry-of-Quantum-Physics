"""45A. One input, five paths, one monitored output, all masks."""
from math import acos,pi,cos,exp
import numpy as np
from itertools import product
from common import save

alpha=acos(.25)
amps=np.sqrt(np.array([2.,1.,1.,1.,1.])/6)
masks=((np.arange(32)[:,None]>>np.arange(5))&1)
groups=[]
for parts in product(range(4),repeat=5):
    if not all(k in parts for k in [1,2,3]):
        continue
    t=[sum(1<<i for i,j in enumerate(parts) if j==k) for k in (1,2,3)]
    if t[0]<t[1]<t[2]:
        groups.append(t)
A=np.zeros((len(groups),32))
for row,(a,b,c) in zip(A,groups):
    row[[a+b+c,a,b,c]]=1
    row[[a+b,a+c,b+c,0]]=-1


def probe(theta,k,angle=alpha,common=0.):
    # Full real orthogonal splitter and inverse. Blocked paths feed dumps.
    v=np.eye(5)[0]-amps
    U=np.eye(5)-2*np.outer(v,v)/(v@v)
    assert max(abs(U[:,0]-amps))<1e-12
    phases=theta[:,None]*[0,1,1,1,1]+angle*np.array([0,1,1,-1,-1])+common
    field=U[:,0]*np.exp(1j*k*phases)
    state=(field[:,None,:]*masks)@U.T
    allpower=abs(state)**2
    collected=masks@(amps**2)
    assert np.max(abs(allpower.sum(axis=-1)-collected))<1e-10
    p=allpower[:,:,0]
    post=p.copy()
    post[:,1:]/=collected[1:]
    return p,post


def tests():
    rows=[]
    for n in (64,257,1031):
        x=np.arange(n)*2*pi/n
        for k in (1,3,5,7):
            p,q=probe(x,k)
            base,_=probe(x,k,0)
            shifted,_=probe(x,k,common=.794)
            rate=.002+.998*.8*p
            block=np.max(abs(rate@A.T))
            change=np.max(abs(shifted-p))
            assert max(change,block)<1e-8
            pair=p[:,31]-p[:,30]-p[:,1]+p[:,0]
            ref=base[:,3]-base[:,2]-base[:,1]+base[:,0]
            factor=4*cos(k*alpha)-1
            assert np.max(abs(pair-ref-factor*np.cos(k*x)/9))<1e-8
            bins=2*abs(np.fft.rfft(base[:,3]))/n
            assert 1+np.argmax(bins[1:])==k
            rows.append(dict(n=n,k=k,groups=len(A),block=block,
                     post_block=np.max(abs(q@A.T)),common=change,
                     direct=base[0,3],four=p[0,31],observed=rate[0,31],
                     harmonic=1+np.argmax(bins[1:]),peak=bins[k],residual=max(abs(pair-ref))))
            if n==1031 and k in (1,3):
                save("fourcopies-masks"+str(k),[dict(mask=format(i,"05b"),p=p[0,i],
                     other=1-p[0,i],loss=1-masks[i]@(amps**2),observed=rate[0,i]) for i in range(32)])
    save("fourcopies-check",rows)
    x=np.linspace(-pi,pi,721)
    series={}
    for k in (1,3):
        series[k]=[probe(x,k,0.)[0][:,3],probe(x,k)[0][:,31]]
    save("fourcopies-data",[dict(angle=t,one=series[1][0][i],four=series[1][1][i],
            triple=series[3][0][i],copies=series[3][1][i]) for i,t in enumerate(x)])
    rows=[]
    for R in (5,10,100,1000,10000,100000,1000000):
        k=np.arange(2,R+1)
        err=abs(4*np.cos(k*alpha)-1)
        i=np.argmin(err)
        rows.append(dict(limit=R,k=k[i],multiplier=err[i],pair_error=err[i]/9,
                         rms=1/9,rational5=abs(2*cos(5*pi/3)-1)))
    save("fourcopies-alias",rows)
    p=.002+.998*.8/4
    q=.002+.998*.8/64
    gap=(p-q)/2-.01
    save("fourcopies-test",[dict(n=n,p=p,q=q,decision=(p+q)/2,
                                  gap=gap,risk=exp(-2*n*gap**2)) for n in (250,400,500,1000)])


if __name__=="__main__":
    tests()
