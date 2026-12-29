"""Independent path amplitudes for a filter built out of matched comparisons."""
from functools import lru_cache
from math import sqrt,log,ceil,factorial,exp,pi
import numpy as np
from scipy.special import roots_laguerre,eval_genlaguerre
from common import save

U = np.array([[.5,.5,1/sqrt(2)],[-1/sqrt(2),1/sqrt(2),0],[-.5,-.5,1/sqrt(2)]])
assert np.linalg.norm(U.T@U-np.eye(3))<1e-14
root = lambda k: roots_laguerre(k)[0][0]


@lru_cache(None)
def path(p,m,n,q):
    # Occupation amplitudes. The last output must be empty, first must end at q.
    v = np.array([1.])
    total = 0
    for arm,number in enumerate((p,m,n)):
        for j in range(number):
            indices = np.arange(len(v))
            w = np.zeros(min(q+1,len(v)+1))
            w[:len(v)] += v*U[1,arm]*np.sqrt((1+total-indices)/(j+1))
            w[1:] += (v*U[0,arm]*np.sqrt((indices+1)/(j+1)))[:len(w)-1]
            v = w
            total += 1
    return v[q] if q<=total else 0.


def wave(a,n):
    return np.exp(-abs(a)**2/2)*a**n/sqrt(factorial(n))


def circuit(k,n,phi=0.,cap=32,p=None,q=None,incoherent=False):
    p = k if p is None else p
    q = k if q is None else q
    x = root(k)
    beta,gamma = sqrt(2*x),sqrt(x)*np.exp(1j*phi)
    v = []
    for m in range(cap):
        r = p+m+n-q
        if r>=0:
            v.append(wave(beta,m)*np.conj(wave(gamma,r))*path(p,m,n,q))
    return sum(abs(z)**2 for z in v) if incoherent else abs(sum(v))**2


def formula(k,n,phi):
    if n>k:
        return 0.
    x = root(k)
    y = x*np.exp(-1j*phi)
    return 4.**(-k)*np.exp(-3*x+2*y.real)*x**n/factorial(n)*abs(eval_genlaguerre(k-n,n,y))**2


def route(n):
    # Enumerate a balanced n-port with a single excitation at each input.
    # Work with a complex Fourier matrix. Retain all paths.
    U = np.exp(2j*pi*np.outer(np.arange(n),np.arange(n))/n)/sqrt(n)
    state = {(0,)*n:1.+0j}
    for j in range(n):
        tmp = {}
        for v,a in state.items():
            for i in range(n):
                w = list(v)
                w[i] += 1
                w = tuple(w)
                tmp[w] = tmp.get(w,0)+U[i,j]*sqrt(w[i])*a
        state = tmp
    assert abs(sum(abs(a)**2 for a in state.values())-1)<1e-12
    return abs(state[(n,)+(0,)*(n-1)])**2


def main():
    data,cut,phase,bunch,noise,cost = [],[],[],[],[],[]
    for k in [1,2,3,5]:
        for phi in [0,.37,pi]:
            for n in range(k+2):
                a,b = circuit(k,n,phi),formula(k,n,phi)
                assert abs(a-b)<1e-9
                data.append(dict(k=k,rho=root(k),phi=phi,signal=n,paths=a,
                                 analytic=b,dephased=circuit(k,n,phi,incoherent=True)))
        for cap in [2,4,8,16,24,32]:
            cut.append(dict(k=k,cap=cap,max_error=max(
                abs(circuit(k,n,phi,cap)-formula(k,n,phi))
                for phi in [0,.37,pi] for n in range(k+2))))
        for x in np.linspace(0,1,101):
            phase.append(dict(k=k,phase_pi=x,blank=circuit(k,0,x*pi),
                              first=circuit(k,1,x*pi),
                              dephased=circuit(k,0,x*pi,incoherent=True)))
        for n in [1,2,3,5]:
            path_prob = route(n)
            assert abs(path_prob-factorial(n)/n**n)<1e-9
            bunch.append(dict(k=k,n=n,full=path_prob,
                              leading_joint=path_prob*circuit(k,1)**n))
    for tau in [1,.5,.1,.01,.001,.0001]:
        for n in [0,1]:
            # Physical independent input and output choices, 20% at the next level.
            z = sum(a*b*tau**(p+q)*circuit(2,n,p=p,q=q)
                    for p,a in [(2,.8),(3,.2)] for q,b in [(2,.8),(3,.2)])
            noise.append(dict(signal=n,tau=tau,raw=z,rescaled=z/(.8*tau**2)**2,
                              pure=circuit(2,n)))
    for eta in [1,.25,.1,.01,.001]:
        # Split a candidate signed response into two tests. Reject every unused port.
        # Only (1,1), (1,2), (2,1) can contribute.
        a,b = circuit(2,1),circuit(2,2)
        second = 2*(eta/2)**2*a*a
        third = 6*(eta/2)**3*a*b
        bad = (-second+2*third)/3
        assert bad<0
        cost.append(dict(eta=eta,second=second,third=third,signed=bad,
                         inferred=bad/second,limit=-1/3))
    save("passive-data",data)
    save("passive-phase",phase)
    save("passive-cutoff",cut)
    save("passive-fusion",bunch)
    save("passive-leak",noise)
    save("passive-signed",cost)
    low,high = circuit(2,0),circuit(2,0,pi)
    delta = high-low
    bias = .0005
    # Hoeffding for a difference of independent proportions with equal samples.
    L = ceil(log(100)/(delta/2-2*bias)**2)
    save("passive-test",[dict(nominal=low,flipped=high,midpoint=(high+low)/2,
                              null_difference=0,delta=delta,bias=bias,per_arm=L,
                              tail=exp(-L*(delta/2-2*bias)**2))])


if __name__=="__main__":
    main()
