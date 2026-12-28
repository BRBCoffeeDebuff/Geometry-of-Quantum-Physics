"""Finite majority calibration, exact matrix experiments independent of polynomial proof."""
from math import pi,sqrt,cos,sin,log,ceil
import numpy as np
from scipy.special import roots_legendre
from majority import operators
from regions import save

TOL=1.e-10
ID2=np.eye(2)
PAULI=2*operators(1)


def rule(order):
    z,w=roots_legendre(order)
    # Opposite points are equivalent for matching. Keep one half already paired.
    v=[]
    for height,wt in zip(z,w):
        for i in range(order):
            angle=i*pi/order
            rho=sqrt(1-height*height)
            v.append([rho*cos(angle),rho*sin(angle),height,wt/(2*order)])
    return np.array(v)


def simple(directions):
    x=np.array(directions,dtype=float)
    return np.c_[x/np.linalg.norm(x,axis=1)[:,None],np.ones(len(x))/len(x)]


def grids():
    gold=(1+sqrt(5))/2
    ico=simple([np.roll([0.,1.,sgn*gold],i) for i in range(3) for sgn in [1,-1]])
    shifted=rule(9)
    # Drift toward the north along each local meridian by at most 0.1 degree.
    for i,row in enumerate(shifted):
        v=row[:3].copy()
        tangent=np.array([0.,0.,1.])-v[2]*v
        theta=pi/1800*(.5+.5*sin(7*i))
        row[:3]=cos(theta)*v+sin(theta)*tangent/np.linalg.norm(tangent)
    return dict(one=simple([[0,0,1]]),cartesian=simple(np.eye(3)),
                tetra=simple([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]),
                ico=ico,grid25=rule(5),grid81=rule(9),drift=shifted)


def pauli(v):
    return np.einsum('i,ijk->jk',v,PAULI)


def sign(n,v):
    A=np.einsum('i,ijk->jk',v,operators(n))
    w,q=np.linalg.eigh(A)
    assert min(abs(w))>.49
    return (q*np.sign(w))@q.conj().T


def average(n,points):
    result=np.eye(2*(n+1),dtype=complex)
    assert abs(points[:,3].sum()-1)<TOL
    for point in points:
        v=point[:3]
        assert abs(v@v-1)<TOL
        result+=point[3]*np.kron(pauli(v),sign(n,v))
    return result/2


def spin_product(n):
    return sum(np.kron(x,y) for x,y in zip(PAULI,operators(n)))


def analytic(n):
    j=n/2
    return .5*np.eye(2*n+2)+(.5*(j+.5)/(2*j*(j+1)))*spin_product(n)


def low(n):
    # Uniform state on the j-1/2 sector coupled to the reference spin.
    j=n/2
    return (j*np.eye(2*n+2)-spin_product(n))/((n+1)*n)


def counterexample(n,F):
    # Simultaneous spin reversal preserves the failure operator and removes the
    # reference Bloch vector. This constructs a legitimate channel Choi state.
    u=np.linalg.eigh(F)[1][:,0]
    def reverse(k):
        return np.fliplr(np.diag((-1.)**np.arange(k+1)))
    y=np.kron(reverse(1),reverse(n))@u.conj()
    state=(np.outer(u,u.conj())+np.outer(y,y.conj()))/2
    ref=np.trace(state.reshape(2,n+1,2,n+1),axis1=1,axis2=3)
    err=np.trace(state@F).real
    assert abs(err-np.linalg.eigvalsh(F)[0])<TOL
    assert np.max(abs(ref-ID2/2))<TOL
    return err


