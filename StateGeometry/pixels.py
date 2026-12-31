"""Finite-window spatial momentum tests. Distances are in units of one rms Gaussian width."""
from pathlib import Path
import csv

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize
from scipy.linalg import eigh_tridiagonal
from scipy.special import ndtr

ROOT = Path(__file__).resolve().parent
TOL = 1e-9
SEED = 230026


def write(file, header, rows):
    with (ROOT/file).open('w') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def phi(x):
    return np.exp(-x*x/2)/np.sqrt(2*np.pi)


def bins(kind, L, n):
    edges = np.linspace(-L,L,n+1)
    x = np.clip(edges,-1.,1.)
    if kind=='gaussian' or kind=='node':
        # Use symmetry in the upper tail to avoid subtraction from 1.
        z = -abs(edges)
        F = ndtr(z)
        if kind=='node':
            F -= z*phi(z)
        p = abs(np.diff(F))
        outside = 2*F[-1]
    elif kind=='cosine':
        p = np.diff((1+x)/2+np.sin(np.pi*x)/(2*np.pi))
        outside = 0.
    elif kind=='slit':
        p = np.diff(x)/2
        outside = 0.
    else:
        raise KeyError(kind)
    assert n%2==0 and L>=1 and p.min()>=-TOL and abs(sum(p)+outside-1)<TOL
    return np.maximum(p,0.),outside,2*L/n


def angle(chord):
    return 2*np.arcsin(np.clip(chord/2,0.,1.))


def finite(p,R,h):
    # Stable chord evaluation of exactly the same angle as arccos(affinity).
    E = p[0]+p[-1]
    boundary = E/(np.sqrt(R+E)+np.sqrt(R)) if E>0 else 0.
    inside = np.sum(np.diff(np.sqrt(p))**2)
    return angle(np.sqrt(inside+boundary**2))/h


def affinity(p,R):
    q = np.sqrt(p)
    return q[1:]@q[:-1] + np.sqrt(R*(R+p[0]+p[-1]))


def benchmark():
    rows = []
    for kind,std in [('gaussian',.5),('node',np.sqrt(.75)),('cosine',np.pi/2),('slit',np.inf)]:
        by_width = {}
        for L in [1,2,4,8]:
            prev = 0.
            if kind in ['gaussian','node']:
                edge = phi(L) * (L*L if kind=='node' else 1)
                R = 2*(ndtr(-L)+(L*phi(L) if kind=='node' else 0.))
                kinetic = lambda x: phi(x)*(x*x/4 if kind=='gaussian' else (1-x*x/2)**2)
                limit = np.sqrt(quad(kinetic,-L,L,epsabs=1e-13)[0]+edge**2/R)
            else:
                limit = std
            for r in range(1,15):
                n=2**r
                p,R,h = bins(kind,L,n)
                lower = finite(p,R,h)
                bad = finite(p/p.sum(),0,h)
                pooled = np.sqrt((R+p[0])*(R+p[-1]))+np.sqrt(p[:-1])@np.sqrt(p[1:])
                easy = np.arccos(np.clip(pooled,0.,1.))/h
                assert prev<=lower+TOL and lower<=limit+TOL and limit<=std+TOL
                assert affinity(p,R)<=pooled+TOL
                assert by_width.get(h,0.)<=lower+TOL
                if n<=128:
                    assert abs(lower-np.arccos(np.clip(affinity(p,R),0.,1.))/h)<TOL
                prev=by_width[h]=lower
                rows.append([kind,L,n,h,R,lower,easy,bad,limit,std])
            if kind=='gaussian':
                assert limit-lower<.001
    write('camera.csv','density half_width bins pitch outside lower pooled renormalized '
          'limit true_std_unchirped',rows)
    assert rows[1][7]>.5
    print('Primary grid:',rows[1])


def first_solver(p,R,depth,start):
    # Independent constrained optimization. Unknowns are the two vectors of real
    # tail amplitudes with sum of squares R. No analytical optimizer is supplied.
    a = np.sqrt(p)
    def obj(x):
        b = np.r_[x[:depth][::-1],a,x[depth:]]
        return -b[1:]@b[:-1]
    def grad(x):
        y=x.reshape(2,-1)
        extended = np.column_stack([a[[0,-1]],y,np.zeros(2)])
        return -(extended[:,2:]+extended[:,:-2]).ravel()
    res = minimize(obj,start,jac=grad,method='SLSQP',
                   constraints=[dict(type='eq',fun=lambda x:x@x-R,jac=lambda x:2*x)],
                   bounds=[(0.,None)]*len(start),options={'ftol':1e-13,'maxiter':800})
    print("Original solver on recorded difficult input:",res.message,res.nit,res.x@res.x-R)
    y=res.x*np.sqrt(R)/np.linalg.norm(res.x)
    return -obj(start),-obj(y),res.nit


