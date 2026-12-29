"""Recover occupied-input transitions from phase averaged one-input waves."""
from math import factorial,prod,sqrt,ceil,log,pi
from itertools import product
import numpy as np
from scipy.linalg import qr
from reverse import basis,design,sign,optical
from common import save


def weights(v,p):
    n = sum(v[0])
    e = np.array(v)
    coeff = np.array([factorial(n)/prod(factorial(k) for k in y) for y in v])
    return np.prod(np.asarray(p)[...,None,:]**e,axis=-1)*coeff


def average(U,v,p,L,shift=0.):
    # Compute by propagating ONE classical input through the completed device.
    idx = np.flatnonzero(np.asarray(p)>0)
    m = len(idx)-1
    arr = np.array(list(product(range(L),repeat=m)),dtype=float).reshape(-1,m) if m else np.empty((1,0))
    z = np.tile(np.sqrt(p),(len(arr),1)).astype(complex)
    z[:,idx[1:]] *= np.exp(1j*(shift+arr*(2*pi/L)))
    I = abs(z@U.T)**2
    assert np.max(abs(I.sum(axis=1)-1))<1e-10
    return weights(v,I).mean(axis=0)


def analyze(d,n,U):
    v,D,pure,W = design(d,n)
    ps = np.array(v)/n
    A = weights(v,ps)
    B = np.stack([average(U,v,p,n+1) for p in ps])
    recovered = np.linalg.solve(A,B).T
    true = optical(U,n)
    err = np.max(abs(recovered-true))
    assert err<1e-9
    r = W.shape[1]
    F = np.flatnonzero(ps[:,-1]==0)
    P = A[F]@W
    ids,cond,defect,residual = "",0,0,0
    if r:
        assert np.linalg.matrix_rank(P,tol=1e-10)==r
        order = qr(P.T,pivoting=True)[2][:r]
        idx = F[order]
        ids = " ".join("".join(map(str,v[j])) for j in idx)
        C = P[order]
        cond = np.linalg.cond(C)
        # Simulate recovering the residual matrix about a shifted reference.
        fake = true+.0001*W@W.T
        residual = np.linalg.solve(C,(B[idx]-A[idx]@fake.T)@W)
        residual = np.max(abs(fake+W@residual.T@W.T-true))
        assert residual<1e-9
        a = np.linalg.svd(C[:-1],full_matrices=True)[2][-1]
        h = W@a
        defect = np.max(abs((C[:-1]@a)),initial=0.)
        assert defect<1e-9 and abs(A[idx[-1]]@h)>1e-9
    return dict(modes=d,total=n,states=len(v),rank_all=np.linalg.matrix_rank(A),
                conditioning=np.linalg.cond(A),max_full_error=err,settings=r,
                selected_compositions=ids,restricted_conditioning=cond,
                max_restricted_error=residual,one_short_null_residual=defect)


def main():
    rows = []
    for d,N in [(2,2),(3,4),(4,3)]:
        U = np.array([[1,1],[1,-1]])/sqrt(2) if d==2 else np.eye(d)+(1j-1)*np.ones((d,d))/d
        for n in range(1,N+1):
            rows.append(analyze(d,n,U))
    save("scramble-rank",rows)
    U = np.eye(3)+(1j-1)*np.ones((3,3))/3
    v = basis(3,3)
    h = np.array(list(map(sign,v)))
    T = optical(U,3)
    altered = T+2/81*np.outer(h,h)
    p0 = (3+sqrt(3))/6
    controls = {"chosen":[p0,1-p0,0],"equal":[.5,.5,0],"held":[.55,.30,.15],
                "center":[1/3]*3,"one":[1,0,0],"two_thirds":[2/3,1/3,0]}
    rows,settings = [],[]
    for key,p in controls.items():
        m = weights(v,p)
        by_wave = average(U,v,p,4)
        extra = average(U,v,p,24)
        assert np.max(abs(by_wave-T@m))<1e-9 and np.max(abs(by_wave-extra))<1e-9
        delta = h@(altered@m-by_wave)
        a,b,c = p
        assert abs(delta-4/9*(a-b)*(a-c)*(b-c))<1e-9
        rows.append(dict(case=key,a=a,b=b,c=c,wave=h@by_wave,sharp=h@T@m,
                         rival=h@altered@m,contrast=delta,
                         full_error=np.max(abs(by_wave-T@m))))
        if key in ("chosen","equal","two_thirds"):
            # Fourier harmonics above order three vanish. A denser grid is a cross-check.
            for L in [1,2,3,4,8,64]:
                for shift in [0,.37]:
                    obs = average(U,v,p,L,shift)
                    settings.append(dict(case=key,phases=L,shift=shift,mean=h@obs,
                                         bias=h@(obs-by_wave),tv=np.linalg.norm(obs-by_wave,1)/2))
                    if L>=4:
                        assert np.max(abs(obs-by_wave))<1e-9
    save("scramble-data",rows)
    save("scramble-phases",settings)
    # Independent dense simplex grid. No particle transition table is used for the geometric weight.
    grid = []
    for M in [12,48,192,768]:
        i,j = np.triu_indices(M+1)
        P = np.column_stack([i,j-i,M-j])/M
        a = weights(v,P)@h
        best = np.max(abs(a))
        assert best<=sqrt(3)/6+1e-10
        grid.append(dict(subdivisions=M,points=len(P),max_contrast=4*best/27,
                         error=4/27*(sqrt(3)/6-best)))
    save("scramble-grid",grid)
    delta = rows[0]["contrast"]
    assert abs(delta-2*sqrt(3)/81)<1e-9
    n = ceil(4*log(100)/(delta/2-.004)**2)
    save("scramble-test",[dict(gap=delta,boundary=delta/2,bias_each=.002,
                               risk=.01,n_each=n,total=2*n)])
    # Binary hidden labels. The split sharp input has distinguishability v=0 vs v=1.
    H = np.array([[1,1],[1,-1]])/sqrt(2)
    bb = basis(2,2)
    ref = average(H,bb,[.5,.5],3)
    st = optical(H,2)
    alt = st.copy()
    alt[:,1]=[.25,.5,.25]
    mix = weights(bb,[.5,.5])
    assert np.max(abs(st@mix-ref))<1e-9
    assert abs((alt@mix-ref)[1]-.25)<1e-9
    save("scramble-label",[dict(left=y[0],random_phase=ref[i],matched=(st@mix)[i],
                                hidden=(alt@mix)[i]) for i,y in enumerate(bb)])


if __name__=="__main__":
    main()
