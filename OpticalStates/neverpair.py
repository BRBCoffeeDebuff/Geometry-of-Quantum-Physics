"""41F. Sharp bound for a finite set of modes under exact pair exclusion."""
from math import sqrt,ceil,exp,log,pi
import numpy as np
from common import save
from several import slater,inner,lower,frame,contrasts
from resolved import lower as hop


def moments(S,m,d,Q):
    images=[lower(S,m,d,0,row) for row in Q]
    M=np.array([[inner(a,b) for b in images] for a in images],complex)
    second=sum(inner(c,c).real for a in images for row in Q for c in (lower(a,m,d,0,row),))
    return M,second


def compress():
    rows=[]
    for m in [2,3,4,5,7,9]:
        T=contrasts(m)
        F=np.exp(2j*pi*np.outer(np.arange(1,m),np.arange(m))/m)/sqrt(m)
        for mode,Q in [("real",T),("complex",F)]:
            for k in [1,2,3,4]:
                if k>=m:
                    continue
                for kind in ["equal","tilt","missing","off"]:
                    R=frame(m,kind)
                    p=abs(R[:,0])**2
                    a=Q[:k,:]
                    M,sec=moments(slater(R,False,2),m,2,a)
                    other=a.conj()@(np.diag(p)-np.outer(p,p))@a.T
                    eigen=np.linalg.eigvalsh(M)
                    active=eigen[eigen>1.e-11]
                    r=len(active)
                    raw=eigen.sum()
                    odds=sum(active/(1-active))
                    ceiling=r/(r+1)
                    err=max(abs(M-other).max(),abs(sec),raw-ceiling,odds-1)
                    assert err<1.e-10
                    rows.append(dict(m=m,kind=kind,basis=mode,k=k,r=r,one=raw,cap=ceiling,
                        odds=odds,second=sec,largest=eigen[-1],error=err))
    save("neverpair-data",rows)


def occupied(p,theta,phase,d):
    """Exterior product of the altered top two occupied orbitals, in energy order."""
    R=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
    V=np.zeros((4,2),complex)
    V[:2,0]=R[:,0]
    V[:2,1]=sqrt(1-p)*R[:,1]
    V[2:,1]=sqrt(p)*np.exp(1j*phase)*R[:,0]
    state={}
    base=(1<<(2*d-2))-1
    for j in range(4):
        for i in range(j):
            key=base|((1<<i|1<<j)<<(2*d-2))
            state[key]=np.linalg.det(V[[i,j]])
    return state


def boundary(p,theta,phase,n,d):
    z=np.exp(-2j*pi*np.arange(n)/n)
    R=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
    u=np.full(n,sqrt(1-p))
    a=sqrt(p)*np.exp(1j*phase)*z
    U=R@np.array([[u,a],[-a.conj(),u]]).transpose(2,0,1)
    L=np.diag([1.,-1.])/sqrt(2)
    F=U.conj().transpose(0,2,1)@L@U/z[:,None,None]
    J=np.fft.ifft(F,axis=0)
    H=J[(1+np.add.outer(np.arange(d),np.arange(d)))%n]
    # Independently sum the filled-level boundary term in the output projector
    # using exact support -1,0,1 of U at this sampling rate.
    B=np.fft.ifft(U,axis=0)
    mean=np.trace(L@B[1]@B[0].conj().T)
    return mean,np.linalg.norm(H)**2+abs(mean)**2


def coherent():
    rows,grid=[],[]
    for p in [0.,.25,.5,.75,1.]:
        for angle in [0.,15.,32.,45.]:
            theta=angle*pi/180
            for phase in [0.,.813,pi/2]:
                S=occupied(p,theta,phase,3)
                b=hop(S,3,[1/sqrt(2),-1/sqrt(2)],1)
                bb=hop(b,3,[1/sqrt(2),-1/sqrt(2)],1)
                mean=inner(S,b)
                prob=inner(b,b).real
                sec=inner(bb,bb).real
                alt,other=boundary(p,theta,phase,32,4)
                q=np.sin(2*theta)**2/2
                err=max(abs(mean-alt),abs(prob-other),sec,abs(p*q-prob),
                        abs(abs(mean)**2-p*(1-p)*q))
                assert err<1.e-10
                beta=1-abs(mean)**2/prob if prob>1.e-12 else 1.
                assert prob<=beta/2+1.e-10
                rows.append(dict(p=p,angle=angle,phase=phase,single=prob,second=sec,
                    real=mean.real,imag=mean.imag,mean_sq=abs(mean)**2,beta_sq=beta,
                    cap=beta/2,error=err))
                if p==.5 and angle==45. and phase==.813:
                    for d in [1,2,4,8]:
                        for n in [4,8,16,32,64]:
                            mu,x=boundary(p,theta,phase,n,d)
                            grid.append(dict(n=n,depth=d,mean_error=abs(mu-mean),
                                               number=x,number_error=abs(x-prob)))
                            if n==64:
                                assert abs(x-prob)<1.e-10
    save("neverpair-coherence",rows)
    save("neverpair-grid",grid)


def controls():
    rows=[]
    for x in [.5,.25,.1,.05,.01,.001,.0001]:
        rows.append(dict(mean_number=x,coherent_sq=x,single=x*exp(-x),second=x**2,
              multiple=1-(1+x)*exp(-x),false_cap=0.,orbital_single=x,
              orbital_mean_sq=x*(1-x),orbital_false_cap=x/2))
    save("neverpair-broken",rows)
    a,b=2/3,.95
    mid=(a+b)/2
    g=(b-a)/2-.02
    n=ceil(log(100)/(2*g*g))
    save("neverpair-test",[dict(low=a,high=b,bias=.02,mid=mid,n=n,cut=int(mid*n)+1,
                 risk=exp(-2*n*g*g),previous=exp(-2*(n-1)*g*g))])


if __name__=="__main__":
    compress()
    coherent()
    controls()
