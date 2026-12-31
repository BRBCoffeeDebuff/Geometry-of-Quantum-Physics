"""Independent clocks, sector decoding and a correlated control."""
import numpy as np
from scipy.linalg import eigh
from common import save


def clock(L,M):
    # Rayleigh matrix. Add coincident edges when L=2.
    G=np.zeros((M+1,M+1))
    for j in range(M+1):
        if j+1<=M:
            G[j,j+1]+=(L-1)/(2*L)
        if j+L-1<=M:
            G[j,j+L-1]+=1/(2*L)
    G+=G.T.copy()
    vals,vec=eigh(G)
    r=abs(vec[:,-1])
    # Independent Perron bounds from row sums after diagonal scaling.
    quot=(G@r)/r
    assert np.ptp(quot)<1e-7 and quot.min()-1e-9<=vals[-1]<=quot.max()+1e-9
    return r,(1+vals[-1])/2


def sectors(L,token,phased=True,one=False):
    # Propagate two logical basis states. Group by received total energy,
    # keeping optical mode and clock index in each column.
    weights=[(1,(1,1))] if one else [(L-1,(0,1)),(1,(L,1))]
    result=0
    for copies,n in weights:
        groups={}
        for i,number in enumerate(n):
            for j,z in enumerate(token):
                groups.setdefault(j+number,np.zeros((2,2),complex))[i,i]=z
        for K in groups.values():
            u,s,v=np.linalg.svd(K)
            inverse=v.conj().T@u.conj().T if phased else np.eye(2)
            # Bell overlap direct, with a physical completion at empty columns.
            result+=copies*abs(np.trace(inverse@K))**2/4
            if phased:
                assert abs(abs(np.trace(inverse@K))-s.sum())<1e-10
    return result/sum(t[0] for t in weights)


def shared(L):
    # Prepare total energy L, source k, receiver L-k.
    A=np.zeros((L,4,L,2))
    n=[0,1,1,L]
    for k in range(1,L+1):
        A[k if k<L else 0,0 if k<L else 3,L-k,0]=1/np.sqrt(L)
        A[k-1,1 if k==1 else 2,L-k,1]=1/np.sqrt(L)
    F=0.
    for b in range(L):
        points=np.argwhere(A[b])
        assert len(points)==2 and all(n[i]+j==L-b for i,j,_ in points)
        # Receiver learns b from the total, without reading the logical index.
        block=A[b].reshape(-1,2)
        u,s,v=np.linalg.svd(block,full_matrices=False)
        F+=abs(np.trace(v.T@u.T@block))**2/4
    assert abs(F-1)<1e-9
    return F


def main():
    data=[]
    check=[]
    rng=np.random.default_rng(54011)
    for L in [2,3,5,8,13]:
        joint=shared(L)
        for M in [0,1,2,4,7,8,16,23,32,64,127,255,511]:
            r,opt=clock(L,M)
            sine=np.sin(np.arange(1,M+2)*np.pi/(M+2))
            sine/=np.linalg.norm(sine)
            uniform=np.ones(M+1)/np.sqrt(M+1)
            known=r*np.exp(2j*np.pi*rng.random(M+1))
            direct=sectors(L,known)
            standard=sectors(L,sine)
            flat=sectors(L,uniform)
            assert max(abs(opt-direct),abs(sectors(L,known,one=True)-1))<1e-9
            assert max(standard,flat)<=opt+1e-9
            if L==2:
                assert abs(opt-standard)<1e-9 and abs(flat-(1-1/(2*M+2)))<1e-9
            # A phase gradient averaged on the L roots removes both coherences.
            blind=np.mean([sectors(L,r*np.exp(2j*np.pi*j*np.arange(M+1)/L),False)
                           for j in range(L)])
            assert abs(blind-.5)<1e-9
            data.append(dict(L=L,M=M,optimal=opt,uniform=flat,sine=standard,
                             recovered=direct,scrambled=blind,shared_at_M_L_minus_one=joint,
                             scaled=(1-opt)*(M+2)**2*4/((L-1)*np.pi**2)))
            if (L,M) in [(2,7),(8,7),(8,16),(13,23)]:
                for j,x in enumerate(r):
                    check.append(dict(L=L,M=M,j=j,amplitude=x,sine=sine[j]))
    save("clockreader-data",data)
    save("clockreader-states",check)
    print([v for v in data if v["L"]==8 and v["M"] in (7,16)])


if __name__=="__main__":
    main()
