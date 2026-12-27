"""Three fresh returns under a fixed generator. No shortest curve enters propagation."""
from itertools import combinations_with_replacement
from pathlib import Path
import csv

import numpy as np
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parent
TOL = 1e-10
SEED = 230025


def write(file, header, rows):
    with (ROOT/file).open('w') as out:
        w = csv.writer(out, lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def direct(K, state, times):
    return np.array([abs(np.vdot(state, expm(-1j*t*K)@state))**2 for t in times])


def real_return(K, state, t):
    # Real quadrature evolution and projection onto the two input quadratures.
    A = np.block([[K.imag, K.real], [-K.real, K.imag]])
    x = np.r_[state.real, state.imag]
    y = np.r_[-state.imag, state.real]
    out = expm(A*t)@x
    return (x@out)**2+(y@out)**2


def geometry(p):
    a,b,c = np.arccos(np.sqrt(np.clip(p,0,1)))
    assert c <= a+b+TOL
    return a,b,c, np.cos(a+b), a+b-c


def stability(weights, x, y):
    # Read the spectral data only for checking the bound, not to compute its RHS.
    r, s0, z = weights@x, weights@y, weights@(x*y)
    alpha, beta = np.angle(r), np.angle(s0)
    x, y = x*np.exp(-1j*alpha), y*np.exp(-1j*beta)
    a,b = np.arccos(np.clip([abs(r),abs(s0)],0,1))
    if min(a,b) < 1.e-6 or a+b > np.pi/2-1.e-6:
        return None
    c,d = np.cos([a,b])
    s,h = np.sin([a,b])
    slack = abs(z)-np.cos(a+b)
    k = h/s
    lam = d+k*c
    A = (1+lam+k)/(lam*k*s)
    radius = np.sqrt(max(0.,2*k*slack))
    bound = np.hypot(A,1+k*A)*radius
    sign = np.where(x.imag>=0,1.,-1.)
    dist2 = abs(x-np.exp(1j*sign*a))**2 + abs(y-np.exp(1j*sign*b))**2
    actual = np.sqrt(weights@dist2)
    imbalance = abs(weights@sign)/2
    residual = y-d+k*(x.conj()-c)
    r2 = weights@(abs(residual)**2)
    assert slack >= -TOL and r2<=2*k*slack+TOL
    assert actual <= bound+TOL and imbalance <= A*radius/(2*s)+TOL
    return actual,bound,imbalance,A*radius/(2*s)


def fixed():
    q = np.pi/3
    alias = [0.,1.,2*np.pi]
    rows = []
    for name, freq, w, t, u in [
        ('biased',[0,1],[.75,.25],q,q),
        ('balanced',[0,1],[.5,.5],q,q),
        ('three',[0,1,2],[.25,.5,.25],q,q),
        ('still',[0,1],[1.,0.],q,q),
        ('equal_alias',alias,[.25,.5,.25],1.,1.),
        ('unequal_alias',alias,[.25,.5,.25],1.,np.sqrt(2)),
        ('unequal_balanced',[0,1],[.5,.5],1.,np.sqrt(2)),
        ('fast_balanced',[0,10*np.pi+.2],[.5,.5],1.,np.sqrt(2)),
        ('short_balanced',[0,.2],[.5,.5],1.,np.sqrt(2)),
    ]:
        freq,w = np.array(freq),np.array(w)
        times = np.array([t,u,t+u])
        p = direct(np.diag(freq),np.sqrt(w),times)
        spec = abs(np.exp(-1j*np.outer(times,freq))@w)**2
        np.testing.assert_allclose(p,spec,atol=TOL,rtol=0)
        a,b,c,amp,gap = geometry(p)
        length = (t+u)*np.sqrt(w@((freq-w@freq)**2))
        assert c<=length+TOL
        if name in ['biased','three','unequal_alias']:
            assert gap > 1.e-3
        else:
            assert abs(gap)<TOL
        if name in ['equal_alias','fast_balanced']:
            assert length>c+1.
        if name=='biased':
            assert abs(p[-1]-amp**2-3/64)<TOL
        rows.append([name,t,u,*p,a,b,c,gap,length,amp**2 if amp>=0 else ''])
    write('arcs.csv','case t u P_t P_u P_sum a b c angle_slack length shortest_P_sum',rows)


def aliasing():
    # Denominators q of continued fraction convergents p/q to sqrt(2).
    m,q = 1,1
    rows = []
    for _ in range(10):
        freq = np.array([0.,1.,2*np.pi*q])
        w = np.array([.25,.5,.25])
        times = np.array([1.,np.sqrt(2.),1.+np.sqrt(2.)])
        returns = direct(np.diag(freq),np.sqrt(w),times)
        x,y,z = np.exp(-1j*np.outer(times,freq))
        err = np.max(abs(returns-abs(np.array([w@x,w@y,w@z]))**2))
        assert err<TOL
        a,b,c,amp,gap = geometry(returns)
        limit = np.cos(times/2)**2
        discrepancy = np.max(abs(returns-limit))
        speed = np.sqrt(w@((freq-w@freq)**2))
        bounds = stability(w,x,y)
        rows.append([m,q,abs(q*np.sqrt(2)-m),*returns,gap,discrepancy,
                     (1+np.sqrt(2))*speed,*(bounds or ('',)*4)])
        m,q=m+2*q,m+q
    assert rows[-1][6]<1e-6 and rows[-1][8]>1.e4 and rows[-1][7]<1.e-3
    write('wrapping.csv','m q cycles_error P_t P_u P_sum angle_slack max_return_error '
          'length phase_rms bound weight_error weight_bound',rows)


def simulate():
    rng = np.random.default_rng(SEED)
    rows = []
    for n in [2,3,5,8]:
        for trial in range(120):
            freq = rng.normal(size=n)
            w = rng.dirichlet(np.ones(n))
            Q,_ = np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
            K = (Q*freq)@Q.conj().T
            psi = Q@(np.sqrt(w)*np.exp(2j*np.pi*rng.random(n)))
            t,u = 10**rng.uniform(-1.6,1.8,2)
            times = [t,u,t+u]
            p = direct(K,psi,times)
            x,y,z = np.exp(-1j*np.outer(times,freq))
            err = np.max(abs(p-abs(np.array([w@x,w@y,w@z]))**2))
            real_err = abs(real_return(K,psi,t+u)-p[-1])
            a,b,c,amp,gap = geometry(p)
            length = np.linalg.norm(K@psi-np.vdot(psi,K@psi)*psi)*(t+u)
            assert max(err,real_err,c-length)<TOL
            bounds = stability(w,x,y)
            rows.append([n,trial,t,u,*p,err,real_err,gap,length,*(bounds or ('',)*4)])
    write('orbit-tests.csv','n trial t u P_t P_u P_sum spectral_error real_error '
          'angle_slack length phase_rms bound weight_error weight_bound',rows)
    print('Max spectral and real differences',np.max([row[7:9] for row in rows],axis=0))
    print('Stability windows',sum(row[-1]!='' for row in rows))


def energy():
    rows = []
    for n in (2,3,4):
        # First n-1 basis vectors are diagonal. The matrices are trace orthonormal.
        basis = [np.diag([1.]*i+[-i]+[0.]*(n-i-1))/np.sqrt(i*(i+1))
                 for i in range(1,n)]
        for i in range(n):
            for j in range(i+1,n):
                e = np.zeros((n,n))
                e[i,j] = 1/np.sqrt(2)
                basis.extend([e+e.T,1j*(e-e.T)])
        B = np.array(basis)
        d = n*n-1
        assert np.max(abs(np.einsum('aij,bji->ab',B,B)-np.eye(d)))<TOL
        # Columns r give i[B_j, B_r]. The unknown map sends each input to d real coefficients.
        brackets = [np.einsum('aij,bji->ab',B,1j*(b@B-B@b)).real for b in B]
        for k in (n-1,d):
            blocks = []
            for i,j in combinations_with_replacement(range(k),2):
                block = np.zeros((d,k*d))
                block[:,i*d:(i+1)*d] += brackets[j]
                block[:,j*d:(j+1)*d] += brackets[i]
                blocks.append(block)
            coeff = np.vstack(blocks)
            vals = np.linalg.svd(coeff,compute_uv=False)
            rank = sum(vals>TOL)
            null = k*d-rank
            assert null == ((n-1)**2 if k==n-1 else 1)
            assert np.max(abs(coeff@np.eye(k,d).ravel()))<TOL
            rows.append([n,k,k*d,rank,null,vals[rank-1],max(vals[rank:],default=0.)])
        A = B[0]
        def nonlinear(H):
            return H*np.trace(H@H).real
        assert np.linalg.norm(nonlinear(A)@A-A@nonlinear(A))<TOL
        assert np.linalg.norm(nonlinear(2*A)-2*nonlinear(A))>5.9
    write('energy.csv','n domain_dim coefficients rank freedoms smallest_kept largest_discarded',rows)


if __name__=='__main__':
    fixed()
    aliasing()
    simulate()
    energy()
