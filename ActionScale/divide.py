"""Probability-only tests of common offsets, equal division and their failures."""
from math import sqrt,pi,log,exp,ceil
import numpy as np
from scipy.linalg import expm
from scipy.spatial.distance import cdist
from rigid import ket
from common import save


def lift(z,k):
    return np.array([sqrt(.75)*z,.5*abs(z)*np.exp(1j*k*np.angle(z))])


def swap(z,w,k,N):
    x,y=lift(z,k),lift(w,k)
    left=np.kron(ket(x[0],N),ket(x[1],N))
    right=np.kron(ket(y[0],N),ket(y[1],N))
    # Inner product of a product vector with its exchange.
    return float(abs(left.conj()@right)**2)


def probability(z,w,k):
    return exp(-np.linalg.norm(lift(z,k)-lift(w,k))**2)


def offset():
    rows=[]
    grid=[]
    for k in (1,3,5,9):
        original=probability(0.,1.,k)
        shifted=probability(1j,1.+1j,k)
        for N in (1,2,4,8,12,16,24):
            u=swap(0.,1.,k,N)
            v=swap(1j,1.+1j,k,N)
            err=max(abs(u-original),abs(v-shifted))
            grid.append(dict(k=k,N=N,raw=u,shift=v,error=err))
        assert err<1e-8
        diff=abs(original-shifted)
        rows.append(dict(k=k,raw=original,shift=shifted,gap=diff,
                split_error=probability(0.,1.,k)-probability(0.,1/sqrt(2),k)**2,
                clock_cost=.75+.25*k))
    save("divide-data",rows)
    save("divide-cutoff",grid)
    # One primary two-sided contrast. If each observed mean is within
    # gap/4 of its ideal value, equality and the third winding separate.
    gap=rows[1]["gap"]
    tol=gap/4-.005
    N=ceil(2*log(400)/tol**2)
    save("divide-test",[dict(bias=.005,tol=tol,N=N,total=2*N,threshold=gap/2)])


def displacement(z,N):
    a=np.diag(np.sqrt(np.arange(1,N)),1)
    return expm(z*a.T-z.conjugate()*a)[:,1]


def moving_counter():
    checks=[]
    for z,w in ((0j,.5+0j),(1j,1j+.5),(-.25j,.75+0j),(0j,1+0j)):
        D=abs(z-w)**2
        exact=exp(-D)*(1-D)**2
        for N in (3,5,9,16,24,32):
            u,v=displacement(z,N),displacement(w,N)
            p=abs(np.vdot(u,v))**2
            checks.append(dict(z_re=z.real,z_im=z.imag,w_re=w.real,w_im=w.imag,
                       N=N,D=D,expected=exact,finite=p,error=abs(p-exact),
                       split=exp(-D)*(1-D/2)**4))
        assert abs(p-exact)<1e-8
    save("divide-displace",checks)


def variants():
    def power(z,w):
        return exp(-.75*abs(z-w)**2-.25*abs(z*z-w*w)**2)
    def number(z,w):
        D=abs(z-w)**2
        return exp(-D)*(1-D)**2
    cases=[("Gaussian",lambda z,w:exp(-abs(z-w)**2)),
           ("third",lambda z,w:probability(z,w,3)),
           ("square",power),("displaced_one",number),
           ("orthogonal",lambda z,w:float(z==w)),
           ("fourth_power",lambda z,w:exp(-abs(z-w)**4))]
    rows=[]
    x=np.linspace(-1.,1.,21)
    for name,fn in cases:
        P=np.array([[fn(a,b) for a in x] for b in x])
        least=np.linalg.eigvalsh(P)[0]
        rows.append(dict(name=name,vacuum=fn(0.,.5),common=fn(1j,.5+1j),
            divided=fn(0.,.5/sqrt(2))**2,least=least))
    assert rows[-1]["least"]<-.01
    save("divide-controls",rows)


def near():
    # Add a weak pair of real coherent components on a rapidly rotating circle.
    rows=[]
    for K in (2,4,8,16,32,64,128,256,512,1024):
        d=np.linspace(0.,1.,65537)
        def p(x):
            return np.exp(-x*x-2*(1-np.cos(K*x))/(K*K))
        D=abs(p(d)-p(d/sqrt(2))**2)
        e=1.e-3/K
        observed=1+4*np.sin(K*e/2)**2/(K*e)**2
        rows.append(dict(K=K,grid_max=D.max(),bound=8/K**2,
                    inferred_at_one=-log(p(1.)),inferred_at_small=observed,
                    smallest=e,local_limit=2.))
        assert D.max()<=rows[-1]["bound"]
    save("divide-near",rows)


def midpoint():
    # Recover a quadratic form from a probability matrix, no phase data.
    rng=np.random.default_rng(3318001)
    pts=rng.normal(size=(24,3))*.16
    pts[2]=(pts[0]+pts[1])/2
    R=np.array([[1.,.3,0.],[0.,.8,0.],[0.,0.,0.]])
    D=cdist(pts@R,pts@R,metric="sqeuclidean")
    M=np.eye(len(pts))-np.ones((len(pts),len(pts)))/len(pts)
    rows=[]
    for n in (0,1,2,4,8,12,16,20,24,28,32,36,40):
        P=np.exp(-D/(2.**n))
        dist=2.**n*(1.-P)
        K=-.5*M@dist@M
        eig=np.linalg.eigvalsh(K)
        v=np.r_[-.5,-.5,1.,np.zeros(len(pts)-3)]
        rows.append(dict(n=n,max_error=np.max(abs(D-dist)),negative=eig[0],
                extra=eig[-3],midpoint=v@K@v))
    # Direct logarithms avoid the cancellation in a numerical limiting sequence.
    recovered=-np.log(np.exp(-D))
    assert np.max(abs(recovered-D))<1e-10
    save("divide-midpoint",rows)


if __name__=="__main__":
    offset()
    moving_counter()
    variants()
    near()
    midpoint()
