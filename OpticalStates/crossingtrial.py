"""50Q. Four input states and visible Pauli signs only."""
from itertools import product
from math import pi,ceil,log,log1p
import numpy as np
from scipy.stats import binom
from scipy.optimize import brentq
from common import save
from phaseprice import I,Z,X,kron
from oneslot import H,matrix

N=500000
BUDGET=.0005
ANGLES=[0.,pi,pi/2,-pi/2]
NAMES=["+Z","-Z","+X","-X"]
V=[[1,0,0,6],[0,1,-1,0],[1,3,3,-13],[1,-3,-3,-13]]
MEAS=dict(I=I,X=X,Z=Z)


def build():
    coeff=[];ops=[];const=0.
    for i,w in enumerate(V):
        v=np.asarray(w)
        B=np.outer(v,v)/abs(v@H@v)
        assert abs(np.trace(B@H)-(-1 if i<2 else 1))<1.e-10
        ops.append(B)
        const+=np.trace(B)/4
        for j,k in product(MEAS,repeat=2):
            if j+k=="II":
                continue
            c=np.trace(B@kron(MEAS[j],MEAS[k])).real/4
            if abs(c)>1.e-14:
                coeff.append((i,j,k,c))
    return ops,coeff,const,sum(abs(a[-1]) for a in coeff)


def main():
    ops,coeff,c,L=build()
    def measured(states):
        return c+sum(w*np.trace(kron(MEAS[a],MEAS[b])@states[i]).real for i,a,b,w in coeff)
    alt=[matrix(t)/4 for t in ANGLES]
    W=measured(alt)
    p0=(1-c/L)/2
    p=p0+W/(2*L)
    assert W<0 and 0<p<p0-BUDGET
    save("crossingtrial-draw",[dict(input=NAMES[i],first=a,second=b,coefficient=w,
                                     weight=abs(w)/L,mark_sign=int(np.sign(w))) for i,a,b,w in coeff])
    rng=np.random.default_rng(5017)
    errors=[]
    for j in range(128):
        V0=np.linalg.qr(rng.normal(size=(12,2))+1j*rng.normal(size=(12,2)))[0]
        states=[]
        for t in ANGLES:
            tau=(I+np.cos(t)*Z+np.sin(t)*X)/2
            states.append(np.trace((V0@tau@V0.conj().T).reshape(3,4,3,4),axis1=0,axis2=2))
        val=sum(np.trace(B@r).real for B,r in zip(ops,states))
        err=abs(val-measured(states))
        assert val>=-1.e-9 and err<1.e-9
        errors.append(err)
    floor=p0-BUDGET
    cut=int(binom.ppf(.04,N,floor))-1
    assert binom.cdf(cut,N,floor)<=.04<binom.cdf(cut+1,N,floor)
    power=binom.cdf(cut,N,p)
    miss=brentq(lambda x:binom.cdf(cut,N,p+x*(1-p))-.9,0,.1) if power>=.9 else 0.
    size=N
    while binom.cdf(int(binom.ppf(.04,size,floor))-1,size,p)<.9:
        size+=50000
    trials=ceil(log(.01/8)/log1p(-np.sin(.00015)**2))
    save("crossingtrial-data",[dict(constant=c,L=L,witness=W,null=p0,floor=floor,alternative=p,
                                     launches=N,critical=cut,level=binom.cdf(cut,N,floor),power=power,
                                     maxmiss=miss,adequate=size,calibration=trials,error=max(errors))])
    rows=[]
    for m in np.linspace(0,.012,121):
        q=p+(1-p)*m
        rows.append(dict(miss=m,rate=q,power=binom.cdf(cut,N,q)))
    save("crossingtrial-power",rows)
    print(c,L,W,p0,p,cut,power,miss,size,trials)


if __name__=="__main__":
    main()