def completion(p,R,depth,start):
    # Exact finite truncation via diagonalizing the chain then solving the
    # Lagrange multiplier equation. No infinite-tail shape enters this routine.
    a = np.sqrt(p)
    coupling = a[[0,-1]]/2
    eigen,Q=eigh_tridiagonal(np.zeros(depth),.5*np.ones(depth-1))
    if np.linalg.norm(coupling)>0.:
        b=coupling[:,None]*Q[0,:]
        def excess(t):
            return np.sum((b/(t-eigen))**2)-R
        root,info=brentq(excess,np.nextafter(eigen[-1],np.inf),
                         eigen[-1]+2*np.linalg.norm(b)/np.sqrt(R),
                         xtol=1e-15,full_output=True)
        tail=(b/(root-eigen))@Q.T
        assert tail.min()>=-TOL
        tail=np.maximum(tail,0.)
        iterations=info.iterations
    else:
        tail=np.stack([abs(Q[:,-1]),abs(Q[:,-1])])
        iterations=0
    def objective(x):
        left,right=x.reshape(2,-1)
        v=np.r_[left[::-1],a,right]
        return v[1:]@v[:-1]
    return objective(start),objective(tail*np.sqrt(R)/np.linalg.norm(tail)),iterations


def optimize():
    rng=np.random.default_rng(SEED)
    rows=[]
    for trial in range(106):
        if trial<100:
            n=1+trial%9
            R=rng.uniform(.01,.30)
            p=rng.dirichlet(np.ones(n))*(1-R)
        else:
            p,R= [([.8],.2),([.1,.1],.8),([0.,.7,0.],.3),([.005,.09,.005],.9),
                  ([0.],1.),([0.,.4,.1],.5)][trial-100]
            p=np.array(p)
        target = affinity(p,R)
        prev=0.
        for depth in [4,16,64]:
            x=rng.uniform(size=depth*2)
            start=x*np.sqrt(R)/np.linalg.norm(x)
            if abs(R-.06350946289299372)<1e-12 and depth==16:
                print("Replaying failed SLSQP case",trial,depth)
                first_solver(p,R,depth,start)
            random,found,it=completion(p,R,depth,start)
            assert random<=found+TOL and prev<=found+TOL and found<=target+TOL
            ratio=np.sqrt(R/(R+p[0]+p[-1]))
            if depth==64 and ratio<=.85:
                assert target-found<1e-6
            rows.append([trial,len(p),R,p[0],p[-1],depth,ratio,random,found,target,target-found,it])
            prev=found
    assert abs(affinity(np.array([1.]),0.))<TOL and abs(affinity(np.zeros(1),1.)-1)<TOL
    write('completion.csv','trial bins outside first last depth ratio random optimized '
          'supremum gap iterations',rows)
    print('Well-conditioned max gap, depth 64:',max(r[-2] for r in rows if r[5]==64 and r[6]<=.85))


def fourier():
    # FFT of amplitudes, separate from camera bins and their derivatives.
    rows=[]
    for kind,b,expected in [('gaussian',0.,.5),('chirp',.7,np.sqrt(.25+.7**2)),
                            ('chirp',2.,np.sqrt(4.25)),('node',0.,np.sqrt(.75)),
                            ('mixture',1.5,np.sqrt(2.5)),('cosine',0.,np.pi/2),
                            ('slit',0.,np.inf)]:
        for L in [6,12,24]:
            for power in [6,8,10]:
                step=2.**(-power)
                n=round(2*L/step)
                x=(np.arange(n)+.5)*step-L
                f=np.sqrt(phi(x))
                if kind=='node':
                    f*=x
                if kind=='cosine':
                    f=np.where(abs(x)<1,np.cos(x*np.pi/2),0.)
                if kind=='slit':
                    f=(abs(x)<1)/np.sqrt(2.)
                waves=[f*np.exp(.5j*b*x*x)]
                if kind=='mixture':
                    waves=[f*np.exp(1j*b*x),f*np.exp(-1j*b*x)]
                k=2*np.pi*np.fft.fftfreq(n,step)
                s=sum(abs(np.fft.fft(y))**2 for y in waves)/len(waves)
                total=s.sum()*step/n
                s/=s.sum()
                value=np.sqrt(s@((k-s@k)**2))
                if L>=12 and kind not in ('slit','cosine'):
                    assert abs(value-expected)<TOL
                if kind=='cosine' and power==10:
                    assert abs(value-expected)<.001
                rows.append([kind,b,L,step,np.pi/step,total,value,expected])
    write('spectrum.csv','field param half_width dx nyquist integrated_power std analytic',rows)


def precision():
    p,R,h=bins('gaussian',1.,4)
    rows=[]
    for count in [10000,100000,1000000]:
        err=np.sqrt(np.log(1000)/(2*count))+.001
        a=np.sqrt(np.maximum(0.,p-err))
        b=np.sqrt(p+err)
        gaps=np.maximum(0.,np.maximum(a[1:]-b[:-1],a[:-1]-b[1:]))
        E=a[0]**2+a[-1]**2
        edge=np.sqrt(R+err+E)-np.sqrt(R+err)
        lower=angle(np.hypot(np.linalg.norm(gaps),edge))/(h*1.001)
        rows.append([count,err,*p,R,finite(p,R,h),lower])
    write('precision.csv','trials error p1 p2 p3 p4 outside ideal lower',rows)
    print('Projected primary lower bound at 100000:',rows[1][-1])


if __name__=='__main__':
    benchmark()
    optimize()
    fourier()
    precision()
