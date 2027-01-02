"""Average disk energies on great circles of a real unit sphere."""
from itertools import product
import numpy as np
from scipy.special import eval_gegenbauer
from scipy.stats import betabinom
from common import save

bits=np.array(list(product([0,1],repeat=3)))
W=(-1.)**(bits@bits.T)/8
rng=np.random.default_rng(55520)


def close(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def energy(d,l):
    a=(d-2)/2
    j=np.arange(l+1)
    pm=betabinom.pmf(j,l,a,a)
    k=abs(2*j-l)
    cost=k@pm
    port=np.where(k==1,0,np.where(k==0,.375,.25))@pm
    for n in [2*l+7,4*l+15]:
        t=2*np.pi*np.arange(n)/n
        corr=eval_gegenbauer(l,a,np.cos(t))/eval_gegenbauer(l,a,1)
        f=np.fft.fft(corr,norm="forward")
        h=abs(np.rint(np.fft.fftfreq(n)*n))
        close(cost,f@h)
        close(port,f@np.where(h==1,0,np.where(h==0,.375,.25)))
        close(f[(2*j-l)%n],pm)
    if l==2:
        close(cost,d/(d-1))
    if l==3:
        close(port,(d+2)/(16*(d-1)))
    if l>=2:
        assert cost>=1+1/(d-1)-1e-8
        assert port>=(d+2)/(16*(d-1))-1e-8
    return cost,port


def marker(d,l):
    # Test real vector responses on independent full histories.
    x=rng.normal(size=d)
    x/=np.linalg.norm(x)
    arms=np.arange(d)%3
    states=x*(-1.)**bits[:,arms]
    if l==2:
        states=(np.einsum("bi,bj->bij",states,states)-np.eye(d)/d).reshape(8,-1)
        states*=np.sqrt(d/(d-1))
    close(np.linalg.norm(states,axis=1),1.)
    out=W@states
    p=(out**2).sum(axis=1)
    close(sum(p),1.)
    if l==1:
        close(p[[4,2,1]],np.bincount(arms,weights=x*x))
    q=p[bits.sum(axis=1)!=1].sum()
    close(q,l-1)
    return q


def direct(d):
    xy=np.linalg.qr(rng.normal(size=(d,2)))[0]
    t=2*np.pi*np.arange(16)/16
    X=np.stack([np.cos(t),np.sin(t)],axis=1)@xy.T
    F=(np.einsum("bi,bj->bij",X,X)-np.eye(d)/d).reshape(len(t),-1)*np.sqrt(d/(d-1))
    A=np.fft.fft(F,norm="forward",axis=0)
    close((abs(A)**2).sum(axis=1)@abs(np.fft.fftfreq(len(t))*len(t)),d/(d-1))
    r=F+F[(-np.arange(len(t)))%len(t)]-2*np.cos(t)[:,None]*F[0]
    close((r*r).sum(axis=1).mean()/16,energy(d,2)[1])


def main():
    rows=[]
    for d in [3,4,5,6,8,12,16,32,64,128,256]:
        direct(d)
        for l in range(25):
            c,z=energy(d,l)
            q=marker(d,l) if l in [1,2] else ""
            rows.append(dict(dimension=d,degree=l,cost=c,dark=z,wrong=q,
                             cost_gap=1/(d-1),dark_gap=(d+2)/(16*(d-1))))
    # The same real isometry permits two incompatible phase identifications.
    J=np.kron(np.eye(2),np.array([[0.,-1.],[1.,0.]]))
    K=J.copy()
    K[2:,2:]*=-1
    x=np.array([1.,0.,1.,0.])/np.sqrt(2)
    def ray(A):
        return np.outer(x,x)+np.outer(A@x,A@x)
    close([np.linalg.norm(ray(A)@J@x)**2 for A in [J,K]],[1.,0.])
    save("realcircles-data",rows)
    print(len(rows),rows[-23],rows[-22])


if __name__=="__main__":
    main()
