"""38X. Signed receiver energies and dynamical access at a spectator degeneracy."""
from itertools import product
from math import pi,ceil,log,exp
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from common import save


def three(t):
    return np.array([[1.,.5-t,.5+t],[.5-t,1.,.5+t],[.5+t,.5+t,1.]])


def lattice():
    rows=[]
    for m in range(2,9):
        h=m if m%2 else m-1
        s=np.zeros(m,dtype=int)
        s[:h]=(-1)**np.arange(h)
        if m==2:
            s[:]=1
        den=2*h
        G=h*(np.eye(m,dtype=int)+np.ones((m,m),int))
        dG=np.diag(s*s)-np.outer(s,s)
        k=np.indices((5,)*m,dtype=np.int16).reshape(m,-1).T.copy()-2
        k=k[~((k>=0).all(axis=1)&(k.sum(axis=1)<=1))]
        A=k.sum(axis=1)
        for code,D in [('center',G),('error',G+dG),('opposite',G-dG)]:
            val=np.sum((k@D)*k,axis=1)-den*A
            # At m=2 the opposite endpoint has zero relative inertia in energy.
            c=np.linalg.lstsq(D,np.full(m,h),rcond=None)[0]
            assert max(abs(D@c-h))<1e-10
            x=k-c
            val2=((x@D)*x).sum(axis=1)-c@D@c
            mismatch=np.max(abs(val-val2))/den
            assert mismatch<1e-10
            idx=np.argmin(val)
            rows.append(dict(sites=m,case=code,denominator=den,
                min_numerator=val[idx],min_gap=val[idx]/den,nearest=' '.join(map(str,k[idx])),
                minimizers=int((val==val[idx]).sum()),witness=' '.join(map(str,s)),
                witness_gap=(s@D@s-den*s.sum())/den,
                smallest_eigenvalue=np.linalg.eigvalsh(D)[0]/den,
                checked=len(k),max_distance_error=mismatch))
            if code=='error':
                assert val[idx]==0 and s@D@s==den*s.sum()
            if code=='center':
                assert val[idx]==den
    save('simplex-data',rows)


def energies():
    scan=[]
    k=np.array(list(product(range(-4,5),repeat=3)))
    k=k[~((k>=0).all(axis=1)&(k.sum(axis=1)<=1))]
    for t in np.unique(np.r_[np.linspace(-1/6,.20,121),0.,1/6]):
        G=three(t)
        z=((k@G)*k).sum(axis=1)-k.sum(axis=1)
        pair=(k==0).any(axis=1)
        v=np.array([1,1,-1])
        assert np.linalg.eigvalsh(G)[0]>0
        scan.append(dict(t=t,pair_gap=z[pair].min(),array_gap=z.min(),witness=v@G@v-1,
                         lowest_eigenvalue=np.linalg.eigvalsh(G)[0]))
    save('simplex-energy',scan)
    # Independent repeated differences with RMS sub-Gaussian proxy 0.5.
    m=.5-.05
    N=ceil(2*.5**2*log(200)/m**2)
    save('simplex-test',[dict(reference=1,tie=0,threshold=.5,bias=.05,noise=.5,
                     launches_per_arm=N,family_bound=2*exp(-N*m*m/(2*.5**2)))])


def basis(L):
    return np.array([k for k in product(range(-L,L+1),repeat=3)
                     if sum(k)<=1 and sum(map(abs,k))<=L])


def matrix(t,g,L,missing=False):
    k=basis(L)
    m=len(k)
    idx={tuple(a):j for j,a in enumerate(k)}
    G=three(t)
    N=1-k.sum(axis=1)
    D=np.sum(k*(k@G),axis=1)+N-1
    H=np.diag(D)
    for i,v in enumerate(k):
        if N[i]==0:
            continue
        for axis in np.eye(3,dtype=int)[:2 if missing else 3]:
            j=idx.get(tuple(v+axis))
            if j is not None:
                H[i,j]=H[j,i]=-g*np.sqrt(N[i]/(2 if missing else 3))
    e,U=eigh(H,driver='evd')
    a=U@(np.exp(-1j*e*pi/(2*g))*U[idx[(0,0,0)]])
    prob=abs(a)**2
    s1=prob[(k.min(axis=1)>=0)&(k.sum(axis=1)==1)].sum()
    blank=prob[idx[(0,0,0)]]
    work=prob@D
    assert abs(prob.sum()-1)<1e-10 and abs(np.vdot(a,H@a))<1e-9
    return dict(blank=blank,single=s1,witness=prob[idx[(1,1,-1)]],
               rest=max(0,prob.sum()-s1-blank),work=work,remaining=prob@N),a


def ode(t,g,L,tol):
    # Generate all adjacency entries by comparing distinct momenta.
    k=basis(L)
    n=1-k.sum(axis=1)
    E=(k.astype(float)@three(t)*k).sum(axis=1)+n
    edges=k[None,:,:]-k[:,None,:]
    i,j=np.where((np.abs(edges).sum(axis=2)==1)&(n[:,None]>n[None,:]))
    src,dst=np.r_[i,j],np.r_[j,i]
    link=np.sqrt(np.r_[n[i],n[i]]/3)
    delta=E[dst]-E[src]
    def rhs(time,u):
        z=link*np.exp(1j*delta*time)*u[src]
        return 1j*g*(np.bincount(dst,z.real,minlength=len(k))+
                     1j*np.bincount(dst,z.imag,minlength=len(k)))
    T=pi/(2*g)
    y=np.array(np.all(k==0,axis=1),complex)
    sol=solve_ivp(rhs,(0,T),y,method='DOP853',rtol=tol,atol=tol/20)
    assert sol.success
    return len(sol.t)-1,sol.y[:,-1]*np.exp(-1j*T*(E-1))


def dynamics():
    rows,cuts,rk=[],[],[]
    for name,t,missing in [('regular',0.,False),('tie',1/6,False),('reversed',-1/6,False),
                            ('deleted',1/6,True),('past',.20,False)]:
        for g in [1/8,1/16,1/32,1/64]:
            r,_=matrix(t,g,9,missing)
            rows.append(dict(law=name,t=t,g=g,ratio=r['witness']/g**2,**r))
            if name in ('tie','regular'):
                for L in [3,4,5,6,7,10]:
                    q,_=matrix(t,g,L)
                    diff=max(abs(r[f]-q[f]) for f in ('blank','single','witness'))
                    cuts.append(dict(law=name,g=g,cut=L,probability_delta=diff,
                                     work_delta=abs(r['work']-q['work'])))
                    if L==10:
                        assert diff<1e-9
    save('simplex-marks',rows)
    save('simplex-grid',cuts)
    for t in [0.,1/6]:
        g=1/64
        L=5
        _,ref=matrix(t,g,L)
        for tol in [1e-7,1e-10,1e-12]:
            count,z=ode(t,g,L,tol)
            rk.append(dict(t=t,g=g,cut=L,tolerance=tol,steps=count,
                           state_error=np.linalg.norm(z-ref),
                           probability_error=max(abs(abs(z)**2-abs(ref)**2))))
        assert rk[-1]['probability_error']<1e-9
    save('simplex-rk',rk)


if __name__=='__main__':
    lattice()
    energies()
    dynamics()
