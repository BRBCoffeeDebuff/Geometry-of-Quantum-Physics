"""Ordered pair trials with a reference and independent three-step controls."""
from itertools import permutations,product
import numpy as np
from scipy.linalg import expm
from common import save

bits=np.array(list(product([0,1],repeat=3)))
W=(-1.)**(bits@bits.T)/np.sqrt(8)
dirs=np.array(list(permutations(range(3))))
eye=np.eye(3)
v=np.ones(3)/np.sqrt(3)
angle=np.pi/3
basis=np.array([np.outer(u,u) for u in eye])


def close(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def records(U,psi,order):
    I=np.eye(len(psi))
    V=[a@a@a for a in U]
    amp=[]
    # The target is a sequence of elementary gates, not simultaneous control.
    for b in bits:
        s=psi
        for j in order:
            if b[j]:
                for _ in range(3):
                    s=U[j]@s
        amp.append(s)
    out=W@np.array(amp)/np.sqrt(8)
    probs=(abs(out)**2).sum(axis=1)
    for b,p in zip(bits,probs):
        s=psi
        for j in order:
            s=.5*(I+(-1)**b[j]*V[j])@s
        close(p,np.linalg.norm(s)**2)
    close(sum(probs),1.)
    return sum(probs[bits.sum(axis=1)!=1])


def trial(name,t,U,psi):
    I=np.eye(len(psi))
    null=np.linalg.norm((sum(U)+sum(U).conj().T-5*I)@psi/11)**2
    C=np.array([2*I-g-g.conj().T for g in U])
    z=np.linalg.norm(psi-sum(C)@psi)
    close(null,(z/11)**2)
    pair=np.zeros((2,3,3))
    E=np.zeros((3,3))
    for i,j in permutations(range(3),2):
        for sign,V in enumerate([U[i],U[i].conj().T]):
            s=(I-U[j])@(I-V)@psi/4
            pair[sign,i,j]=np.linalg.norm(s)**2
            y=psi-V@psi-U[j]@psi+U[j]@V@psi
            close(s,y/4)
        E[j,i]=np.linalg.norm((I-U[j])@C[i]@psi)
    counts=[records(U,psi,order) for order in dirs]
    average=pair.sum()/12
    bound=(152*np.sqrt(null)+189*np.sqrt(average))**2
    for order,q in zip(dirs,counts):
        cap=z
        for k,j in enumerate(order):
            u=np.linalg.norm((I-U[j])@(I-C[j])@psi)
            cap+=3*u/np.sqrt(2)+3*sum(E[j,i] for i in order[:k])
        assert np.sqrt(q)<=cap+1e-8 and cap<=np.sqrt(bound)+1e-8
    if name=="imaginary":
        close(pair[0],0.)
        close(null,0.)
        if t>.1:
            assert max(counts)>.01 and pair[1].max()>1e-5
    if name=="one_order":
        close(np.triu(pair),0.)
        close(null,0.)
        assert max(counts)>.1
    if name=="ideal":
        close([null,average,max(counts)],0.)
    return dict(case=name,parameter=t,dark=null,ordered=average,forward=pair[0].sum()/6,
                reversed=pair[1].sum()/6,ascending=np.triu(pair).sum()/6,
                minimum=min(counts),maximum=max(counts),first_order=counts[0],
                bound=bound,comm=max(np.linalg.norm(U[i]@U[j]-U[j]@U[i]) for i in range(3) for j in range(i)))


def hidden(t):
    # Three real planes in complex space. Their transverse vectors have
    # purely imaginary overlaps, with vanishing row sums off the diagonal.
    T=np.roll(eye,1,axis=1)
    G=eye+1j*t*(T-T.T)
    d,Q=np.linalg.eigh(G)
    assert min(d)>0.
    g=(Q*np.sqrt(d))@Q.conj().T
    e=np.eye(6)[:,:3]
    h=np.vstack([np.zeros((3,3)),g])
    close(h.conj().T@h,G)
    psi=(.5*e+np.sqrt(.75)*h)@v
    close(np.vdot(psi,psi),1.)
    U=[]
    for a,b in zip(e.T,h.T):
        D=np.outer(b,a.conj())-np.outer(a,b.conj())
        U.append(expm(angle*D))
    return np.array(U),psi


def main():
    U0=eye+(np.exp(1j*angle)-1)*basis
    data=[trial("ideal",0,U0,v)]
    d=np.array([0,1,-1])/np.sqrt(2)
    A=basis.copy()
    A[0]+=np.outer(d,d)
    data.append(trial("one_order",0,eye+(np.exp(1j*angle)-1)*A,v))
    for t in np.linspace(0,.57,39):
        data.append(trial("imaginary",t,*hidden(t)))
    rng=np.random.default_rng(55516)
    V=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
    for t in np.geomspace(.00001,1,31):
        A=(1-t)*basis+t*(V@basis@V.conj().T)
        data.append(trial("tilt",t,np.array([expm(1j*angle*b) for b in A]),v))
    for j in range(10):
        Q=np.linalg.qr(rng.normal(size=(6,6))+1j*rng.normal(size=(6,6)))[0]
        U,psi=hidden(0.)
        data.append(trial("ideal",j+1,Q@U@Q.conj().T,Q@psi))
    save("steporder-data",data)
    print(len(data),data[1],data[40])


if __name__=="__main__":
    main()