def spectra():
    data=[]
    designs=grids()
    save("sphere-axes",[dict(axis=i+1,x=x,y=y,z=z,weight=w)
         for i,(x,y,z,w) in enumerate(designs['grid81'])])
    for n in (1,3,5,7,9,11,13,15,17,19,23,31,41,63,85):
        target=analytic(n)
        pred=(n-1)/(4*n)
        state=low(n)
        assert abs(np.trace(state)-1)<TOL and np.linalg.eigvalsh(state).min()>-TOL
        assert max(abs(np.trace(state.reshape(2,n+1,2,n+1),axis1=1,axis2=3)-ID2/2).ravel())<TOL
        for name,points in designs.items():
            F=average(n,points)
            ev=np.linalg.eigvalsh(F)
            gap=ev[int(n==1)]  # exclude the reference singlet, even on an incomplete grid
            discrepancy=np.linalg.norm(F-target,ord=2)
            assert abs(np.trace(state@F).real-pred)<TOL
            if name=='grid81':
                if n<=15: assert discrepancy<TOL
                assert gap>=1/6-TOL
            if name=='drift':
                assert gap>=1/6-16*pi/1800-TOL
            if name=='ico' and n<=3: assert discrepancy<TOL
            witness=counterexample(n,F) if n>1 else ""
            product=.5*np.trace(F.reshape(2,n+1,2,n+1)[:,0,:,0]).real
            assert abs(product-.5)<TOL
            data.append(dict(n=n,rule=name,axes=len(points),gap=gap,achieved=witness,
                  uniform=2/3 if n==1 else pred,operator_error=discrepancy,
                  cloner_error=np.trace(state@F).real,polarized_error=product))
    save("sphere-gaps",data)
    for name in designs:
        row=min((r for r in data if r['rule']==name),key=lambda x:x['gap'])
        print(name,row['n'],row['gap'])


def law(fraction,u,v):
    # Direct Born probabilities on the optimal bad state and the reference singlet.
    rates=np.empty((2,2))
    for i,s in enumerate((1,-1)):
        for j,t in enumerate((1,-1)):
            a=(ID2+s*pauli(u))/2
            total=0.
            for n,w in [(1,1-fraction),(3,fraction)]:
                b=(np.eye(n+1)+t*sign(n,v))/2
                total+=w*np.trace(low(n)@np.kron(a,b)).real
            rates[i,j]=total
    assert np.max(abs(rates.sum(1)-.5))<TOL and np.max(abs(rates.sum(0)-.5))<TOL
    assert np.min(rates)>-TOL
    assert abs(np.trace(rates)-(.5+(.5*fraction/3-.5)*np.dot(u,v)))<TOL
    rates=np.maximum(0.,rates)
    rates[rates<TOL]=0.
    return rates/rates.sum()


def sampling():
    seed=262400
    rng=np.random.default_rng(seed)
    n=20000
    bias=.001
    radius=sqrt(log(200)/(2*n))+bias
    target=.1/6
    rows,settings,check=[],[],[]
    scheme=rule(9)
    for frac in (0.,.1):
        # Weighted axis probabilities. Retain nonmatches and all settings.
        samples=rng.multinomial(n,scheme[:,3])
        total=np.zeros(4,dtype=int)
        for index,(axis,k) in enumerate(zip(scheme,samples)):
            v=axis[:3]
            p=law(frac,v,v).ravel()
            hits=rng.multinomial(k,p)
            total+=hits
            settings.append(dict(fraction=frac,axis=index+1,n=k,pp=hits[0],pm=hits[1],
                                 mp=hits[2],mm=hits[3]))
        obs=(total[0]+total[3])/n
        rows.append(dict(fraction=frac,n=n,seed=seed,pp=total[0],pm=total[1],
                  mp=total[2],mm=total[3],predicted=frac/6,observed=obs,
                  radius=radius,outside_upper=min(1.,6*(obs+radius)),
                  sufficient_n=ceil(log(200)/(2*(target/2-bias)**2))))
        for left in (0,2):
            for right in (0,2):
                p=law(frac,np.eye(3)[left],np.eye(3)[right]).ravel()
                hits=rng.multinomial(n,p)
                check.append(dict(fraction=frac,seed=seed,left=left,right=right,n=n,
                       pp=hits[0],pm=hits[1],mp=hits[2],mm=hits[3],
                       left_plus=(hits[0]+hits[1])/n,right_plus=(hits[0]+hits[2])/n))
    save("sphere-counts",rows)
    save("sphere-by-axis",settings)
    save("sphere-local",check)
    print(rows)


if __name__=="__main__":
    spectra()
    sampling()
