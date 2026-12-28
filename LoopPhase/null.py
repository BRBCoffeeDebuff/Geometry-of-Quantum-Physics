"""29F. Coherent optical residual, blocking and independent controls."""
import numpy as np
from numpy.linalg import norm
from scipy.linalg import expm
from scipy.stats import unitary_group
from scipy.special import gammaln
from common import save,read
from null_cost import plan,pair,BIAS

SEED = 2912061
TOL = 1.e-9


def mirror(v):
    """Reflection taking the first port to a real unit column v."""
    u = np.eye(len(v))[0]-v
    return np.eye(len(v))-2*np.outer(u,u)/(u@u)


def propagate(V,S,C,taps,last_only=False):
    # Full input and output path vectors, including the rejected ports.
    u = S[:,0]*taps
    if last_only:
        u[:-1] = 0
    fields = C@(V*u[:,None])
    power = np.sum(abs(fields)**2,axis=1)
    assert abs(power.sum()-norm(u)**2)<TOL
    return power


def waves():
    a,r2 = plan()
    L = sum(abs(a))
    S = mirror(np.sqrt(abs(a)/L))
    sign = np.sign(a)
    nominal,_,w = pair(.01)
    records = []
    for mesh in (16,32,64,128):
        u = np.arange(-10*mesh,10*mesh)/mesh
        start = np.exp(-u*u)
        start /= norm(start)
        shift = np.exp(-1j*np.pi*np.fft.fftfreq(len(u),1/mesh))
        plate = np.exp(1j*.9*u)
        V = [start]
        rev = plate*start
        orders = []
        for j in range(1,5):
            V.append(np.fft.ifft(np.fft.fft(V[-1])*shift))
            rev = np.fft.ifft(np.fft.fft(rev)*shift)
            orders.append(norm(plate*V[-1]-np.exp(1j*.45*j)*rev)**2/4)
        assert max(orders)<TOL
        V = np.array(V[:4])
        g = V.conj()@V.T
        j = np.arange(4)
        assert np.max(abs(g-np.exp(-.125*(j[:,None]-j[None,:])**2)))<TOL
        # A balanced splitter, one relative sign and a count in output zero.
        B = np.array([[1,1],[1,-1]])/np.sqrt(2.)
        pairpower = sum(abs(c)*propagate(V[[0,i+1]],B,B,np.array([1.,np.sign(c)]))[0]
                        for i,c in enumerate(w))/sum(abs(w))
        assert abs(pairpower-nominal)<TOL
        for variant,delta,gain in [("aligned",0.,np.ones(4)),
                                     ("phase",.05,np.ones(4)),
                                     ("phase",.12,np.ones(4)),
                                     ("phase",.25,np.ones(4)),
                                     ("imbalance",0.,np.array([1.,1.,.95,1.])),
                                     ("last_loss",0.,np.array([1.,1.,1.,.92])),
                                     ("common_loss",0.,.8*np.ones(4))]:
            taps = gain*sign*np.exp(1j*np.array([0.,0.,delta,0.]))
            counts = propagate(V,S,S.T,taps)
            last = propagate(V,S,S.T,taps,True)[0]
            mu = S[:,0]**2*taps
            assert abs(counts[0]-np.vdot(mu,g@mu).real)<TOL
            if variant=="aligned":
                assert abs(counts[0]*L**2-r2)<TOL and abs(last*L**2-1)<TOL
            records.append(dict(mesh=mesh,variant=variant,delta=delta,
                                port0=counts[0],port1=counts[1],port2=counts[2],port3=counts[3],
                                total=counts.sum(),last=last,pair=pairpower,
                                actual_residual=counts[0]/last,order4=orders[-1]))
    save("null-data",records)


def amplify(X,Y,v,theta):
    U = [v]
    z = Y@v
    alarms = []
    for j in range(1,5):
        U.append(X@U[-1])
        z = X@z
        alarms.append((norm(Y@U[-1]-np.exp(1j*j*theta)*z)/2)**2)
    return np.array(U[:4]),np.array(alarms)


