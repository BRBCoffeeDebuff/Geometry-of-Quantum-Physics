"""Two unconditioned reference biases, unknown sorting probabilities and broken controls."""
from itertools import product
from math import sqrt, log, ceil
import numpy as np
from scipy.optimize import linprog
from join import save

Z,X,Y = np.array([[[1,0],[0,-1]],[[0,1],[1,0]],[[0,-1j],[1j,0]]],complex)
PAULI=np.stack([Z,X,Y])
P=.7
N=100_000
TOL=.005
I=np.eye(2)
H=np.array([[1,1],[1,-1.]])/sqrt(2)
# Columns are the actual system kets, conjugated in the projection amplitude.
AUX=np.array([[1,1],[1j,-1j]])/sqrt(2)


def mean(r):
    return np.trace(PAULI@(r@r.conj().T),axis1=-2,axis2=-1).real


def bloch(v):
    return np.array([np.vdot(v,g@v).real for g in PAULI])/np.vdot(v,v).real


def check(name,r):
    r=r/np.linalg.norm(r)
    m=mean(r)
    K=r.conj().T@(PAULI-m[:,None,None]*I)@r
    coeff=np.einsum("aij,bji->ab",K,PAULI).real/2
    def project(c):
        # A cross product avoids subtracting large numbers for a small branch.
        direction=np.cross(*c[:2])
        if np.linalg.norm(direction)<1.e-30:
            direction=np.linalg.svd(c[:2])[2][-1]
        direction/=np.linalg.norm(direction)
        return np.linalg.eigh(np.tensordot(direction,PAULI,axes=1))[1]

    direction=np.linalg.svd(coeff[:2])[2][-1]
    original=np.linalg.eigh(np.tensordot(direction,PAULI,axes=1))[1]
    first=max(np.max(abs(bloch(v)[:2]-m[:2])) for v in (r@original).T if np.linalg.norm(v)>1.e-13)
    # Trace is zero. Compute the diagonal by cross multiplication of the two column contributions.
    q=r.conj().T@PAULI@r
    w=(abs(r)**2).sum(axis=0)
    coeff[:,0]=(w[1]*q[:,0,0]-w[0]*q[:,1,1]).real/sum(w)
    basis=project(coeff)
    if name=="zero_second_column":
        basis=I
    branch=r@basis
    norm2=(abs(branch)**2).sum(axis=0)
    valid=norm2>1.e-26
    out=np.array([bloch(v) for v in branch.T[valid]])
    assert np.max(abs(out[:,:2]-m[:2])) < 1.e-9
    # Weights are not the column norms. Try both extremes and intermediate values.
    err=0.
    if valid.all():
        for weight in [0.,.11,.5,.71,1.]:
            estimate=np.array([weight,1-weight])@out
            err=max(err,np.max(abs(estimate[:2]-m[:2])))
        assert err<1.e-9
    s=np.linalg.svd(r,compute_uv=False)
    independent=""
    if s[-1]>1.e-5:
        # Reconstruct two target reference rays geometrically. Pull them back by R^{-1}.
        mz,mx=m[:2]
        my=sqrt(max(0.,1-mz**2-mx**2))
        states=np.array([[1+mz,1+mz],[mx+1j*my,mx-1j*my]])
        u=np.linalg.solve(r,states)
        u/=np.linalg.norm(u,axis=0)
        independent=max(abs(np.vdot(*u.T)),np.max(abs(np.sort(out[:,2])-[-my,my])))
        assert independent<1.e-9
    real=np.linalg.svd(coeff[:2,:2],compute_uv=False)[-1]
    triple=np.linalg.svd(coeff,compute_uv=False)[-1]
    if s[-1]>1.e-5:
        assert triple>0.
    return dict(source=name,seed=272000,small_singular=s[-1],low_norm2=norm2.min(),
                branches=int(valid.sum()),z=m[0],x=m[1],y=m[2],z_x_error=err,
                first_attempt=first,third_spread=np.ptp(out[:,2]),independent_error=independent,
                real_residual=real,three_residual=triple)


def matrices():
    rng=np.random.default_rng(272000)
    rows=[check("diagonal",np.diag([sqrt(P),sqrt(1-P)])),
          check("real",np.array([[1.,.2],[.4,1.]])),
          check("nonreal",np.array([[1.,.2j],[.4+.5j,1.]])),
          check("near",np.diag([1.,1.e-8])),
          check("small_branch",np.array([[1.,0.],[1j,2.e-5]])),
          check("product",np.diag([1.,0.])),
          check("zero_second_column",np.array([[1.,0.],[1j,0.]]))]
    for i in range(256):
        r=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        rows.append(check(str(i),r))
    save("reference-bases",rows)


