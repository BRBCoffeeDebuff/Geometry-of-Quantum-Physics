"""Energy bookkeeping at two independent sites. The input port is marked
before local operations, and each local register is initially empty.
"""
import numpy as np
from common import save


def close(a,b):
    assert abs(a-b)<1.e-9,(a,b)


def tags(c):
    # Nondemolition copies of the two orthogonal incoming port states.
    E=np.array([[1.,c],[0.,np.sqrt(1-c*c)]])
    if c==1:
        return np.ones((1,2))
    # A successful read has equal conditional probability on both branches.
    A=np.sqrt(1-c)*np.linalg.inv(E)
    Q=np.eye(2)-A.T@A
    eig,U=np.linalg.eigh(Q)
    assert min(eig)>-1.e-10
    P=np.vstack((A,U@np.diag(np.sqrt(eig.clip(0)))@U.T))
    close(np.linalg.norm(P.T@P-np.eye(2)),0)
    return P@E


def local(L,k,n,side,broken):
    # Return battery, deposit and a degenerate record of the *input* photon.
    # A fixed untrusted intervention changes energy transfer while the
    # reported input labels stay the same. No information crosses sites.
    if broken and side==0 and n==1 and k<L:
        return k+1,0,n
    if broken and side==1 and n==0 and k>0:
        return k-1,1,n
    return k,n,n


def circuit(r,p,c,broken):
    L=len(r)-1
    for side in (0,1):
        states=[local(L,k,n,side,broken) for k in range(L+1) for n in (0,1)]
        assert len(set(states))==len(states)
        for j,(b,d,flag) in enumerate(states):
            assert b+d==j//2+j%2 and flag==j%2
    marks=tags(c)
    # Axes tag, terminal left deposit, left input record, final battery index.
    # The right labels are the complements on the populated subspace.
    out=np.zeros((len(marks),2,2,L+1),complex)
    for j,n0 in enumerate([1,0]):
        for k,a in enumerate(r):
            ka,da,fa=local(L,k,n0,0,broken)
            kb,db,fb=local(L,L-k,1-n0,1,broken)
            assert ka+kb==L and da+db==1 and fa+fb==1
            out[:,da,fa,ka]+=marks[:,j]*a*np.sqrt([p,1-p][j])*np.exp(.43j*j)
    rates=(abs(out)**2).sum(axis=-1)
    close(rates.sum(),1.)
    left=rates[:,1,:].sum()
    pointer=rates[:,:,1].sum()
    mismatch=rates[:,0,1].sum()+rates[:,1,0].sum()
    if c==1:
        witnessed=0.
    else:
        witnessed=rates[0,0,:].sum()+rates[1,1,:].sum()
        close(rates[:2].sum(),1-c)
    F=np.linalg.norm(out@r.conj())**2
    close(pointer,p)
    close(witnessed,(1-c)*mismatch)
    if broken:
        close(left,p*abs(r[-1])**2)
        close(F,1-p+p*(abs(np.vdot(r[1:],r[:-1]))**2+abs(r[-1])**4))
    else:
        close(F,1.)
        close(left,p)
    penalty=witnessed*abs(r[0])**2
    assert penalty<=1-F+1e-9
    return dict(K=L,p=p,c=c,divert=int(broken),receipt_left=left,pointer_left=pointer,
                mismatch=mismatch,unambiguous_mismatch=witnessed,return_F=F,
                missing_bound=penalty)


def main():
    rng=np.random.default_rng(54020)
    data=[]
    for L in (1,2,4,8,16,32,64,128):
        for kind,r in [("flat",np.ones(L+1)),("sine",np.sin(np.pi*np.arange(1,L+2)/(L+2))),
                       ("random",rng.normal(size=L+1)+1j*rng.normal(size=L+1))]:
            r=r/np.linalg.norm(r)
            for p in (.7,.23,1.):
                for c in (0.,.45,.9,.99,1.):
                    for broken in [False,True]:
                        data.append(dict(state=kind,**circuit(r,p,c,broken)))
    save("portwitness-data",data)
    print([q for q in data if q["state"]=="sine" and q["K"]==32 and q["p"]==.7 and q["c"]==.9 and q["divert"]])


if __name__=="__main__":
    main()
