"""41Q. Three unequal promotion amplitudes and a traveling pulse."""
from math import pi,sqrt,acos,exp,log,ceil,cos
from itertools import combinations
import numpy as np
from scipy.linalg import expm
from scipy.special import roots_legendre,eval_laguerre,eval_genlaguerre
from common import save
from detour import triples,hop,wedge,R
from helpers import register,frames

E=np.stack([hop(i+3,i) for i in range(3)])
V=E@R


def free(s):
    # Circumradius formula for the closest determinant amplitude squared.
    q=abs(s)**2
    a,b,c=sorted(q/q.sum(),reverse=True)
    # Use a scaled comparison and the angle opposite the largest side.
    if c==0 or a>=b+c:
        return a
    return a/(1-((a-b-c)/(2*sqrt(b*c)))**2)


def exchange(s):
    # s ordered largest first. Fix the overall phase by the first term.
    s=s*s[0].conjugate()/abs(s[0])
    tail=np.linalg.norm(s[1:])
    if tail==0:
        return np.zeros_like(E[0]),s
    H=(s[1]*E[1]+s[2]*E[2])@E[0].T/tail
    return 1j*(H-H.conj().T),s


def sizes(s):
    # Independent ordering by pairs. Lift the exchange through all local numbers.
    A=np.zeros((3,64,64))
    for i in range(3):
        for m in range(64):
            if ((m>>(2*i))&3)==1:
                A[i,m^(3<<(2*i)),m]=1.
    T=(s[1]*A[1]+s[2]*A[2])@A[0].T
    H=1j*(T-T.conj().T)
    if np.linalg.norm(s[1:])>0:
        H/=np.linalg.norm(s[1:])
    out=[]
    for k in range(7):
        loc=[m for m in range(64) if m.bit_count()==k]
        out.append(max(abs(np.linalg.eigvalsh(H[np.ix_(loc,loc)]))))
    return out


def ordered(s):
    s=np.asarray(s,complex)
    return s[np.argsort(-abs(s))]/np.linalg.norm(s)


def controls():
    rng=np.random.default_rng(4121)
    rows=[]
    bad=[]
    for small in (0.,1.e-10,1.e-8,1.e-7,.0001,.01):
        s=ordered([1,1,small])
        q=abs(s)**2
        den=1-2*(q@q)
        old=max(q) if max(q)>=.5 else (4*np.prod(q)/den if den!=0 else "")
        expected=1/(2+small**2)/(1-small**2/4)
        assert abs(expected-free(s))<1.e-12
        bad.append(dict(third=small,old=old,denominator=den,correct=free(s),limit_check=expected))
    save("oneangle-boundary",bad)
    cases=[[1,0,0],[1,1,0],[sqrt(2),1,1],[1,1,1],[1,.9,.8],[1,.7,.15j],
           [1,.01j,.0001],[1,.999,.055],[1,.8j,-.72]]
    cases+=[rng.normal(size=3)+1j*rng.normal(size=3) for _ in range(120)]
    for i,x in enumerate(cases):
        s=ordered(x)
        H,s=exchange(s)
        m=min(abs(s[0]),1.)
        cost=acos(m)
        W=s@V
        val=abs(W.conj()@expm(-1j*cost*H)@V[0])**2
        other=s.copy()
        other[2]*=-1
        wrong=abs(W.conj()@expm(-1j*cost*exchange(other)[0])@V[0])**2
        other=s[[0,2,1]]
        swapped=abs(W.conj()@expm(-1j*cost*exchange(other)[0])@V[0])**2
        n=sizes(s)
        err=max(abs(val-1),max(n)-1,abs(wrong-(1-2*abs(s[2])**2)**2))
        assert err<1.e-9 and m*m-1.e-10<=free(s)<=max(m*m,.5)+1.e-10
        rows.append(dict(run=i,p=m*m,q=abs(s[1])**2,r=abs(s[2])**2,
                closest=free(s),ray=acos(sqrt(min(1.,free(s)))),minimum=cost,
                achieved=val,wrong_sign=wrong,wrong_link=swapped,
                width2=n[2],width3=n[3],width4=n[4],error=err))
    save("oneangle-data",rows)
    algebra=[]
    for j in range(320):
        Z=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
        a,b=rng.uniform(size=2)
        s=np.array([1,a,b])
        t=np.array([a*b,b,a])
        L=np.linalg.det(np.eye(3)+Z.conj().T@Z).real
        W=s@V/np.linalg.norm(s)
        u=wedge(np.vstack((np.eye(3),Z)))/sqrt(L)
        v=wedge(np.vstack((-Z.conj().T,np.eye(3))))/sqrt(L)
        cof=np.array([np.linalg.det(np.delete(np.delete(Z,i,0),i,1)) for i in range(3)])
        A,B=abs(W@u),abs(W@v)
        error=max(abs(A-abs(s@np.diag(Z))/sqrt(L)/np.linalg.norm(s)),
                  abs(B-abs(s@cof)/sqrt(L)/np.linalg.norm(s)))
        Zs=np.diag(s)@Z
        e2=(np.trace(Zs)**2-np.trace(Zs@Zs))/2
        cost=t@np.linalg.solve(np.eye(3)+np.outer(s,s),t)
        slack=1/(s@s)-A*A+B*B
        assert max(-slack,cost-1,abs(e2-t@cof),error)<1.e-9
        algebra.append(dict(rep=j,a=a,b=b,dual=cost,slack=slack,correct=abs(e2-t@cof),
                failed_identity=abs(e2-s@cof),error=error))
    save("oneangle-minors",algebra)


