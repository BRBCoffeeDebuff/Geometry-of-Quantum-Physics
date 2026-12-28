"""31R. Finite-frequency interpolation, passive ring transients and band powers."""
import numpy as np
from numpy.linalg import norm, inv
from scipy.linalg import schur
from scipy.stats import binom
from common import save

I = np.eye(2, dtype=complex)
M = 8


def comb(c, z):
    return c*(1-z**M)/(1-c*c*z**M)


def propagate(c, rounds):
    """Simulate the real unitary coupler, attenuating arm, dump and stored light."""
    tau = np.sqrt(1-c*c)
    x = np.ones(M*rounds)/np.sqrt(M*rounds) if rounds else np.array([1.])
    loop = np.zeros(M)
    outputs, dump = [], []
    for n in range(len(x)+M*2400):
        u = x[n] if n<len(x) else 0.
        v = loop[n%M]
        y,b = c*u+tau*v, tau*u-c*v
        loop[n%M] = -c*b
        outputs.append(y)
        dump.append(tau*b)
    assert abs(norm(outputs)**2+norm(dump)**2+norm(loop)**2-1)<1e-9
    return x, np.array(outputs), norm(dump)**2, norm(loop)**2


def rings():
    rows,refine = [],[]
    for c in (.5,.9,.99):
        z = np.exp(2j*np.pi*np.arange(M)/M)
        assert max(abs(comb(c,z)))<1e-9
        for rounds in (0,1,4,32,256):
            x,y,loss,store = propagate(c,rounds)
            total = norm(y)**2
            if rounds:
                exact = 2*c*c*(1-c**(2*rounds))/(rounds*(1-c**4))
            else:
                exact = 2*c*c/(1+c*c)
            assert abs(total-exact)<1e-9
            rows.append(dict(c=c,rounds=rounds,slots=len(x),first=y[0]**2,through=total,
                             during=norm(y[:len(x)])**2,tail=norm(y[len(x):])**2,
                             dump=loss,stored=store,exact=exact,off_grid=abs(comb(c,np.exp(1j*np.pi/M)))**2))
            for n in (2048,4096,8192,32768):
                grid = np.exp(-2j*np.pi*np.arange(n)/n)
                sim = np.fft.ifft(comb(c,grid)*np.fft.fft(x,n))
                # Include the entire true tail in the comparison.
                a = np.zeros(max(len(y),n),complex)
                a[:len(y)] = y
                a[:n] -= sim
                e = norm(a)
                if n==32768:
                    assert e<1e-6
                refine.append(dict(c=c,rounds=rounds,n=n,field_error=e,energy=norm(sim)**2))
    save("colors-data",rows)
    save("colors-refine",refine)


def phase_cardinal(z,nodes,j,lam):
    """A scalar rational inner response equal to lam at j, one on the other nodes."""
    if abs(lam-1)<1e-12:
        return np.ones_like(z)
    a = np.delete(nodes,j)
    val = np.sum((a+nodes[j])/(a-nodes[j]))
    gamma = ((1+lam)/(1-lam)-val).imag
    # Clear the apparent poles to avoid evaluating infinity at a prescribed node.
    p = a[:,None]-z[None,:]
    d = np.prod(p,axis=0)
    s = (1+1j*gamma)*d
    for i,w in enumerate(a):
        s += (w+z)*np.prod(np.delete(p,i,axis=0),axis=0)
    return 1-2*d/s


def bridge(z,nodes,targets,c,lag):
    B = np.broadcast_to(I,(len(z),2,2)).copy()
    for j,(w,V) in enumerate(zip(nodes,targets)):
        U = w**(-lag)*(V-c*I)@inv(I-c.conjugate()*V)
        D,Q = schur(U,output="complex")
        assert norm(D-np.diag(np.diag(D)))<1e-9
        h = np.stack([phase_cardinal(z,nodes,j,d) for d in np.diag(D)],axis=1)
        B = B@(Q@(h[:,:,None]*Q.conj().T))
    T = z[:,None,None]**lag*B
    return (c*I+T)@inv(I+c.conjugate()*T)


