"""41G. Pair moments of filtered currents. Independently count signed fermion moves."""
from itertools import combinations
from math import sqrt,pi,cos,sin,ceil
import numpy as np
from scipy.stats import binom
from common import save
from several import contrasts,frame,inner
from neverpair import occupied


def bound(s,k,h):
    L=k/((k+1)*h)
    if s<=L:
        return 0.
    return 2*(s-np.hypot(L,s-L))**2


def wedge_state(V,d):
    m,t=V.shape
    terms=[(sum(1<<j for j in ix),np.linalg.det(V[list(ix)]))
           for ix in combinations(range(m),t)]
    state={0:1.}
    for l in range(2*d):
        state={w|(u<<(m*l)):a*b for w,a in state.items() for u,b in terms if abs(b)>1.e-14}
    return state


def direct(S,m,d,h,Q):
    step=m*h
    def act(s,f):
        T={}
        for word,amp in s.items():
            for bit in range(step,2*m*d):
                if not (word>>bit)&1 or (word>>(bit-step))&1:
                    continue
                n=(word>>(bit-step+1))&((1<<(step-1))-1)
                t=word^(1<<bit)^(1<<(bit-step))
                T[t]=T.get(t,0.)+amp*f[bit%m]*(-1)**n.bit_count()/sqrt(h)
        return T
    one=[act(S,f) for f in Q]
    mu=sum(inner(a,a).real for a in one)
    coherent=sum(abs(inner(S,a))**2 for a in one)
    pair=sum(inner(c,c).real for a in one for f in Q for c in (act(a,f),))
    return np.array([mu,coherent,pair])


def two_pair(C):
    # Antisymmetrize explicitly on the two empty and two occupied indices.
    E=np.flatnonzero(np.max(abs(C),axis=(0,2))>1.e-12)
    O=np.flatnonzero(np.max(abs(C),axis=(0,1))>1.e-12)
    A=C[:,E,:][:,:,O]
    e,f=np.triu_indices(len(E),1)
    a,b=np.triu_indices(len(O),1)
    total=0.
    for X in A:
        for Y in A:
            def item(i,j):
                return X[np.ix_(e,i)]*Y[np.ix_(f,j)]+Y[np.ix_(e,i)]*X[np.ix_(f,j)]
            total+=np.linalg.norm(item(a,b)-item(b,a))**2
    return total


def spectral(U,Q,h,depth,mean=None,distinct=False):
    n,m,_=U.shape
    z=np.exp(-2j*pi*np.arange(n)/n)
    J=np.arange(-depth,depth)
    coef=np.array([np.fft.ifft(U.conj().transpose(0,2,1)@(q[None,:,None]*U)
                        /z[:,None,None]**h/sqrt(h),axis=0) for q in Q])
    F=coef[:,(J[:,None]-J[None,:])%n].transpose(0,1,3,2,4).reshape(len(Q),len(J)*m,-1)
    l=depth*m
    A,D,C,B=F[:,:l,:l],F[:,:l,l:],F[:,l:,:l],F[:,l:,l:]
    if mean is None:
        mean=np.zeros(len(Q),complex)
    X=C.reshape(len(C),-1)
    M=X@X.conj().T
    s=np.trace(M).real
    Y=np.sum(C@C.conj().transpose(0,2,1),axis=0)
    Z=np.sum(C.conj().transpose(0,2,1)@C,axis=0)
    top=max(np.linalg.eigvalsh(Y)[-1],np.linalg.eigvalsh(Z)[-1])
    two=s*s+np.linalg.norm(M)**2-np.linalg.norm(Y)**2-np.linalg.norm(Z)**2
    err=abs(two-two_pair(C)) if distinct else 0.
    vac=one=0.
    for i in range(len(C)):
        for j in range(len(C)):
            vac+=abs(mean[i]*mean[j]+np.trace(D[i]@C[j]))**2
            one+=np.linalg.norm(B[i]@C[j]-C[j]@A[i]+mean[i]*C[j]+mean[j]*C[i])**2
    coh=np.linalg.norm(mean)**2
    return np.array([s+coh,coh,vac+one+two]),[s,vac,one,two,top,err]


def rotation(m,t,phase):
    R=np.eye(m,dtype=complex)
    R[:3,:3]=frame(3,"equal")[:,[1,2,0]]
    V=np.eye(m,dtype=complex)
    V[0,0]=V[3,3]=cos(t)
    V[0,3]=-sin(t)*np.exp(-1j*phase)
    V[3,0]=sin(t)*np.exp(1j*phase)
    return V@R


