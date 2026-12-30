"""49K. A single shared law on a sequence of shrinking four-setting tests."""
from math import sqrt,pi,cos,sin,log10
import numpy as np
from darkturn import law,attain
from phaseprice import out,maps
from twodials import quantum
from common import save

H=3/16
LAM=.8
B=(1+sqrt(.5))/(1-sqrt(.5))/(1-LAM)


def simulate(n):
    h=.1*2.**(-np.arange(n))
    p=9*h*h+(1-sum(9*h*h))/n
    assert abs(sum(p)-1)<1.e-12 and np.all(p>0)
    K=np.array([law(s,0.)[0] for s in h])
    x,z,y,t=np.array([np.r_[attain(v,H)[0],attain(v,H)[1]] for v in K]).T/p**.25
    assert np.all(y==0) and max(x)<1
    # Each scale has a shared instruction. Only the associated step turns it on.
    A=np.tile(x[:,None],(1,n+1))
    Y=np.zeros_like(A)
    A[np.arange(n),np.arange(n)+1]=z
    Y[np.arange(n),np.arange(n)+1]=t
    cap=max(np.max(abs(A[:,1:]-A[:,:1])/np.sqrt(h)),np.max(Y[:,1:]/np.sqrt(h)))
    assert np.min(A)>=0 and np.max(Y)<=1
    joint=(A*A*p[:,None]).T@(Y*Y)
    output=H*(joint+joint.T)/2
    assert output[0,0]==0
    err=max(np.max(abs(np.diag(output)[1:]/K[:,1,1]-1)),
            np.max(abs(output[0,1:]/K[:,0,1]-1)))
    assert err<1.e-8
    deficit=LAM*(K[:,0,1]+K[:,1,0])-K[:,1,1]
    lower=(sum(deficit/h**2)/(H*B))**.25
    one=max((np.sqrt(2*K[:,0,1])-np.sqrt(K[:,1,1]))**.5/(H**.25*np.sqrt(h)))
    assert max(lower,one)<=cap+1.e-10
    rows=dict(n=n,last=h[-1],one=one,multiple=lower,attained=cap,relative=err,
              log10_first=log10(1/K[-1,1,1]),entropy=1-sum(p*np.log2(p)))
    return rows,output,h,p


def main():
    rows=[];checks=[]
    R=out(maps()["pair"],0.)
    for n in [1,2,4,8,16,32,64,128,256]:
        row,outcome,h,p=simulate(n)
        rows.append(row)
        for i in range(min(4,n)):
            for j in range(min(4,n)):
                q=quantum(R,[pi/3+h[i],-pi/3-h[j],0])[-1]
                a=outcome[i+1,j+1]
                assert abs(a-q)<1.e-13 if i==j else abs(a-q)>1.e-8
                if n==4:
                    checks.append(dict(i=i,j=j,a=h[i],b=-h[j],shared=a,channel=q,error=a-q))
    save("manyturns-data",rows)
    save("manyturns-check",checks)
    rng=np.random.default_rng(4911)
    control=[]
    for n in [2,4,8,16,64]:
        h=.1*2.**(-np.arange(n))
        peak=-1.
        for _ in range(500):
            p=rng.dirichlet(np.ones(14))
            size=rng.uniform(.03,1.25)
            base=10**rng.uniform(-6,-.1,14)[:,None]
            d=size*np.sqrt(h)
            x=np.minimum(1,np.maximum(0,base+d*rng.uniform(-1,1,(14,n))))
            y=d*rng.uniform(0,1,(14,n))
            assert np.max(abs(x-base)/d)<=1+1.e-6
            # Nonzero base on only one side, randomly oriented. The sum is symmetric.
            deficit=p@((LAM*base*base-x*x)*y*y)
            val=sum(np.maximum(deficit,0)/(d**4))/B
            peak=max(peak,val)
        assert peak<=1+1.e-9
        control.append(dict(n=n,fraction=peak))
    save("manyturns-random",control)
    mass=[]
    for j in range(256):
        s=.1*2.**(-j)
        # An infinite law with a finite entropy. Sum 1/((j+1)(j+2)) telescopes.
        prob=9*s*s+.88/((j+1)*(j+2))
        v=law(s,0.)[0]
        X,Y,_,_=attain(v,H)
        a,b=X/prob**.25
        c,d=Y/prob**.25
        assert max(a,b,c,d)<1 and c==0
        assert abs(H*prob*a*a*d*d/2/v[0,1]-1)<1.e-9
        assert abs(H*prob*b*b*d*d/v[1,1]-1)<1.e-9
        mass.append(dict(j=j,h=s,weight=prob,x=a,z=b,t=d,cost=d/sqrt(s)))
    save("manyturns-list",mass)

if __name__=="__main__":
    main()
