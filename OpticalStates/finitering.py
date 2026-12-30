"""48G. A finite passive store. N is the total over two equal-frequency modes."""
from math import pi,sqrt,comb
import numpy as np
from scipy.linalg import expm
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.stats import binom
from common import save


def spin(N):
    k=np.arange(N+1,dtype=float)
    inc=diags(np.sqrt(k[1:]*(N+1-k[1:])),1,shape=(N+1,N+1),format="csr")
    return (inc+inc.T)/2,(inc-inc.T)/(2j),N/2-k


def gates(N,a=sqrt(pi),b=sqrt(pi)):
    x,y,z=spin(N)
    return -1j*a/sqrt(N/2)*y,1j*b/sqrt(N/2)*x


def lift(N,B):
    # Expand (B00 + B10 z)^(N-k) (B01 + B11 z)^k in normalized number states.
    res=np.zeros((N+1,N+1),complex)
    for k in range(N+1):
        for i in range(N-k+1):
            for h in range(k+1):
                res[i+h,k]+=comb(N-k,i)*comb(k,h)*sqrt(comb(N,k)/comb(N,i+h))*(
                    B[0,0]**(N-k-i)*B[1,0]**i*B[0,1]**(k-h)*B[1,1]**h)
    return res


def check(N,mode="nominal"):
    j=N/2
    a,b=sqrt(pi),sqrt(pi)
    if mode=="idle":b=0.
    if mode=="both_pi":a=b=pi*sqrt(j)
    A,B=gates(N,a,b)
    u,v=[expm(z.toarray()) for z in (A,B)]
    c,s=np.cos(a/(2*sqrt(j))),np.sin(a/(2*sqrt(j)))
    d,t=np.cos(b/(2*sqrt(j))),np.sin(b/(2*sqrt(j)))
    l1,l2=lift(N,np.array([[c,-s],[s,c]])),lift(N,np.array([[d,1j*t],[1j*t,d]]))
    diff=max(np.max(abs(u-l1)),np.max(abs(v-l2)))
    assert diff<1.e-8
    D=N+1
    I=np.eye(D)
    shared=(I+u@u.conj().T+v@v.conj().T)/(3*sqrt(D))
    return_prob=np.linalg.norm(shared)**2
    assert abs(return_prob-1)<1.e-9
    C=np.kron(u.conj(),u)+np.kron(v.conj(),v)
    H=4*np.eye(D*D)-C-C.conj().T
    ev=np.linalg.eigvalsh(H)
    null=int((abs(ev)<1.e-9).sum())
    gap=max(0.,ev[1]) if null==1 else 0.
    if mode=="nominal":assert null==1
    else:assert null>1
    probs=abs(u[:,0])**2
    expected=2*j*s*s
    assert abs(probs@np.arange(D)-expected)<1.e-8
    return dict(N=N,case=mode,tensor_error=diff,full=return_prob,kernel=null,gap=gap,
                miss2=gap*(1-2/D)/18,full_store_gain=expected,one=probs[1],
                multiple=probs[2:].sum(),blank=probs[0])


def prepare(N,name):
    k=np.arange(N+1)
    j=N/2
    if name=="filled":
        return np.eye(1,N+1,dtype=complex).ravel()
    if name=="equal":
        from scipy.special import gammaln
        f=.5*(gammaln(N+1)-gammaln(k+1)-gammaln(N-k+1))
        f=np.exp(f-max(f))
    if name=="planar":
        f=np.exp(-(k-j)**2/(4*(N/4)**(4/3)))
    return f/np.linalg.norm(f)


def propagate(N,name):
    a=sqrt(pi)
    j=N/2
    x,y,z=spin(N)
    u,v=gates(N)
    f=prepare(N,name)
    mx=np.vdot(f,x@f).real
    my=np.vdot(f,y@f).real
    mz=np.vdot(f,z*f).real
    var=np.linalg.norm(x@f-mx*f)**2+np.linalg.norm(y@f-my*f)**2
    u0=expm_multiply(u,f)
    v0=expm_multiply(v,f)
    cost=[]
    for state,m in [(u0,mx),(v0,my)]:
        inc=mz-np.vdot(state,z*state).real
        assert abs(inc-(mz*(1-np.cos(a/sqrt(j)))+m*np.sin(a/sqrt(j))))<1.e-8
        cost.append(inc)
    prob=np.linalg.norm(f+u0*np.exp(1j*a*my/sqrt(j))+v0*np.exp(-1j*a*mx/sqrt(j)))**2/9
    assert 1-prob<=pi*var/(3*j)+1.e-9
    return dict(N=N,case=name,return_prob=prob,miss=1-prob,gainU=cost[0],gainV=cost[1],
                initial_spread=sqrt(np.sum(abs(f)**2*(z-mz)**2)),upper=pi*var/(3*j),
                variance=var,scaled=(1-prob)*j**(1/3))


def trial(miss):
    lo=.001
    hi=miss-.001
    assert hi>lo
    for n in range(1,100000):
        c=int(binom.ppf(.99,n,lo))+1
        a=binom.sf(c-1,n,lo)
        b=binom.cdf(c-1,n,hi)
        if max(a,b)<.01:break
    assert max(a,b)<.01
    save("finitering-test",[dict(starts=n,misses=c,alpha=a,beta=b,full=lo,limited=hi)])


def certified_gap():
    # Rational cross-check of the N=3 witness. Each integer-spin block uses a
    # diagonally rescaled basis so the ladder elements are integers.
    from fractions import Fraction as F
    c=F(12328,100000)
    # cos(sqrt(2*pi/3)) from the alternating series, enclosing pi first.
    from math import factorial
    def series(y,r):
        return sum((-y)**j/factorial(2*j) for j in range(r+1))
    assert c-F(1,100000)<series(F(2,3)*F(314160,100000),7)
    assert c+F(1,100000)>series(F(2,3)*F(314159,100000),8)
    cs=[F(1),c,2*c*c-1,4*c**3-3*c]
    for l in (1,2,3):
        m=2*l+1
        I=np.eye(m,dtype=int).astype(object)*F(1)
        R=np.diag(np.arange(1,m),1).astype(object)
        L=np.diag(np.arange(m-1,0,-1),-1).astype(object)
        H=(4-F(1751,1000))*I
        for arg in ((R+L)@(R+L)*F(1,4),-(R-L)@(R-L)*F(1,4)):
            for k in range(l+1):
                term=I*(2*cs[k])
                for h in range(l+1):
                    if h!=k:
                        term=(term@(arg-h*h*I))*F(1,k*k-h*h)
                H=H-term
        for j in range(m):
            assert H[j,j]>0
            for i in range(j+1,m):
                H[i]=H[i]-(H[i,j]/H[j,j])*H[j]


if __name__=="__main__":
    rows=[check(n) for n in (1,2,3,4,7,12,17)]
    certified_gap()
    trial(1.75/36)
    save("finitering-check",rows+[check(n,s) for n in (2,3,7) for s in ("idle","both_pi")])
    save("finitering-data",[propagate(2**k,s) for k in range(2,14)
                            for s in ("filled","equal","planar")])
