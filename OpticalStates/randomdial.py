"""Check random-duration null tests against fresh sequential measurements."""
from itertools import product,permutations
import numpy as np
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
from common import save

perm=list(permutations(range(3)))
bits=np.array(list(product([0,1],repeat=3)))
W=(-1.)**(bits@bits.T)/8
psi=np.ones(3)/np.sqrt(3)
I=np.eye(3)
P=np.array([np.outer(u,u) for u in I])


def close(a,b):
    assert np.max(abs(np.array(a)-b))<1e-8,(a,b)


def phi(x):
    return np.sinc(x)*np.exp(1j*np.pi*x)


def normavg(freq,vec):
    # Exact integral of a squared trigonometric sum with real frequencies.
    x=np.array(freq)
    G=np.array(vec)@np.array(vec).conj().T
    return (phi(x[:,None]-x[None,:])*G).sum().real


def moments(A,u):
    freq=[0.,1.]
    vec=[-2*u,-u]
    v=[]
    pair=np.zeros((3,3))
    for i,H in enumerate(A):
        x,Q=np.linalg.eigh(H)
        c=(Q*(Q.conj().T@u)).T
        freq.extend(x)
        vec.extend(c)
        v.append((phi(x-1)-phi(x)+1-phi(-1))@c/2)
        for j,J in enumerate(A):
            if j==i:
                continue
            y,R=np.linalg.eigh(J)
            for lam,a in zip(y,R.T):
                g=c@a.conj()
                d=normavg([*x,0],np.append(g,-sum(g))[:,None])
                pair[i,j]+=(2-2*phi(lam).real)*d/16
    return normavg(freq,vec)/36,pair,np.array(v)


def grid(A,u,n,clock=False):
    if clock:
        t=np.arange(n)*2*np.pi/n
        w=np.ones(n)/n
    else:
        t,w=leggauss(n)
        t,w=np.pi*(t+1),w/2
    F=np.array([[expm(1j*s*H)-I for s in t] for H in A])
    y=F@u
    null=y.sum(axis=0)-np.expm1(1j*t[:,None])*u
    pair=np.zeros((3,3))
    for i,j in permutations(range(3),2):
        amp=F[j]@y[i].T
        pair[i,j]=w@(abs(amp)**2).sum(axis=1)@w/16
    return w@(abs(null)**2).sum(axis=1)/36,pair


def readout(U,u,seq):
    states=[]
    for b in bits:
        s=u
        for j in seq:
            if b[j]:
                s=U[j]@s
        states.append(s)
    pr=(abs(W@states)**2).sum(axis=1)
    close(sum(pr),1.)
    for p,b in zip(pr,bits):
        s=u
        for j in seq:
            s=(s+(-1)**b[j]*(U[j]@s))/2
        close(p,np.linalg.norm(s)**2)
    return sum(pr[bits.sum(axis=1)!=1])


def trial(label,x,A,u=psi):
    z,m,v=moments(A,u)
    z=max(0.,z)
    M=max(0.,m.sum()/6)
    for n in [24,64]:
        a,b=grid(A,u,n)
        if n==24:
            err=max(abs(a-z),abs(b-m).max())
        else:
            fine=max(abs(a-z),abs(b-m).max())
            close(a,z)
            close(b,m)
    six,_=grid(A,u,6,True)
    U=[expm(1j*np.pi*H) for H in A]
    q=max(readout(U,u,seq) for seq in perm)
    cap=(36*np.sqrt(z)+42*np.sqrt(M))**2
    assert q<=cap+1e-8
    tau=np.array([np.pi/6,.431,5.935])
    target=np.exp(1j*tau)@v
    dist=0
    for seq in perm:
        s=u
        for i in seq:
            s=expm(1j*tau[i]*A[i])@s
        dist=max(dist,np.linalg.norm(s-target))
    assert dist<=6*(1/np.sqrt(2)+3*np.sqrt(6))*np.sqrt(z)+24*np.sqrt(6)*np.sqrt(M)+1e-8
    ret=abs(np.vdot(u,expm(1j*tau[0]*A[0])@u))**2
    if label in ["ideal","integer"]:
        close([M,q],0.)
        if label=="integer":
            close(z,1/18)
            close(six,0.)
            close(ret,(5+4*np.cos(x*np.pi/6))/9)
        else:
            close([z,dist],0.)
    return dict(case=label,value=x,dark=z,pairs=M,dial=six,wrong=q,cap=cap,
                saved_error=dist,return_one=ret,coarse=err,fine=fine)


def bump(width):
    # This arm drive changes rate with the requested duration.
    def f(y):
        return np.pi*np.exp(1-1/(1-y*y))
    rates=[]
    for n in [96,192]:
        y,w=leggauss(n)
        rates.append(width*w@(2-2*np.cos(f(y)))/(72*np.pi))
    close(*rates)
    q=readout([expm(1j*(np.pi+f(0))*H) for H in P],psi,perm[0])
    close(q,1.)
    assert 36**2*rates[-1]<q
    return dict(case="drift",value=width,dark=rates[-1],pairs=0,dial="",wrong=q,
                cap=36**2*rates[-1],saved_error="",return_one="",
                coarse=abs(rates[0]-rates[1]),fine="")


def main():
    data=[trial("ideal",1,P),trial("integer",7,7*P),trial("integer",13,13*P)]
    for x in np.geomspace(.0001,.1,12):
        data.append(trial("fractional",x,(1+x)*P))
    rng=np.random.default_rng(55517)
    for j in range(4):
        Q=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        A=Q@P@Q.conj().T
        data.append(trial("ideal",j+2,A,Q@psi))
        for x in np.geomspace(.0005,.4,9):
            data.append(trial("interaction",x,(1-x)*P+x*A))
    data.extend(bump(h) for h in np.geomspace(.00001,.01,7))
    save("randomdial-data",data)
    print(len(data),data[1],data[-1])
    print(max(r["coarse"] for r in data),max(r["fine"] for r in data if r["fine"]!=""))


if __name__=="__main__":
    main()
