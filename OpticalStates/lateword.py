"""Count or unwrite, then send a late three-phase word. No bound drives the propagation."""
from itertools import product, permutations
import numpy as np
from common import save

alpha=2*np.pi/3
words=list(product(range(3),repeat=2))


def close(a,b):
    assert np.max(np.abs(np.asarray(a)-b))<1e-8,(a,b)


def symbols(h,b):
    return (b+h*np.arange(3)+1)%3-1


def coherent(strength):
    # One path basis and three qubit registers. The meter is never measured
    # on return runs. Decode only after the controlled rotations are reversed.
    raw=np.ones((3,8))/np.sqrt(24)
    bits=np.array(list(product([0,1],repeat=3)))
    mark=np.exp(1j*np.pi*bits.T)
    written=raw*mark
    hadamard=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    hhh=np.kron(np.kron(hadamard,hadamard),hadamard)
    flags=np.sum(abs(written@hhh)**2,axis=0)
    close(flags,np.where(bits.sum(axis=1)==1,1/3,0))
    unwrite=written*np.exp(-1j*np.pi*strength*bits.T)
    fourier=np.exp(-1j*alpha*np.outer(np.arange(3),np.arange(3)))/np.sqrt(3)
    correct=[]
    for h,b in words:
        wave=np.exp(1j*alpha*symbols(h,b))[:,None]*unwrite
        out=fourier@wave
        q=(abs(out)**2).sum(axis=1)
        rho=wave@wave.conj().T
        close(q,np.diag(fourier@rho@fourier.conj().T))
        close(q.sum(),1.)
        correct.append(q[h])
    close(correct,(1+2*np.sin(np.pi*strength/2)**2)/3)
    return np.mean(correct)


def decode(psi,energy):
    # Columns correspond to h,b. Pretty good measurement on the three
    # offset-averaged states, including spectators.
    Y=np.stack([psi*np.exp(1j*alpha*(energy@symbols(h,b))) for h,b in words],axis=1)
    R=np.array([u@u.conj().T/3 for u in np.split(Y,3,axis=1)])
    avg=R.mean(axis=0)
    ev,V=np.linalg.eigh(avg)
    take=ev>1.e-12
    H=(V[:,take]/np.sqrt(ev[take]))@V[:,take].conj().T
    extra=(np.eye(len(psi))-V[:,take]@V[:,take].conj().T)/3
    score=sum(np.trace((H@r@H/3+extra)@r).real for r in R)/3
    # Independent upper bound on every possible measurement.
    ceiling=1/3+sum(np.maximum(np.linalg.eigvalsh(r-avg),0).sum() for r in R)/3
    assert score<=ceiling+1.e-8 and score<=1+1.e-8 and score>=1/3-1.e-8
    return score,min(1.,ceiling)


def certify(case,tag,x,p,B,H,V,pair):
    amount=min(2/3,np.sqrt(max(0.,2*B-1+2*(p+np.sqrt(6*p*(1-p))))))
    assert 1-max(x)<=amount+1.e-8
    width=1/3+2*alpha*V*amount/3
    mean=1/3+np.sqrt(4*.725*alpha*H*amount/3)
    assert pair[0]<=min(width,mean)+1.e-8
    return dict(case=case,parameter=tag,large=max(x),error=p,price=B,tag_cost=H,
                radius=V,receiver=pair[0],trace_ceiling=pair[1],width_bound=min(1.,width),
                mean_bound=min(1.,mean),turnback="")


def split(d):
    x=np.array([(1+2*d)/3,(1-d)/3,(1-d)/3])
    # Same calibrated 55J meter at all sites. At d >= .5 first orders suffice.
    k=np.arange(-1,2)
    B=1/(1-np.cos(np.pi*d))
    w=np.array([B/2,1-B,B/2]).clip(min=0)
    A=np.sqrt(w)*np.exp(1j*np.pi*x[:,None]*k)
    p=abs(A@A[0].conj())**2
    close(p,[1,0,0])
    rest=A*np.exp(-1j*np.pi*x[:,None]*k)
    psi=np.kron(np.kron(*rest[:2]),rest[2])
    order=np.array(list(product(k,repeat=3)))
    pair=decode(psi,order*x)
    if d==1:
        close(pair,[1/3,1/3])
    return certify("split",d,x,0.,B,B,1.,pair)


def entangled(seed):
    rng=np.random.default_rng(seed)
    bits=np.array(list(product([0,1],repeat=4)))
    psi=rng.normal(size=16)+1j*rng.normal(size=16)
    psi/=np.linalg.norm(psi)
    x=rng.dirichlet([1.,1.,.3])
    U=[np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
       for j in range(4)]
    p=0.
    pair=np.zeros(2)
    for assign in permutations(range(4)):
        a,b,c,_=assign
        e=bits[:,[a,b,c]]*x
        turn=np.exp(1j*np.pi*e.sum(axis=1))
        marked=psi*turn
        read=np.eye(1)
        for l in range(4):
            read=np.kron(read,U[l] if l in assign[:3] else np.eye(2))
        p+=sum(abs((read@marked)[bits[:,[a,b,c]].sum(axis=1)!=1])**2)/24
        pair+=np.array(decode(marked*turn.conj(),e))/24
    B=abs(psi)**2@bits.mean(axis=1)
    return certify("shared",seed,x,p,B,B,.5,pair)


def main():
    data=[split(d) for d in np.linspace(.5,1.,51)]
    data.extend(entangled(k) for k in range(55510,55518))
    for n in [10,100,1000]:
        # Two small arms have independent three-level reference tags, with
        # sensitivity chosen before the run. No assignment-dependent wiring.
        d=1-3/n
        x=np.array([1-2/n,1/n,1/n])
        B=1/(1-np.cos(np.pi*d))
        e=n*x*np.array(list(product(range(-1,2),repeat=3)))
        pair=decode(np.ones(27)/np.sqrt(27),e)
        close(pair[0],1.)
        data.append(certify("fast",n,x,0.,B,2*n/3,n,pair))
    for r in np.linspace(0,1,21):
        v=dict.fromkeys(data[0],"")
        v.update(case="coherent",parameter=r,error=0.,price=.5,turnback=coherent(r))
        data.append(v)
    # The same number on each switch alone does not specify a word.
    for j in range(3):
        hist=np.zeros((3,3))
        for h,b in words:
            hist[h,symbols(h,b)[j]]+=1
        close(hist,np.ones((3,3)))
    # One accessible trit and a leaked offset can suffice away from slot zero.
    close([(symbols(h,b)[1]-b)%3 for h,b in words],[h for h,b in words])
    save("lateword-data",data)
    print(len(data),data[-23],data[48])


if __name__=="__main__":
    main()
