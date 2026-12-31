"""46I. A single optical instrument and several local energy records."""
from math import sqrt,acos,comb,log,ceil,exp,factorial
import numpy as np
from scipy.linalg import expm
from common import save


def sector(n,trans,share):
    # States (optical, named absorber, other). Exponentiate physical hopping
    # generators in the full number-conserving sector. No fitted rates.
    basis=[(n-i-j,i,j) for i in range(n+1) for j in range(n-i+1)]
    pos={s:i for i,s in enumerate(basis)}
    def move(src,dst):
        M=np.zeros((len(basis),len(basis)))
        for k,s in enumerate(basis):
            if s[src]:
                y=list(s)
                y[src]-=1
                y[dst]+=1
                M[pos[tuple(y)],k]=sqrt(s[src]*(s[dst]+1))
        return M-M.T
    U=expm(acos(sqrt(share))*move(1,2))@expm(acos(sqrt(trans))*move(0,1))
    unitarity=np.max(abs(U.T@U-np.eye(len(basis))))
    return {key:val for key,val in zip(basis,U[:,0])},unitarity


def direct(N,trans,share):
    # Kraus matrices here come from resolving the two actual output
    # occupations of a unitary. Group only by the displayed bit.
    d=N+1
    amps={}
    unit=0.
    for n in range(d):
        v,err=sector(n,trans,share)
        unit=max(unit,err)
        for (out,i,j),z in v.items():
            amps.setdefault((i,j),np.zeros((d,d)))[out,n]=z
    C=np.zeros((2,d,d,d,d))
    total=np.zeros((d,d,d,d,d))
    energy=np.zeros((d,d,d))
    for (i,j),K in amps.items():
        block=np.einsum("ij,kl->ijkl",K,K.conj())
        C[int(i+j>0)]+=block
        total[i+j]+=block
        energy[i]+=K.T@K
    return C,total,energy,unit


def reference(N,t):
    d=N+1
    L=np.zeros((d,d,d))
    for j in range(d):
        for n in range(j,d):
            L[j,n-j,n]=sqrt(comb(n,j)*t**(n-j)*(1-t)**j)
    blocks=np.einsum("aij,akl->aijkl",L,L)
    return np.stack([blocks[0],blocks[1:].sum(axis=0)]),blocks


def instrument():
    rows=[]
    more=[]
    for N in (1,2,3,6):
        C0,B0=reference(N,.3)
        for t,s in [(0.,.2),(.3,0.),(.3,.2),(.3,.5),(.3,.8),(.3,1.),(1.,.8),(.32,.8)]:
            C,B,H,e=direct(N,t,s)
            ideal,blocks=reference(N,t)
            err=np.max(abs(C-ideal))
            eb=np.max(abs(B-blocks))
            change=np.max(abs(C-C0))
            assert max(e,err,eb)<1.e-10
            if t==.3:
                assert change<1.e-10
            else:
                assert change>.001
            rows.append(dict(N=N,transmission=t,share=s,unitarity=e,bit_error=err,
                        transfer_error=eb,change_from_base=change))
            if N==3 and t==.3:
                for n in range(4):
                    for j in range(n+1):
                        p=(1-t)*s
                        q=comb(n,j)*p**j*(1-p)**(n-j)
                        assert abs(q-H[j,n,n])<1.e-10
                        more.append(dict(n=n,share=s,quanta=j,prob=H[j,n,n],binomial=q))
    save("splitloss-channel",rows)
    save("splitloss-local",more)


def explore():
    rows=[]
    for s in np.linspace(0,1,101):
        C,B,H,_=direct(1,.3,s)
        rows.append(dict(share=s,optical=C[0,1,1,1,1],flag=C[1,0,1,0,1],
                    local=H[1,1,1],other=B[1,0,1,0,1]-H[1,1,1]))
    save("splitloss-data",rows)
    rows=[]
    for s in (.2,.8):
        power=1.6
        exact=np.array([1-exp(-power*q) for q in (.3,.7,.7*s)])
        p=np.zeros(3)
        mass=0.
        for n in range(19):
            amps,err=sector(n,.3,s)
            w=exp(-power)*power**n/factorial(n)
            mass+=w
            for (k,i,j),z in amps.items():
                p+=np.array([k>0,i+j>0,i>0])*w*z*z
            if n in (1,3,6,10,14,18):
                rows.append(dict(share=s,cutoff=n,omitted=1-mass,optical=p[0],
                       flag=p[1],local=p[2],max_error=max(abs(p-exact))))
                assert max(abs(p-exact))<1-mass+1.e-12
        assert max(abs(p-exact))<1.e-10
    save("splitloss-pulse",rows)


def decision():
    upper=.72*.22*.95+.002+.015
    lower=.68*.78*.90-.015
    mid=(upper+lower)/2
    n=ceil(2*log(100)/(lower-upper)**2)
    save("splitloss-test",[dict(low_model_max=upper,high_model_min=lower,
                               threshold=mid,launches=n,cut=ceil(mid*n))])


if __name__=="__main__":
    instrument()
    explore()
    decision()
