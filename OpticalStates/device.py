"""One reference, branch reconstruction, nonlinear phase control and a high-index flip."""
from math import comb,ceil,exp,log,sqrt,pi
import numpy as np
from scipy.linalg import expm
from common import save


def pair(p):
    return np.diag(np.sqrt(p)).ravel()


def outer(v):
    return np.outer(v,np.conj(v))


def basis_test(p,phase):
    # Single-rail modes with an external phase reference.
    H = np.array([[1,1],[1,-1]])/sqrt(2)
    U = np.diag([1,np.exp(1j*phase)])
    v = np.kron(H@U,H)@pair([p,1-p])
    return (abs(v)**2).reshape(2,2)


def steering_test(p):
    # Measure the reference first. Both conditional inputs are pure.
    H = np.array([[1,1],[1,-1]])/sqrt(2)
    M = np.diag(np.sqrt([p,1-p]))@H.T
    out = np.zeros((2,2))
    for j,u in enumerate(M.T):
        base = u@u
        rho = outer(u)/base
        phase = pi*(1-np.trace(rho@rho))/(1-(p*p+(1-p)**2))
        w = H@np.diag([1,np.exp(1j*phase)])@u
        out[:,j] = abs(w)**2
    return out


def loss_branch(d,l,t):
    # Exponentiate the actual exchange generator in each fixed-total block.
    K = np.zeros((d,d))
    for n in range(l,d):
        T = np.diag(np.sqrt(np.arange(1,n+1)*np.arange(n,0,-1)),k=-1)
        K[n-l,n] = expm(np.arccos(sqrt(t))*(T-T.T))[l,0]
    return K


def recovered(p,K,rho):
    d = len(p)
    W = outer(np.kron(K,np.eye(d))@pair(p))
    D = np.diag(p**(-.5))
    J = np.kron(np.eye(d),D)@W@np.kron(np.eye(d),D)
    return np.einsum('aibj,ij->ab',J.reshape((d,d,d,d)),rho),W


def main():
    rows = []
    p = .75
    for order,M in [('identity',basis_test(p,0)),('purity_device_first',basis_test(p,pi)),
                    ('purity_reference_first',steering_test(p))]:
        sign = -1 if order=='purity_device_first' else 1
        assert abs(M[0,0]-(sqrt(p)+sign*sqrt(1-p))**2/4)<1e-12
        assert np.allclose(M.sum(1),.5) and np.allclose(M.sum(0),.5)
        rows.append(dict(order=order,pp=M[0,0],pm=M[0,1],mp=M[1,0],mm=M[1,1],
                         local_plus=M.sum(1)[0],remote_plus=M.sum(0)[0],miss=0))
    save("device-data",rows)
    gap = rows[0]["pp"]-rows[1]["pp"]
    L = ceil(log(100)/(2*(gap/2-.002)**2))
    save("device-test",[dict(ideal=rows[0]['pp'],nonlinear=rows[1]['pp'],midpoint=.25,
                             bias=.002,launches=L,tail=exp(-2*L*(gap/2-.002)**2))])
    W = outer(pair([p,1-p]))
    pt = W.reshape(2,2,2,2).transpose(2,1,0,3).reshape(4,4)
    v = np.array([0,1,-1,0])/sqrt(2)
    assert abs(v@pt@v+sqrt(p*(1-p)))<1e-12
    save("device-transpose",[dict(min_eigen=np.linalg.eigvalsh(pt)[0],
                                 antisymmetric=v@pt@v,trace=np.trace(pt))])
    branch,refine = [],[]
    for x in [.5,.37]:
        for d in [2,4,8,12]:
            p = (1-x)*x**np.arange(d)
            tail = 1-sum(p)
            p /= sum(p)
            assert abs(tail-x**d)<1e-12
            refine.append(dict(x=x,dimension=d,discarded=tail,trace_distance=x**(d/2),
                               lowest=p[-1],gain=1/p[-1]))
            # A held complex pure input, then an incoherent mixture.
            z = np.exp(.51j*np.arange(d))*.83**np.arange(d)
            rho = .7*outer(z/np.linalg.norm(z))+.3*np.eye(d)/d
            for t in [.5,.73]:
                marginal = np.zeros((d,d))
                total = 0.
                for l in range(d):
                    K = loss_branch(d,l,t)
                    M,W = recovered(p,K,rho)
                    C = np.zeros((d,d))
                    for n in range(l,d):
                        C[n-l,n] = sqrt(comb(n,l)*(1-t)**l*t**(n-l))
                    error = np.max(abs(M-C@rho@C.T))
                    assert error<1e-9
                    marginal += np.trace(W.reshape(d,d,d,d),axis1=0,axis2=2)
                    total += np.trace(M).real
                    branch.append(dict(x=x,d=d,T=t,lost=l,prob=np.trace(M).real,error=error))
                assert abs(total-1)<1e-11 and np.max(abs(marginal-np.diag(p)))<1e-11
    save("device-branches",branch)
    save("device-cutoff",refine)
    rows = []
    for n in [2,3,4,6,8,10,12,16,20,24,32,40,48,64]:
        for x in [.5,.37]:
            w = (1-x)*x**n
            # Lump all untouched levels into the complementary vector.
            delta = lambda s: np.linalg.eigvalsh(outer(pair([1-s,s]))-
                        outer([sqrt(1-s),0,0,-sqrt(s)]))[-1]
            probe,signal = delta(w),delta(1/n)
            assert abs(probe-2*sqrt(w*(1-w)))<1e-12
            assert abs(signal-2*sqrt((1-1/n)/n))<1e-12
            rows.append(dict(n=n,x=x,probe_distance=probe,signal_distance=signal,
                             mean_signal=1,steer_max=1/((1-1/n)/(1-x)+1/(n*w)),
                             missing_level_probe=0))
    save("device-flip",rows)


if __name__=="__main__":
    main()