def gaps():
    rows=[]
    for p in [P,0.,.25,.5,.95,1.]:
        for power,m in product([1,2],[0.,.02,.1,.3,.5]):
            goal=p**power
            low,high=(1-m)*p,(1-m)*p+m
            # Minimize h with |w-y| <= h, |w-goal| <= h. y is unknown in [low,high].
            ans=linprog([0,0,1],A_ub=[[1,-1,-1],[-1,1,-1],[1,0,-1],[-1,0,-1]],
                        b_ub=[0,0,goal,-goal],bounds=[(0,1),(low,high),(0,1)],method="highs")
            gap=max(0.,low-goal)/2
            assert ans.success and abs(ans.fun-gap)<1.e-10
            rows.append(dict(p=p,power=power,missing_aux=m,low=low,high=high,
                             meter_mix=goal,path_weight=(max(low,goal)+goal)/2,
                             min_gap=gap,by_lp=ans.fun))
    save("reference-gaps",rows)


def theory(mode,tag,system):
    # Row sign + means a path 0 or the sum. Column + means A on M or first sort on Y.
    if mode=="quantum":
        u=I if tag=="Z" else H
        v=I if system=="M" else AUX
        return abs(u.conj().T@np.diag([sqrt(P),sqrt(1-P)])@v.conj())**2
    if system=="Y":
        p=P if mode!="reverse_mismatch" else P**2
        t=p if tag=="Z" else .5
        return np.outer([t,1-t],[.5,.5])
    if tag=="X":
        a=P**2 if mode!="forward_mismatch" else P
        return np.outer([.5,.5],[a,1-a])
    w={"balanced_violation":(P+P**2)/2,"reverse_mismatch":P**2,
       "forward_mismatch":P,"hide_on_wave":P**2,"hide_on_tag":P}[mode]
    return np.diag([w,1-w])


def rate_gap(zm,xm,zy):
    return zy[0].sum()-zm[0].sum(),zm[:,0].sum()-xm[:,0].sum()


def counts():
    rng=np.random.default_rng(272001)
    raw,summary=[],[]
    for mode,loss in product(["quantum","balanced_violation","hide_on_wave","hide_on_tag",
                              "reverse_mismatch","forward_mismatch"],[0.,.02]):
        rows={}
        for tag,system in product(["Z","X"],["M","Y"]):
            joint=theory(mode,tag,system)
            assert np.isclose(joint.sum(),1)
            k=rng.choice(4,N,p=joint.ravel())
            a,b=k//2,k%2
            a[rng.random(N)<loss]=2
            b[rng.random(N)<loss]=2
            for n in [N//2,N]:
                hist=np.bincount(3*a[:n]+b[:n],minlength=9).reshape(3,3)
                assert hist.sum()==n
                rows[tag+system,n]=hist/n
                for i,j in product(range(3),repeat=2):
                    raw.append(dict(seed=272001,mode=mode,loss=loss,tag=tag,wave=system,n=n,
                                    tag_cell=i,wave_cell=j,count=hist[i,j]))
        for n in [N//2,N]:
            zm,xm,zy,xy=[rows[k,n] for k in ("ZM","XM","ZY","XY")]
            d1,d2=rate_gap(zm,xm,zy)
            ideal=rate_gap(*[theory(mode,*k) for k in ("ZM","XM","ZY")])
            summary.append(dict(mode=mode,loss=loss,n=n,expected_tag=(1-loss)*ideal[0],
                                expected_wave=(1-loss)*ideal[1],tag_gap=d1,wave_gap=d2,
                                other_tag=xm[0].sum()-xy[0].sum(),other_wave=zy[:,0].sum()-xy[:,0].sum(),
                                max_gap=max(d1,d2),threshold=TOL+sqrt(log(200)/n)))
    save("reference-cells",raw)
    save("reference-trials",summary)
    save("reference-power",[dict(loss=e,alternative=(1-e)*P*(1-P)/2,
        n_per_setting=ceil(((sqrt(log(200))+sqrt(log(20)))/((1-e)*P*(1-P)/2-2*TOL))**2))
        for e in [0.,.02]])


if __name__=="__main__":
    matrices()
    gaps()
    counts()
