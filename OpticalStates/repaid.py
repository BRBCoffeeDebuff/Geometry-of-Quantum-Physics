"""Coherent cyclic transfer twice. No classical feedback or postselection."""
import numpy as np
from common import save


def tables(L,d):
    # Source sees j and logical i, plus one fresh energy step.
    # Field record (number, mode). No logical label on vacuum.
    source={}
    for j in range(L):
        for i in range(d):
            a=(j+1)%L if i==0 else j
            n=j+1-a
            source[j,i]=(a,n,i if n==1 else 0)
    # Receiver uses only its level and field, independently specified inverse.
    reader={}
    for b in range(L):
        for i in range(1,d):
            reader[b,1,i]=(b,i,1)
        if b>0:
            reader[b,0,0]=(b-1,0,1)
        else:
            reader[0,L,0]=(L-1,0,1)
    assert len(set(source.values()))==len(source)==d*L
    assert len(set(reader.values()))==len(reader)==d*L
    for (b,n,_),(c,_,w) in reader.items():
        assert b+n==c+w
    return source,reader


def propagate(L,d,phase):
    S,D=tables(L,d)
    # amplitudes indexed by reference, logical output, and two store energies.
    init=np.fliplr(np.eye(L))/np.sqrt(L)
    bell=np.eye(d)/np.sqrt(d)
    state=init[None,None,:,:].astype(complex)
    target=state.copy()
    hist=np.zeros(L+1)
    for turn in range(2):
        size=len(state)*d
        new=np.zeros((size,size,L,L),complex)
        for x,y,a,b in zip(*np.nonzero(state)):
            for i in range(d):
                aa,n,m=S[a,i]
                bb,out,w=D[b,n,m]
                assert a+1==aa+n and w==1
                z=state[x,y,a,b]*bell[i,i]
                if turn==0:
                    hist[n]+=abs(z)**2
                    z*=np.exp(1j*n*phase)
                new[d*x+i,d*y+out,aa,bb]+=z
        state=new
        target=np.kron(target.transpose(2,3,0,1),bell).transpose(2,3,0,1)
        assert abs(np.linalg.norm(state)-1)<1e-9
        if turn==0:
            first=abs(np.vdot(target,state))**2
    return hist,first,abs(np.vdot(target,state))**2


def rank_tests(rng):
    rows=[]
    for d in [2,3,5]:
        for r in range(1,9):
            weights=rng.dirichlet(np.full(r,.8))*.4
            # Unnormalized target in the lowest local energy.
            X=np.kron(np.diag(np.sqrt(weights)),np.eye(d)/np.sqrt(d))
            s=np.linalg.svd(X,compute_uv=False)
            cap=sum(sorted(np.repeat(weights/d,d),reverse=True)[:r])
            assert abs(s[:r]@s[:r]-cap)<1e-10
            best=0
            for _ in range(128):
                Q=np.linalg.qr(rng.normal(size=(d*r,r))+1j*rng.normal(size=(d*r,r)))[0]
                best=max(best,np.linalg.norm(Q.conj().T@X)**2)
            assert best<=cap+1e-9 and cap<.4
            rows.append(dict(d=d,rank=r,weight=.4,captured=cap,missing=.4-cap,best_random=best))
    return rows


def main():
    data=[]
    paths=[]
    for d in [2,3]:
        for L in [2,3,5,8,13,32]:
            h,f,g=propagate(L,d,0)
            assert abs(f-1)+abs(g-1)<1e-9 and abs(h@np.arange(L+1)-1)<1e-9
            # Modulo L+1 random gradient exactly dephases all occupied numbers.
            avg=np.mean([propagate(L,d,2*np.pi*k/(L+1))[1] for k in range(L+1)])
            assert abs(avg-h@h)<1e-9
            assert abs(h[0]-(L-1)/(d*L))<1e-9
            # Local phase shift after return, equal marginal states, orthogonal joint state.
            psi=np.fliplr(np.eye(L))/np.sqrt(L)
            alt=np.exp(2j*np.pi*np.arange(L)/L)[:,None]*psi
            assert abs(np.vdot(psi,alt))<1e-9
            assert np.max(abs(alt@alt.conj().T-psi@psi.T))<1e-9
            assert np.max(abs(alt.conj().T@alt-psi.T@psi))<1e-9
            data.append(dict(d=d,L=L,vacuum=h[0],one=h[1],bright=h[L],receipt=1,
                             first=f,twice=g,phase_averaged=avg,penalty=(d-1)/(d*L)))
            S,D=tables(L,d)
            for (j,i),(a,n,m) in S.items():
                b=L-1-j
                bb,out,w=D[b,n,m]
                paths.append(dict(d=d,L=L,input=i,source_before=j,receiver_before=b,
                                  number=n,mode=m,source_after=a,receiver_after=bb,
                                  output=out,deposit=w,weight=1/(d*L)))
    save("repaid-data",data)
    save("repaid-branches",paths)
    save("repaid-rank",rank_tests(np.random.default_rng(54013)))
    print(data[0],data[3])


if __name__=="__main__":
    main()
