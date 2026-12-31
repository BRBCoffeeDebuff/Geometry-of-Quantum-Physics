"""Arbitrary common diagonal response. Integer block certificates and a separate mixer."""
from math import comb,sqrt
import numpy as np
from splitbit import sector
from common import save

rng=np.random.default_rng(55609)
data=[]
L=256


def close(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def validate(k):
    # 5 * 2**k times the homogeneous matrix in variables (a, b/sqrt(k)).
    P=[(0,0,0)]
    for j in range(1,k+1):
        w=(4 if j==1 else 5)*comb(k,j)
        t=k-2*j
        a,b,c=P[-1]
        P.append((a+w*(1-L),b-w*(1+L)*t,c+w*(1-L)*t*t))
    # f1 is fixed. Extra settings are one interval in [2,k], possibly empty.
    h=2*2**k
    m=0
    det=None
    top=-1e15
    for j in range(1,k+1):
        for z in range(j,k+1):
            a,b,c=[x+y-w for x,y,w in zip(P[1],P[z],P[j])]
            f,g=h-a,k*h-c
            d=f*g-b*b
            assert f>=0 and g>=0 and d>=0,(k,j,z,f,g,d)
            m+=1
            det=d if det is None else min(d,det)
            val=((a+c/k)+np.hypot(a-c/k,2*b/sqrt(k)))/(10*2**k)
            top=max(top,val)
    data.append(dict(case="integer",k=k,eta=.8,bright="",dark="",fidelity="",
                     value=top,extra=str(det),trials=m))


def mixer(k,a,b,response):
    # The two amplitudes refer to signal k and bypass occupied, respectively:
    # columns are |k,0> and |k-1,1>.
    prob=abs(sector(k)[:,:2]@np.array([a,b]))**2
    close(sum(prob),1.)
    bright=prob@response[::-1]
    dark=prob@response
    j=np.arange(k+1)
    w=np.array([comb(k,int(i))/2**k for i in j])
    close(prob,w*abs(a+b*(k-2*j)/sqrt(k))**2)
    return bright,dark


def main():
    for k in range(2,100):
        validate(k)
    for k in [2,3,4,5,6,7,11,27,55,99,100,135]:
        x=(k-2)/sqrt(k)
        f=np.zeros(k+1)
        f[1]=.8
        B,D=mixer(k,-x/np.hypot(x,1),1/np.hypot(x,1),f)
        close([B,D],[.8*4*k/2**k*x*x/(1+x*x),0.])
        data.append(dict(case="dark_zero",k=k,eta=.8,bright=B,dark=D,fidelity=0,
                         value=B/.8,extra="",trials=""))
        for i in range(8):
            eta=rng.uniform(.8,1)
            a,b=rng.normal(size=2)+1j*rng.normal(size=2)
            s=np.hypot(abs(a),abs(b))
            f=rng.integers(2,size=k+1).astype(float)
            f[0],f[1]=0.,eta
            B,D=mixer(k,a/s,b/s,f)
            assert B-L*D<=eta/2+1e-8
            data.append(dict(case="binary_response",k=k,eta=eta,bright=B,dark=D,
                             fidelity=0,value=(B-L*D)/eta,extra="",trials=""))
    # The k=4 blind detector example is a complete Choi probe. Mix it
    # classically with ideal transfer, retaining all outcomes.
    for t in np.linspace(0,1,21):
        f=np.array([0,.8,0.,0.,0.])
        B,D=mixer(4,-1/sqrt(2),1/sqrt(2),f)
        u,v=mixer(1,1/sqrt(2),1/sqrt(2),f[:2])
        a,b=t*u+(1-t)*B,t*v+(1-t)*D
        close(2*(a-L*b)/.8-1,t)
        data.append(dict(case="sharp",k=4,eta=.8,bright=a,dark=b,fidelity=t,
                         value=2*(a-L*b)/.8-1,extra="",trials=""))
    # Mismatched devices. Bright clicks on two or more photons, dark only on one.
    # Equal arms are not enforced on the sector alone. Use equal incoherent
    # mixtures of |k,0> and |k-1,1> from a dephased physical channel.
    for k in [5,10,20,40,80,120]:
        g=np.ones(k+1)
        g[0],g[1]=0.,.8
        f=np.zeros_like(g)
        f[1]=.8
        B,D=np.mean([(mixer(k,a,b,g)[0],mixer(k,a,b,f)[1]) for a,b in [(1,0),(0,1)]],axis=0)
        data.append(dict(case="mismatch",k=k,eta=.8,bright=B,dark=D,fidelity=0.,
                         value=2*(B-L*D)/.8-1,extra="",trials=""))
    assert data[-1]["value"]>1
    # Numerical check of the elementary lattice bound at and near its maxima.
    for h in range(1,101):
        n=h*h
        v=h*comb(n,(n-h)//2)/2**n
        assert v<=.5
        data.append(dict(case="walk",k=n,eta="",bright="",dark="",fidelity="",
                         value=v,extra=h,trials=""))
    save("freeclick-data",data)
    print(len(data),sum(r["trials"] or 0 for r in data),data[2],data[-101])


if __name__=="__main__":
    main()
