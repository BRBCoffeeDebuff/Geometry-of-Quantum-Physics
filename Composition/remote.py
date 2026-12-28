"""Test a centralized swept router used as a purported local action readout."""
from ctypes import CDLL,c_double,c_int
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import subprocess
import numpy as np
from numpy.ctypeslib import ndpointer
from scipy.integrate import solve_ivp

ROOT=Path(__file__).resolve().parent
TIMES=(2,4,8,16,32)
SEED=240003
SETTINGS={
    'balanced':np.array([.25,.25,.25,.25]),
    'biased':np.array([.45,.05,.45,.05]),
    'holdout':np.array([.35,.15,.35,.15]),
    'singlet':np.array([.45,.05,.05,.45]),
}


def write(name,header,rows):
    with (ROOT/name).open('w') as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def build(where):
    file=where/'forward.so'
    subprocess.run(['g++','-std=c++17','-O3','-fopenmp','-fPIC','-shared',
                    str(ROOT/'forward.cpp'),'-o',str(file)],check=True)
    fun=CDLL(str(file)).propagate
    array=ndpointer(dtype='float64',flags='C_CONTIGUOUS')
    fun.argtypes=[c_int,c_int,c_double,array,array,array]
    fun.restype=None
    def compute(p,x,T,steps):
        assert p.shape==(4,) and x.shape[1:]==(4,)
        out=np.empty((len(x),5))
        fun(len(x),steps,T,x,p,out)
        return out
    return compute


def adaptive(p,x,T):
    # Original frequency origin, independently built dense Hamiltonian.
    H=np.diag(np.r_[0.,1./(1.+p/x)])
    def rhs(s,y):
        H[0,0]=-.2+1.4*(3*s**2-2*s**3)
        H[0,1:]=H[1:,0]=.1*(1.-np.cos(2*np.pi*s))
        return -1j*T*(H@y)
    sol=solve_ivp(rhs,[0.,1.],np.eye(5,dtype=complex)[0],method='DOP853',
                  atol=2.e-14,rtol=5.e-13)
    assert sol.success
    return abs(sol.y[:,-1])**2


def grid(n):
    # A pair of uniform splits conditional on the Beta(2,2) first-row sum.
    g,w=np.polynomial.legendre.leggauss(n)
    a,b,c=[x.ravel() for x in np.meshgrid(*[(g+1)/2]*3,indexing='ij')]
    wt=np.einsum('i,j,k->ijk',w,w,w).ravel()*6*a*(1-a)/8
    x=np.column_stack([a*b,a*(1-b),(1-a)*c,(1-a)*(1-c)])
    assert abs(wt.sum()-1)<1.e-12 and np.max(abs(wt@(x*x)-.1))<1e-12
    return x,wt


def test_trajectories(run):
    rng=np.random.default_rng(SEED)
    x=rng.dirichlet(np.ones(4),size=12)
    rows=[]
    for T in TIMES:
        for key,p in SETTINGS.items():
            ref=np.array([adaptive(p,u,T) for u in x])
            for steps in [max(32,8*T),max(64,16*T),max(128,32*T)]:
                q=run(p,x,T,steps)
                rows.append([T,key,steps,np.max(abs(ref-q)),np.max(abs(q.sum(axis=1)-1))])
            assert rows[-1][-2]<1.e-7,rows[-1]
    write('solver.csv','T case steps adaptive_discrepancy normalization_error',rows)
    print('Fine trajectory maximum error',max(r[-2] for r in rows[2::3]),flush=True)


def integrate(run):
    rows=[]
    means={}
    for order in (8,14,22,32):
        x,w=grid(order)
        for T in TIMES:
            fine=max(128,32*T)
            for steps in ([fine//4,fine//2,fine] if order==14 else [fine]):
                for key,p in SETTINGS.items():
                    q=run(p,x,T,steps)
                    A,B=q[:,1]+q[:,2],q[:,3]+q[:,4]
                    data=[w@A,w@B,w@q[:,0],w@(A*A),np.max(abs(q.sum(axis=1)-1))]
                    assert abs(data[0]-data[1])<1e-10
                    means[T,steps,order,key]=data
                    rows.append([T,key,order,len(x),steps,*data])
                assert abs(means[T,steps,order,'biased'][0]-means[T,steps,order,'singlet'][0])<1e-10
        print('Cubature complete',order,flush=True)
    write('router.csv','T case order points steps Q_plus Q_minus center second_moment max_norm_error',rows)
    def contrast(T,steps,order):
        return np.subtract(means[T,steps,order,'biased'],means[T,steps,order,'balanced'])
    results=[]
    for T in TIMES:
        f=max(128,32*T)
        v=contrast(T,f,32)
        cube=abs(v[0]-contrast(T,f,22)[0])
        step=abs(contrast(T,f,14)[0]-contrast(T,f//2,14)[0])
        results.append([T,means[T,f,32,'balanced'][0],means[T,f,32,'biased'][0],*v[:4],cube,step])
        print(T,'delta',v[0],'cubature change',cube,'step change',step,flush=True)
    write('contrast.csv','T balanced biased diff_plus diff_minus diff_center diff_second '
          'cubature_change step_change',results)
    assert results[2][-2]<1e-5


if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        run=build(Path(tmp))
        test_trajectories(run)
        integrate(run)
