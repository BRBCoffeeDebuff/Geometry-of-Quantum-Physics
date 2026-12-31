"""Linear two-surface responses and joint quadrature laws in action units."""
from math import sqrt,cos,sin,acos,exp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import eval_laguerre
from scipy.stats import chi2
from common import save

I = np.eye(2)
Z = np.zeros((2,2))
J = np.array([[0.,-1.],[1.,0.]])
SEED = 3002201


def mapping(eta,phi):
    t,r = sqrt(eta),sqrt(1-eta)
    R = cos(phi)*I+sin(phi)*J
    return np.block([[-r*I,t*I],[t*R,r*R]])


def evolve(eta,phi,h):
    # Integrate a mixer over a unit interval then rotate the transmitted mode.
    g = acos(sqrt(eta))
    mix = np.block([[Z,g*I],[-g*I,Z]])
    delay = np.block([[phi*J,Z],[Z,Z]])
    x = np.eye(4)
    for A in (mix,delay):
        y = solve_ivp(lambda s,v:(A@v.reshape(4,4)).ravel(),(0,1),x.ravel(),
                      method="RK45",rtol=1e-11,atol=1e-13,max_step=h)
        assert y.success
        x = y.y[:,-1].reshape(4,4)
    return x[[2,3,0,1]]


def doubled(eta,phi):
    # Stationarity on (outgoing wave, tap, later wave) and response multipliers.
    t,r = sqrt(eta),sqrt(1-eta)
    R = cos(phi)*I+sin(phi)*J
    L = np.block([[I,Z,Z],[Z,I,Z],[-R,Z,I]])
    incoming = np.block([[t*I,r*I,Z],[-r*I,t*I,Z],[Z,Z,I]])
    H = np.block([[np.zeros_like(L),L.T],[L,np.zeros_like(L)]])
    assert sum(np.linalg.eigvalsh(H)<0)==6
    sol = np.linalg.solve(H,np.vstack([np.zeros_like(L),incoming]))
    assert np.max(abs(sol[6:]))<1e-10
    return sol[2:6]


def thermal(k,a,var,N):
    occ = var/a-.5
    assert occ>=0
    rat = occ/(1+occ)
    x = a*(k@k)/2
    n = np.arange(N)
    return exp(-x/2)*(1-rat)*np.dot(rat**n,eval_laguerre(n,x))


def main():
    settings = [(.64,.73,.5),(.64,.73,.85),(0.,.73,.5),(1.,.73,.5),(.37,-.42,.5)]
    rows,chars,sim = [],[],[]
    rng = np.random.default_rng(SEED)
    n = 65536
    lo,hi = chi2.ppf([.005/(3*len(settings)),1-.005/(3*len(settings))],n)/n
    for eta,phi,w in settings:
        M = mapping(eta,phi)
        dynamic = evolve(eta,phi,.02)
        error = np.max(abs(M-dynamic))
        refine = np.max(abs(dynamic-evolve(eta,phi,.1)))
        assert error<1e-8 and refine<1e-6
        K = doubled(eta,phi)
        assert np.max(abs(M-K[:,:4]))<1e-9
        assert np.max(abs(K[:,4:]-np.vstack([Z,I])))<1e-9
        assert np.max(abs(M.T@M-np.eye(4)))<1e-10
        for name,S,E in (("thermal",.8*I,w*I),
                         ("squeezed",np.diag([.4,1.6]),np.array([[w+.25,.25],[.25,w]]))):
            V = M@np.block([[S,Z],[Z,E]])@M.T
            back = M.T@V@M
            bound = 2*sqrt(min(np.linalg.det(back[:2,:2]),np.linalg.det(back[2:,2:])))
            for a in (1.,.5,1.2,.63):
                herm = V-.5j*a*np.kron(I,J)
                ev = np.linalg.eigvalsh(herm)[0]
                assert (ev>=-1e-9)==(a<=bound+1e-9)
                rows.append(dict(eta=eta,phi=phi,port=w,shape=name,gain_Q=K[2,0],
                                 gain_P=K[3,0],reverse_gain=K[0,4],trial_scale=a,
                                 upper=bound,min_eig=ev,possible=int(ev>=-1e-9),
                                 ode_error=error,refinement=refine))
                if name!="thermal" or ev < -1e-9:
                    continue
                diffs = []
                for z in rng.normal(size=(45,4)):
                    k = M.T@z
                    exact = np.exp(-z@V@z/2)
                    f = lambda depth:thermal(k[:2],a,.8,depth)*thermal(k[2:],a,w,depth)
                    diffs.append((abs(exact-f(100)),abs(f(100)-f(48))))
                err,change = np.max(diffs,axis=0)
                assert err<1e-8 and change<1e-6
                chars.append(dict(eta=eta,phi=phi,port=w,scale=a,fock_error=err,cutoff_change=change))
        x = rng.normal(size=(n,4))*np.sqrt([.8,.8,w,w])
        out = x@dynamic.T
        Raxis = np.array([cos(phi),sin(phi)])
        tap,y = out[:,0],out[:,2:]@Raxis
        t,r = sqrt(eta),sqrt(1-eta)
        port = t*tap+r*y
        # Turning the tap sign around spoils the inverse even in a lossless system.
        broken = -t*tap+r*y
        wrong = (2*r*t)**2*.8+(r*r-t*t)**2*w
        for label,v,truth in (("tap",tap,r*r*.8+t*t*w),("reconstructed",port,w),
                              ("sign_error",broken,wrong)):
            mean = np.mean(v*v)
            assert lo*truth<=mean<=hi*truth
            sim.append(dict(eta=eta,phi=phi,port=w,case=label,n=n,theory=truth,
                            sample=mean,lower=truth*lo,upper=truth*hi))
    save("surface-data",rows)
    save("surface-fock",chars)
    save("surface-sample",sim)
    n = 512
    size = chi2.sf(n*.66/.52,n)
    power = chi2.sf(n*.66/.83,n)
    assert size<.005 and power>.95
    save("surface-test",[dict(n=n,threshold=.66,size=size,power=power)])


if __name__=="__main__":
    main()