def hidden():
    rng=np.random.default_rng(4122)
    def rand(d):
        return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    rows=[]
    for h,k,reps in [(2,1,30),(4,2,30),(6,3,5)]:
        index,_,_=register(h,k)
        hidden=np.array(list(combinations(range(6,6+h),k)))
        use=np.where((index<6).sum(axis=1)==3)[0]
        # Occupied triples and auxiliary triples are in lexicographic order.
        assert np.array_equal(index[use,:3],np.repeat(np.array(triples),len(hidden),axis=0))
        high=(index>=k+3).sum(axis=1)>=3
        for j in range(reps):
            s=ordered((.62+.38*rng.random(3))*np.exp(2j*pi*rng.random(3)))
            if j%2:
                Q=rand(h+6)
            else:
                Q=frames(h,k,1/3,10**rng.uniform(-5,-1)).astype(complex)
                Q[:6]=rand(6)@Q[:6]
            w=s@V
            X=np.kron(w[:,None],np.eye(len(hidden)))
            use2=np.any(abs(X)>0,axis=1)
            minors=np.linalg.det(Q[index[use[use2],None,:,None],index[None,:,None,:]])
            Y=minors.conj().T@X[use2]
            A=np.outer(Y[0].conj(),Y[0])
            B=Y[high].conj().T@Y[high]
            biggest=np.linalg.eigvalsh(A-B)[-1]
            gap=abs(s[0])**2-biggest
            assert gap>-1.e-9 and np.linalg.norm(Y.conj().T@Y-np.eye(len(hidden)))<1.e-9
            rows.append(dict(run=j,h=h,k=k,m2=abs(s[0])**2,free=free(s),
                             top=biggest,slack=gap))
    save("oneangle-aux",rows)


def shape(x,phase):
    a=sqrt(1-x)
    b=sqrt(x/3)
    m=(a+sqrt(a*a+4*b*b))/2
    K=a*np.diag([1.,0.,0.])+b*np.exp(1j*phase)*np.eye(3)[::-1]
    return K,m


def pulse():
    rows=[]
    for x in np.unique(np.r_[np.linspace(0,1,301),1-np.linspace(0,.3,181)**2]):
        K,m=shape(x,0.)
        s=np.linalg.svd(K,compute_uv=False)
        err=max(abs(s[0]-m),abs(s@s-1))
        assert err<1.e-9
        rows.append(dict(x=x,largest=m,minimum=acos(m),ray=acos(sqrt(min(1.,free(s)))),
                            free=free(s),error=err))
    save("oneangle-wave",rows)
    grid=[]
    for x,phase,tau,t in [(.75,0.,1.,0.),(.75,pi/2,.37,.31),(.986,2.4,1.83,-.4),
                          (.999,-2.,1.2,.3),(1.,0.,.4,.9)]:
        K,m=shape(x,phase)
        for stop,res in [(8,64),(18,64),(40,12),(40,24),(40,48),(40,96)]:
            a,q=roots_legendre(res)
            x0=stop/(2*tau)
            nu=(1+a)*x0
            modes=np.array([sqrt(2*tau)*np.exp((-tau+1j*t)*nu)*eval_laguerre(i,2*tau*nu)
                            for i in range(3)])
            # Build the full two-frequency kernel without its singular vectors.
            k=nu[:,None]+nu[None,:]
            h=2*tau*np.exp((-tau+1j*t)*k)*(sqrt(1-x)+sqrt(x/3)*np.exp(1j*phase)*
                                                    eval_genlaguerre(2,1,2*tau*k))
            B=modes.conj()*(q*x0)
            measured=B@h@B.T
            norm=np.linalg.norm(measured)
            sigma=np.linalg.svd(measured/norm,compute_uv=False)[0]
            err=np.linalg.norm(measured-K)
            if res==96:
                assert err<1.e-7
            grid.append(dict(x=x,phase=phase,tau=tau,time=t,limit=stop,n=res,
                 norm=norm,error=err,m=sigma,angle=acos(min(1.,sigma)),true=acos(m)))
    save("oneangle-grid",grid)
    K,m=shape(.75,0.)
    assert abs(acos(m)-pi/5)<1.e-12
    low=m**2
    high=cos(pi/5-pi/6)**2
    mid=(low+high)/2
    delta=(high-low)/2-.01
    n=ceil(log(100)/(2*delta**2))
    save("oneangle-test",[dict(free=low,exchange=high,bias=.01,midpoint=mid,
               launches=n,cut=int(mid*n)+1,risk=exp(-2*n*delta**2),
               previous=exp(-2*(n-1)*delta**2))])


if __name__=="__main__":
    controls()
    hidden()
    pulse()