def random_pulses():
    rng = np.random.default_rng(SEED)
    rows = []
    for i in range(360):
        m = 5+i%4
        psi = unitary_group.rvs(m,random_state=rng)[:,0]
        size = 10**rng.uniform(-3,0)
        def pulse():
            Z = unitary_group.rvs(m,random_state=rng)
            return expm(1j*size*(Z+Z.conj().T)/2)
        V,p = amplify(pulse(),pulse(),psi,rng.uniform(-size,size)*.25)
        if i%2:
            S = unitary_group.rvs(4,random_state=rng)
            C = unitary_group.rvs(4,random_state=rng)
            taps = rng.uniform(.4,1.,4)
        else:
            # Combination dominated by the difference of the last two copies.
            S = mirror(np.sqrt([.005,.005,.49,.50]))
            C = S.T
            taps = np.array([-1.,1.,-1.,1.])*np.exp(1j*rng.uniform(-.03,.03,4))
        q = propagate(V,S,C,taps)[0]
        rho = np.sqrt(propagate(V,S,C,taps,True)[0])
        d = np.sqrt(max(p[:3]))
        cap = min(1.,((np.sqrt(q)+2*d)/rho-d)**2)
        assert p[3]<=cap+TOL
        rows.append(dict(trial=i,rotation=size,combined=q,last_amplitude=rho,train=d*d,
                         upper=cap,holdout=p[3]))
    print("Nontrivial random bounds",sum(r["upper"]<1 for r in rows))
    save("null-random",rows)


def fail():
    X = np.roll(np.eye(5),1,axis=0)
    Y = np.diag(np.exp(.45j*np.arange(5)))
    Y[-1,-1] *= -1
    V,p = amplify(X,Y,np.eye(5)[0],.45)
    assert max(p[:3])<TOL and abs(p[3]-1)<TOL
    S = mirror(np.sqrt([.5,0.,0.,.5]))
    taps = np.array([-1.,0.,0.,1.])
    rows = []
    for variant in ("intact","mode_swap","one_pixel"):
        F = V.copy()
        if variant=="mode_swap":
            F[-1] = F[-1,[3,1,2,0,4]]
        def measured(last):
            out = S.T@(S[:,0,None]*taps[:,None]*F*np.array([not last]*3+[True])[:,None])
            if variant=="one_pixel":
                return abs((out[0,0]+out[0,3])/np.sqrt(2))**2
            return norm(out[0])**2
        q,last = measured(False),measured(True)
        assumed = min(1.,q/last)
        assert (assumed+TOL>=p[-1])==(variant=="intact")
        rows.append(dict(control=variant,combined=q,last=last,assumed_cap=assumed,
                         fourth=p[-1],training=max(p[:-1])))
    save("null-fail",rows)


def check_counts():
    # Independently sum the smaller binomial tail from its end near the mode.
    def tail(n,p,k,lower):
        j = k
        term = 1.
        total = 1.
        for _ in range(n):
            if lower:
                term *= j/(n-j+1)*(1-p)/p
                j -= 1
            else:
                term *= (n-j)/(j+1)*p/(1-p)
                j += 1
            total += term
            if term<1.e-15:
                break
        else:
            raise ArithmeticError
        logmass = (gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)
                   + k*np.log(p)+(n-k)*np.log1p(-p))
        return total*np.exp(logmass)
    # Use the recorded probabilities for a check after CSV rounding.
    for r in read("null-cost"):
        if r["test"] not in {"each_order","fourth","last_only","combined","ridge_0.01"}:
            continue
        if float(r["bias"]) not in (0.,BIAS) or r["status"]!="usable":
            continue
        n,k = int(r["launches"]),int(r["cutoff"])
        lower = r["sense"]=="at_most"
        size = tail(n,float(r["unsafe"]),k,lower)
        miss = tail(n,float(r["design"]),k+(1 if lower else -1),not lower)
        assert max(abs(size-float(r["size"])),abs(1-miss-float(r["power"])))<TOL


if __name__=="__main__":
    waves()
    random_pulses()
    fail()
    check_counts()
