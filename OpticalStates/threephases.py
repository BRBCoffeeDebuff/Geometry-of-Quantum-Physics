"""Three calibration words and an independent ancilla-count experiment."""
from itertools import product
import numpy as np
from scipy.linalg import expm
from common import save

alpha=2*np.pi/3
eye=np.eye(3)
basis=np.array([np.outer(v,v) for v in eye])
F=np.exp(1j*alpha*np.outer(np.arange(3),np.arange(3)))/np.sqrt(3.)
psi=F[:,0]
bits=np.array(list(product([0,1],repeat=3)))
W=(-1.)**(bits@bits.T)/np.sqrt(8)
fresh=np.array([.37,-.81,1.16])


def close(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def evolve(A,t,v):
    H=np.einsum("i,ijk->jk",t,A)
    return expm(1j*H)@v


def flags(A,v):
    # Run coherent joint controls, not sequential kicks.
    Y=np.array([evolve(A,np.pi*b,v) for b in bits])/np.sqrt(8)
    prob=(abs(W@Y)**2).sum(axis=1)
    close(sum(prob),1.)
    # Independently apply spectral phases to the full 24-dimensional vector.
    op=sum(np.kron(np.diag(bits[:,i]),A[i]) for i in range(3))
    eig,Q=np.linalg.eigh(op)
    state=np.kron(np.ones(8)/np.sqrt(8),v)
    output=Q@(np.exp(1j*np.pi*eig)*(Q.conj().T@state))
    close(output,Y.flatten())
    return np.array([sum(prob[bits.sum(axis=1)==i]) for i in range(4)])


def run(case,t,A,v=psi):
    table=np.zeros((3,3))
    for h,b in product(range(3),repeat=2):
        s=(b+h*np.arange(3)+1)%3-1
        out=evolve(A,alpha*s,v)
        obs=abs(F.conj().T@out)**2
        close(sum(obs),1.)
        table[h]+=obs/3
    fail=max(0.,1-np.trace(table)/3)
    defect=sum(np.vdot(v,(a-a@a)@v).real for a in A)
    count=flags(A,v)
    bound=np.sqrt(408*fail)/9
    marker_error=count[0]+count[2]+count[3]
    obs=abs(F.conj().T@evolve(A,fresh,v))**2
    ideal=abs(F.conj().T@(np.exp(1j*fresh)*psi))**2
    deviation=.5*abs(ideal-obs).sum()
    comm=np.linalg.norm(A[0]@A[1]-A[1]@A[0])
    if case in ("negative","extra"):
        close(fail,0.)
        close(marker_error,1.)
    else:
        close(A.sum(axis=0),eye)
        assert np.min(np.linalg.eigvalsh(A))>-1e-9
        assert marker_error-1e-8<=defect<=bound+1e-8
        close(sum(np.linalg.norm((A[i]-A[i-1])@v)**2 for i in range(3)),2-3*defect)
    if case=="smooth":
        close(fail,2/3*(1-((1+2*np.cos(alpha*t))/3)**2))
    if case=="ideal":
        close(deviation,0.)
        close(marker_error,0.)
    return dict(case=case,parameter=t,word_error=fail,commutator=comm,
                defect=defect,bound=bound,flag_error=marker_error,
                zero=count[0],one=count[1],two=count[2],three=count[3],
                fresh_TV=deviation,bright=obs[0])


def continuous(n):
    # Multiplication generators for uniform simplex spectrum. Keep the entire
    # unobserved sector in a quadrature register. Test whether its readout
    # statistics can pass the word and count checks.
    u,w=np.polynomial.legendre.leggauss(n)
    U,V=np.meshgrid((u+1)/2,(u+1)/2)
    x=np.stack((U,(1-U)*V,(1-U)*(1-V)),axis=-1).reshape(-1,3)
    p=((1-U)*w[:,None]*w[None,:]/2).ravel()
    close(p.sum(),1.)
    close(p@(1-(x*x).sum(axis=1)),.5)
    # Reader always guesses h=0. No control-dependent basis selection.
    amp=(W@np.exp(1j*np.pi*(bits@x.T)))/np.sqrt(8)
    q=abs(amp)**2@p
    out=np.array([sum(q[bits.sum(axis=1)==i]) for i in range(4)])
    close(sum(out),1.)
    assert 1-out[1]<.5
    return dict(case="continuous",parameter=n,word_error=2/3,commutator=0.,
                defect=.5,bound=np.sqrt(408*2/3)/9,flag_error=1-out[1],
                zero=out[0],one=out[1],two=out[2],three=out[3],fresh_TV="",bright="")


def main():
    data=[run("ideal",0.,basis)]
    R=np.array([F@a@F.conj().T for a in basis])
    for t in np.geomspace(1e-5,1.,41):
        data.append(run("smooth",t,(1-t)*basis+t*eye/3))
        data.append(run("noncommuting",t,(1-t)*basis+t*R))
    for a in [.01,.2,.55,.91]:
        data.append(run("skew",a,basis,np.sqrt([a,.4*(1-a),.6*(1-a)])))
    data.append(run("reverse",1.,(eye-basis)/2))
    data.append(run("negative",3.,basis+3*(np.roll(basis,1,axis=0)-np.roll(basis,-1,axis=0))))
    data.append(run("extra",1.,basis+eye))
    for n in [6,12,24]:
        row=continuous(n)
        if n==24:
            close(row["flag_error"],data[-1]["flag_error"])
        data.append(row)
    # Decohering the phase coordinates leaves every path mixture unchanged.
    for h in range(3):
        U=np.diag(np.exp(1j*alpha*np.arange(3)*h))
        close(F.conj().T@U@(eye/3)@U.conj().T@F,eye/3)
    save("threephases-data",data)
    print(len(data),data[-1],data[-5])


if __name__=="__main__":
    main()
