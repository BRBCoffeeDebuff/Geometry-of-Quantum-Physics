"""48O. Reconstruct an input single-photon witness from exit click effects."""
from itertools import product
from collections import defaultdict
import numpy as np
from scipy.stats import beta,binom
from common import save


def paths(m,ang,clip):
    A=np.eye(m+1,m,dtype=complex)/2
    D=np.zeros_like(A)
    D[1:]=np.diag(np.exp(1j*np.r_[ang,0]))/2
    return (A+D)[:m if clip else m+1], np.vstack((A-D,(A+D)[m+1-int(clip):]))


def powmat(A,n):
    out=A
    for _ in range(1,n):
        out=np.kron(out,A)
    return out


def through(w,A,n):
    out=w.reshape([A.shape[1]]*n)
    for _ in range(n):
        out=np.tensordot(out,A,axes=(0,1))
    return np.vdot(out,out).real


def clicks(m,n,eff,scheme):
    J=np.eye(m**n)
    Q,R=J.copy(),J.copy()
    P=3 if scheme!="fixed" else 1
    maps=[]
    for v in product(range(P),repeat=m-1):
        c,d=paths(m,np.array(v)*2*np.pi/P,scheme=="clip")
        A=np.vstack((d,np.sqrt(1-eff)*c))
        B=np.vstack((A,np.sqrt(eff/2)*c))
        H=powmat(A.conj().T@A,n)
        L=powmat(B.conj().T@B,n)
        Q-=H.real/P**(m-1)
        R+=(H-2*L).real/P**(m-1)
        maps.append((A,B))
    groups=defaultdict(list)
    for ix,t in enumerate(product(range(m),repeat=n)):
        groups[tuple(sorted(t))].append(ix)
    S=np.zeros((m**n,len(groups)))
    for j,idx in enumerate(groups.values()):
        S[idx,j]=1/np.sqrt(len(idx))
    rows=[]
    for tag,b,V in [('any',3/16,J),('single',1/4,S),('naive',1/4,J)]:
        C=2/(eff*b)-2
        W=2/eff*V.T@(Q-C*R)@V
        val,vec=np.linalg.eigh(W)
        w=V@vec[:,-1]
        q0,q1=np.mean([(through(w,A,n),through(w,B,n)) for A,B in maps],axis=0)
        q,r=1-q0,1-2*q1+q0
        assert max(abs(q-w@Q@w),abs(r-w@R@w),abs(2/eff*(q-C*r)-val[-1]))<1.e-8
        if scheme=="all" and tag!="naive":
            assert val[-1] <= float(n==1)+1.e-8
            if n<3:assert np.max(abs(val[-1]-(n==1)))<1.e-8
        rows.append(dict(M=m,n=n,eff=eff,scheme=scheme,labels=tag,largest=val[-1],any_click=q,both=r))
    return rows


def design():
    e,b=.90,3/16
    C=2/(e*b)-2
    q=.90*e/2+.01*(e-e*e*b)
    r=.01*e*e*b/2
    err=.0005
    for N in range(100,500000,100):
        low=int(binom.ppf(.005,N,q-err))
        high=int(binom.ppf(.995,N,r+err))
        qL=beta.ppf(.005,low,N-low+1)-err
        rU=beta.ppf(.995,high+1,N-high)+err
        cert=2/e*(qL-C*rU)
        if cert>.8:break
    miss=binom.cdf(low-1,N,q-err)+binom.sf(high,N,r+err)
    assert cert>.8 and miss<.01
    save("onein-test",[dict(eff=e,bias=err,q=q,r=r,N=N,atleast=low,atmost=high,
                            q_lower=qL,r_upper=rU,certified=cert,miss=miss)])


if __name__=="__main__":
    rows=[]
    for n,eff in product(range(1,5),[.20,.90,1.]):
        rows.extend(clicks(3,n,eff,'all'))
    for scheme in ['fixed','clip']:
        rows.extend(clicks(3,2,.9,scheme))
    rows.extend(clicks(4,2,.9,'all'))
    assert all(max(row['largest'] for row in rows if row['scheme']==s and
                   row['labels']=='any')>.01 for s in ['fixed','clip'])
    save("onein-data",rows)
    design()
    rows=[]
    for b in [1/8,3/16,1/4]:
        e=.90
        for frac in np.arange(21)/20:
            q=frac*e/2+(1-frac)*(e-e*e*b)
            r=(1-frac)*e*e*b/2
            rows.append(dict(pair=b,single=frac,q=q,r=r,
                             valid=2/e*(q-(2/(b*e)-2)*r),
                             naive=2/e*(q-(8/e-2)*r)))
    save("onein-pairs",rows)
