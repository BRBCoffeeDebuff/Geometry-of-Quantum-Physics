"""Note 24A. Test the tangent space and gate closure without assuming a joint PSD state cone."""
from pathlib import Path
import csv
from itertools import product
import numpy as np
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parent
SEED = 240001
TOL = 1e-10
DIMS = [(2,2), (2,3), (3,3), (3,4)]
kron = np.kron


def write(path,header,rows):
    with (ROOT/path).open('w') as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def projector(x):
    return np.outer(x,x.conj())


def adj(a):
    return a.conj().swapaxes(-1,-2)


def haar(n,rng):
    q,r=np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))
    v=np.diag(r)
    return q*(v/abs(v))


def basis(n):
    mats=[np.eye(n)/np.sqrt(n)]
    for j in range(1,n):
        mats.append(np.diag([1]*j+[-j]+[0]*(n-j-1))/np.sqrt(j*(j+1)))
        for i in range(j):
            a=np.zeros((n,n))
            a[i,j]=1/np.sqrt(2)
            mats.extend((a+a.T,1j*(a.T-a)))
    B=np.array(mats,dtype=complex)
    assert np.max(abs(coords(B,B)-np.eye(n*n)))<TOL
    return B


def coords(B,mats):
    vals=np.einsum('abc,...cb->...a',B,mats)
    assert np.max(abs(vals.imag))<TOL
    return vals.real


def parts(n):
    z=np.zeros((n,n))
    z[0,0],z[1,1]=1.,-1.
    x=np.zeros_like(z)
    x[0,1]=x[1,0]=1.
    return x,z


def dj(B,h):
    d=coords(B,-1j*(h@B-B@h)).T
    j=coords(B,.5*(h@B+B@h)).T
    return d,j


def local_zero_tests():
    rng=np.random.default_rng(SEED)
    rows=[]
    for n in [2,3,4]:
        B=basis(n)
        rows_orth=[]
        # A data row pairs input and output coordinates of an otherwise arbitrary linear map.
        for _ in range(4*n**4):
            Q=haar(n,rng)
            v=coords(B,projector(Q[:,0]))
            w=coords(B,projector(Q[:,1]))
            rows_orth.append(np.outer(w,v).ravel())
        M=np.array(rows_orth)
        _,s,V=np.linalg.svd(M,full_matrices=False)
        r=int(sum(s>s[0]*1e-9))
        known=np.stack([a.ravel() for i,H in enumerate(B) for a in dj(B,H)[int(i==0):]])
        U=np.linalg.qr(known.T)[0]
        residue=np.max(abs(V[r:]-V[r:]@U@U.T))
        assert n**4-r==2*n*n-1 and residue<TOL
        rows.append([n,len(M),r,n**4-r,s[r-1],s[r],residue])
    write('tangent.csv','dim constraints rank nullity last_nonzero first_zero span_error',rows)
    print('Tangent test',rows)


def transpose_on(M,dims,which):
    # Preserve a leading probe index if present.
    m=len(dims)
    axes=list(range(2*m))
    for k in which:
        axes[k],axes[m+k]=axes[m+k],axes[k]
    T=M.reshape((-1,)+tuple(dims)*2)
    return T.transpose([0]+[j+1 for j in axes]).reshape(M.shape)


def fixed_gate_test():
    rng=np.random.default_rng(SEED+1)
    rows=[]
    for m,n in DIMS:
        N=m*n
        B=basis(N)
        # Evaluating each real generator on two full generic Hermitian probes.
        # These need not be physical inputs. This is a rank lower bound on the maps.
        probes=np.einsum('pa,aij->pij',rng.normal(size=(2,N*N)),B)
        A,C=basis(m),basis(n)
        x,z=parts(m)
        _,w=parts(n)
        U=expm(-1j*np.pi/4*kron(z,w))
        local=[kron(a,np.eye(n)) for a in A[1:]]+[kron(np.eye(m),b) for b in C[1:]]
        h=kron(x,np.eye(n))
        for label,which,gate in [('identity',[],np.eye(N)),('pulse',[],U),
                                  ('reflected',[0],U),('transpose_pulse',[0,1],U)]:
            # G = T_selected after Ad_gate for transpose_pulse. For reflected, G =
            # T_A Ad_gate T_A. Both implementations below use their actual inverse.
            def T(p):
                return transpose_on(p,[m,n],which)
            def before(p):
                return T(p) if label=='reflected' else p
            def forward(p):
                return T(gate@before(p)@adj(gate))
            def backward(p):
                return before(adj(gate)@T(p)@gate)
            inv=np.max(abs(backward(forward(probes))-probes))
            def D(H,P):
                return -1j*(H@P-P@H)
            def unit(y):
                y=coords(B,y).ravel()
                return y/np.linalg.norm(y)
            cols=[unit(D(l,probes)) for l in local]
            # Only composition with local conjugations and real span. No Lie closure needed.
            for _ in range(3*N*N):
                R=kron(haar(m,rng),haar(n,rng))
                tmp=backward(adj(R)@probes@R)
                cols.append(unit(R@forward(D(h,tmp))@adj(R)))
            s=np.linalg.svd(cols,compute_uv=False)
            r=int(sum(s>1e-9))
            expected=len(local) if label=='identity' else N*N-1
            assert r==expected and inv<TOL
            rows.append([m,n,label,len(cols),r,s[r-1],s[r],inv])
        if m==n:
            S=np.eye(N).reshape(m,n,m,n).transpose(1,0,2,3).reshape(N,N)
            p,q=projector(haar(m,rng)[:,0]),projector(haar(n,rng)[:,0])
            assert np.max(abs(S@kron(p,q)@S.T-kron(q,p)))<TOL
    write('contacts.csv','m n gate probes span last_nonzero first_zero inverse_error',rows)
    print('Single gate ranks:',[r[4] for r in rows])