def matrices():
    rng = np.random.default_rng(3118000)
    rows = []
    for angles in ([.16,1.32,3.8],[0.,.67,2.12,3.03,5.21]):
        nodes = np.exp(1j*np.array(angles))
        targets = [np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
                   for _ in nodes]
        targets[0] = I
        for lag in (1,11):
            for c in (0.,.71*np.exp(.3j)):
                F = lambda z: bridge(z,nodes,targets,c,lag)
                sample = np.max(abs(F(nodes)-np.stack(targets)))
                z = np.exp(2j*np.pi*(np.arange(997)+.37)/997)
                A = F(z)
                unitary = np.max(abs(A@A.conj().transpose(0,2,1)-I))
                off = norm(F(z[:1])-targets[0])
                assert max(unitary,sample)<1e-9
                for n in (16,32,64,128):
                    # Cauchy coefficients on an interior circle control aliasing from slow tails.
                    radius = .65
                    w = radius*np.exp(2j*np.pi*np.arange(n)/n)
                    coef = np.fft.fft(F(w),axis=0)[:lag]/(n*radius**np.arange(lag))[:,None,None]
                    coef[0] -= c*I
                    err = norm(coef)
                    if n==128:
                        assert err<1e-6
                    rows.append(dict(nodes=len(nodes),lag=lag,c=abs(c),n=n,
                                     sample_error=sample,unitary_error=unitary,
                                     first_probability=abs(c)**2,prefix_error=err,off_grid_gap=off))
    save("colors-matrix",rows)


def bands(fixed=False):
    # Smooth the target *power* by a positive Fejer kernel. Construct a finite outer
    # amplitude via the log spectrum and check by direct coefficient propagation.
    rows = []
    for order in (1,4,16,64,256,1024):
        for n in (4096,16384,65536):
            c = np.zeros(n)
            k = np.arange(1,order+1)
            c[0] = .45
            c[k] = .72*np.sin(k*np.pi/2)/(np.pi*k)*(1-k/(order+1))
            if fixed:
                # Follow-up control. Restore the two exact mean powers after smoothing.
                c[k] *= .36/(4*np.sum(c[k]*np.sin(k*np.pi/2)/(np.pi*k)))
            c[-k] = c[k]
            p = np.fft.fft(c).real
            if fixed and order in (1,4):
                assert min(p)<0
                rows.append(dict(order=order,n=n,high=.81,low=.09,first="",bound=.27,total="",
                                 power_error="",grid_min=min(p)))
                continue
            assert min(p)>0 and max(p)<1
            if fixed:
                assert abs(4*np.sum(c[k]*np.sin(k*np.pi/2)/(np.pi*k))-.36)<1e-12
            logc = np.fft.ifft(np.log(p)).real
            h = np.zeros(order+1)
            h[0] = np.exp(logc[0]/2)
            for j in range(1,len(h)):
                h[j] = (k[:j]*logc[1:j+1])@h[j-1::-1]/j
            err = np.max(abs(abs(np.fft.fft(h,n))**2-p))
            high = c[0]+4*np.sum(c[k]*np.sin(k*np.pi/2)/(np.pi*k))
            low = .9-high
            if n==65536:
                assert err<1e-6 and abs(h@h-.45)<1e-9
            first = h[0]**2
            assert first<=np.sqrt(high*low)+1e-9
            rows.append(dict(order=order,n=n,high=high,low=low,first=first,
                             bound=np.sqrt(high*low),total=h@h,power_error=err,grid_min=min(p)))
    save("colors-fixed" if fixed else "colors-bands",rows)


def trials():
    rows = []
    for n,seed in ((4096,3118001),(32768,3118002)):
        rng = np.random.default_rng(seed)
        for name,first in (("outer_limit",.27),("switched_flash",.45)):
            p = np.array([.81,.09,first])
            y = rng.binomial(n,p)
            l,h = binom.interval(1-.01/12,n,p)
            assert np.all((l<=y)&(y<=h))
            r = y/n
            threshold = np.sqrt(np.prod(np.minimum(1.,r[:2]+.02)))+.02
            for kind,a,b,c,d in zip(("high","low","first"),p,y,l,h):
                rows.append(dict(seed=seed,n=n,model=name,setting=kind,p=a,yes=b,no=n-b,
                                 rate=b/n,low=int(c),high=int(d),
                                 reject=int(r[2]>threshold) if n==32768 else ""))
    assert 6*np.exp(-2*32768*.01**2)<.01
    assert .45-.04>np.sqrt((.81+.04)*(.09+.04))
    save("colors-test",rows)


if __name__=="__main__":
    rings()
    matrices()
    bands()
    bands(True)
    trials()