def shifted(R,d,n):
    m=len(R)
    z=np.exp(-2j*pi*np.arange(n)/n)
    return R*(z[:,None,None]**np.r_[np.full(m//2,d),np.full(m//2,-d)])


def case(name,R,Q,d,h,t=0.,full=True):
    m,k=len(R),len(Q)
    S=wedge_state(R[:,:m//2],d)
    ref=direct(S,m,d,h,Q)
    vals,parts=spectral(shifted(R,d,64),Q,h,4*d+2,distinct=full)
    s,vac,one,two,top,err=parts
    L=k/(k+1)/h
    low=bound(s,k,h)
    diff=max(err,abs(vals-ref).max(),top-L,low-two,-one,-vac)
    assert diff<1.e-9,(name,parts,ref,diff)
    # For grade at most two in units of this harmonic the first two moments
    # determine the law. Leave other entries blank.
    cap=m*d*d//(2*h)
    return dict(name=name,m=m,k=k,d=d,h=h,angle=t,cap=cap,mean=ref[0],coherent=ref[1],
        singles=ref[0]-ref[2] if cap<=2 else "",doubles=ref[2]/2 if cap<=2 else "",
        s=s,limit=L,largest=top,pairs=ref[2],floor=low,vacuum=vac,one_pair=one,
        two_pair=two,error=diff)


def runs():
    rows=[]
    Q=np.pad(contrasts(3),((0,0),(0,1)))
    for deg in range(0,91,2):
        R=rotation(4,deg*pi/180,.47)
        rows.append(case("spectator",R,Q,1,1,deg))
    A=np.array([[1,0,1,0],[1,0,-1,0],[0,1,0,1],[0,1,0,-1]],float)/sqrt(2)
    if np.linalg.det(A)<0:
        A[:,-1]*=-1
    D=np.array([[1,-1,0,0],[0,0,1,-1]])/sqrt(2)
    rows.append(case("independent",A,D,1,1))
    for m,d in [(4,1),(4,2),(6,1)]:
        R=np.exp(2j*pi*np.outer(np.arange(m),np.arange(m))/m)/sqrt(m)
        R[:,-1]*=np.linalg.det(R).conj()
        for k in [1,2,m-1]:
            for h in [1,2,3]:
                rows.append(case("fourier",R,R[:,1:k+1].T,d,h))
    save("fewpairs-data",rows)
    grid=[]
    R=rotation(4,.37,.47)
    ref=direct(wedge_state(R[:,:2],1),4,1,1,Q)
    for depth in [1,2,3,4,6]:
        for n in [4,8,16,32,64]:
            alt,parts=spectral(shifted(R,1,n),Q,1,depth)
            grid.append(dict(depth=depth,n=n,mean=alt[0],second=alt[2],
                             err=abs(alt-ref).max()))
            if n>=32 and depth>=2:
                assert abs(alt-ref).max()<1.e-9
    save("fewpairs-grid",grid)


def partial():
    rows=[]
    n=64
    z=np.exp(-2j*pi*np.arange(n)/n)
    L=contrasts(2)
    for angle in [.17,pi/4]:
        R=np.array([[cos(angle),-sin(angle)],[sin(angle),cos(angle)]])
        for p in [.01,.25,.6,.9,1.]:
            a=sqrt(p)*z*np.exp(.813j)
            b=np.full(n,sqrt(1-p))
            U=R@np.array([[b,a],[-a.conj(),b]]).transpose(2,0,1)
            Y=np.fft.ifft(U,axis=0)
            mean=np.array([np.trace(np.diag(L[0])@Y[1]@Y[0].conj().T)])
            ref=direct(occupied(p,angle,.813,1),2,1,1,L)
            alt,parts=spectral(U,L,1,4,mean,True)
            assert max(abs(alt-ref).max(),parts[-1])<1.e-9
            rows.append(dict(angle=angle,p=p,mean=ref[0],coh=ref[1],centered=parts[0],
                              direct_pair=ref[2],all_parts=alt[2],error=abs(alt-ref).max()))
    save("fewpairs-partial",rows)


def trial():
    rows=[]
    for K in [2,3,4,8,20]:
        floor=bound(.86-.01,2,1)
        needed=.9*floor/(K*(K-1))
        n=np.arange(1,100001)
        cut=(905*n+999)//1000
        risk1=binom.sf(cut-1,n,.87)
        risk2=binom.cdf(2,n,needed)
        miss=binom.cdf(cut-1,n,.94)+binom.sf(2,n,.0002)
        ok=np.flatnonzero((risk1<=.01)&(risk2<=.01)&(miss<=.01))
        i=ok[0] if len(ok) else np.argmin(np.maximum.reduce([risk1,risk2,miss]))
        rows.append(dict(K=K,possible=bool(len(ok)),pair_floor=floor,multiple_floor=needed,
            n=n[i],threshold=cut[i],risk1=risk1[i],risk2=risk2[i],miss=miss[i]))
    save("fewpairs-test",rows)
    save("fewpairs-curve",[dict(s=s,bound1=bound(s,1,1),bound2=bound(s,2,1),
              bound3=bound(s,3,1),one_mode=max(0.,2*s*(s-.5)))
          for s in np.linspace(.4,1.2,161)])


if __name__=="__main__":
    runs()
    partial()
    trial()