def phases():
    rng=np.random.default_rng(SEED+2)
    rows=[]
    for m,n in DIMS:
        A,B=basis(m),basis(n)
        _,z=parts(m)
        _,w=parts(n)
        dims=[m,n]
        realB=np.stack([kron(a,b) for a in A for b in B])
        da,ja=dj(A,z)
        db,jb=dj(B,w)
        a,b=haar(m,rng),haar(n,rng)
        p,q=projector(a[:,0]),projector(b[:,0])
        start=kron(p,q)
        vx,vy=[np.eye(d)[:2] for d in dims]
        plus=lambda v: (v[0]+v[1])/np.sqrt(2)
        minus=lambda v: (v[0]-v[1])/np.sqrt(2)
        pp=projector(kron(plus(vx),plus(vy)))
        pm=projector(kron(plus(vx),minus(vy)))
        mp=projector(kron(minus(vx),plus(vy)))
        for beta in [1.,.7,-1.,0.,3.]:
            G=kron(da,jb)+beta*kron(ja,db)
            for t in [0.,.13,np.pi/4,np.pi/2,np.pi]:
                O=expm(t*G)
                def run(rho):
                    return np.einsum('a,aij->ij',O@coords(realB,rho),realB)
                out=run(pp)
                vals=[np.trace(r@out).real for r in (pm,mp)]
                pred=(np.cos(2*t)-np.cos(2*t*beta))/4
                assert max(abs(vals[0]-pred),abs(vals[1]+pred))<TOL
                # Independent entrywise evolution in the Z basis on an arbitrary input.
                zz,ww=z.diagonal(),w.diagonal()
                dz,sw=np.subtract.outer(zz,zz),np.add.outer(ww,ww)
                sz,dw=np.add.outer(zz,zz),np.subtract.outer(ww,ww)
                mask=np.exp(-.5j*t*(kron(dz,sw)+beta*kron(sz,dw)))
                err=np.max(abs(run(start)-start*mask))
                if abs(beta)==1:
                    # For beta=-1 use partial transpose on B.
                    def reflect(P):
                        return transpose_on(P,dims,[1]) if beta<0 else P
                    U=expm(-1j*t*kron(z,w))
                    err=max(err,np.max(abs(run(start)-reflect(U@reflect(start)@adj(U)))))
                assert err<TOL and abs(np.trace(out)-1)<TOL
                rows.append([m,n,beta,t,*vals,pred,err])
    write('imbalance.csv','m n beta time plus_minus minus_plus prediction max_error',rows)
    print('Imbalance max error',max(r[-1] for r in rows))


def graph_checks():
    # Three qubits. Edge 02 makes the equal pair, 01 and 12 implement its analyzer.
    X,Z=parts(2)
    H=(X+Z)/np.sqrt(2)
    CNOT=np.eye(4)[[0,1,3,2]]
    SW=np.eye(4)[[0,2,1,3]]
    maker=CNOT@kron(H,np.eye(2))
    # Flip both the sign and the bit on the second qubit to prepare the antisymmetric pair.
    target=kron(np.eye(2),X@Z)@maker
    def embed(U,i,j):
        axes=[i,j,3-i-j]
        R=np.eye(8).reshape(2,2,2,8).transpose(*axes,3).reshape(8,8)
        return R.T@kron(U,np.eye(2))@R
    def act(rho,U,i,j,twist):
        rev=[i] if twist else []
        rotate=lambda x: transpose_on(x,[2,2,2],rev)
        V=embed(U,i,j)
        return rotate(V@rotate(rho)@adj(V))
    rows=[]
    for s01,s12,s02 in product((0,1),repeat=3):
        W=act(np.diag([1.]+[0.]*7),maker,0,2,s02)
        W=act(W,SW,0,1,s01)
        W=act(W,adj(target),1,2,s12)
        parity=s01^s12^s02
        assert abs(W[0,0]+parity*.5)<TOL
        rows.append([s01,s12,s02,parity,W[0,0]])
    write('cycle.csv','flip01 flip12 flip02 odd all_zero',rows)
    print('Three-site loop:',rows)


if __name__=='__main__':
    local_zero_tests()
    fixed_gate_test()
    phases()
    graph_checks()
