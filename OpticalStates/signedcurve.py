"""43N. A four-arm ladder with a shared blank and fixed charge labels."""
from math import sqrt, exp, ceil, log, pi
from functools import lru_cache
import numpy as np
from scipy.linalg import expm
from common import save

wa = np.array([.25,.25,.5,0.])
wb = wa[::-1]
eye = np.eye(2)


def ladder(depth, w):
    # Arm order ++, +-, -+, --. Interior arms turn at the second step.
    N = 1+4*depth
    g = np.zeros(N, int)
    p = np.zeros((N,N), complex)
    for n in range(1,depth+1):
        for j,k in enumerate((n,n%2,-(n%2),-n)):
            b = 1+4*(n-1)+j
            a = b-4 if n > 1 else 0
            p[a,b] = p[b,a] = sqrt(n if a else w[j])
            g[b] = k
    return p,-1j*(g[:,None]-g[None,:])*p,g


def predictions(p,q):
    e = np.eye(len(p))[:,0]
    x,y = p@e,q@e
    v = np.stack([1j*x,1j*y],1)
    assert np.max(abs((v.conj().T@v).real-eye)) < 1e-12
    assert np.max(abs(v[0])) < 1e-12
    w = np.vdot(x,y).imag
    r = [np.linalg.norm((p+s*1j*q)@(x+s*1j*y))**2/8 for s in (1,-1)]
    m = 0.
    for theta in np.arange(9)*2*pi/9:
        h = p*np.cos(theta)+q*np.sin(theta)
        m += np.linalg.norm(h@(h@e))**2/9
    f = np.stack([p@x,(p@y+q@x)/2,q@y],1)
    t = -(v.conj().T@f).real
    b = t[:,0]@t[:,2]-t[:,1]@t[:,1]
    return dict(plus=r[0],minus=r[1],mean4=m,omega=w,detT=b,
                corrected=m-1.5*sum(r)+3*w*w-b,naive=3*(1-r[0]))


def pulse(p,q,u,v):
    return expm(1j*(u*p+v*q))[:,0]


def intrinsic(p,q,h):
    # Differentiate the measured family of projectors, then its metric.
    def deriv(f,x,i):
        d = h*eye[i]
        return (8*(f(*(x+d))-f(*(x-d)))-f(*(x+2*d))+f(*(x-2*d)))/(12*h)
    @lru_cache(None)
    def projector(u,v):
        s = pulse(p,q,u,v)
        return np.outer(s,s.conj())
    @lru_cache(None)
    def metric(u,v):
        d = np.stack([deriv(projector,np.array([u,v]),k).ravel() for k in range(2)])
        return (d.conj()@d.T).real/2
    def connect(u,v):
        dg = np.array([deriv(metric,np.array([u,v]),k) for k in range(2)])
        lower = (dg + dg.transpose(1,0,2) - dg.transpose(1,2,0))/2
        return np.einsum("lk,ijk->lij",np.linalg.inv(metric(u,v)),lower)
    gamma = connect(0.,0.)
    dx,dy = [deriv(connect,np.zeros(2),k) for k in range(2)]
    vector = (dx[:,1,1]-dy[:,0,1]+gamma[:,0,:]@gamma[:,1,1]-gamma[:,1,:]@gamma[:,0,1])
    return metric(0.,0.)[0]@vector/np.linalg.det(metric(0.,0.))


def calibrated():
    h = np.array([[[.3,1,0,0],[1,.2,1j,.1], [0,-1j,-.4,1.2],[0,.1,1.2,.7]],
                  [[-.5,.4-.6j,1.3,0],[.4+.6j,.9,.4,-.6j],
                   [1.3,.4,.2,1j],[0,.6j,-1j,-.3]]])
    h -= h[:,0,0,None,None]*np.eye(4)
    f = h[:,:,0]
    return np.einsum("ij,jkl->ikl",np.linalg.inv(np.linalg.cholesky((f.conj()@f.T).real)),h)


def grid(depth):
    points = [(0.,0.),(.3,.9),(.54,-.7),(1.,0.),(0.,1.),(-1.1,.6),(.2,.4)]
    grams = []
    out = {}
    for label,w in (("A",wa),("B",wb)):
        p,q,k = ladder(depth,w)
        vec = np.stack([pulse(p,q,u,v) for u,v in points],1)
        gram = vec.conj().T@vec
        grams.append(gram)
        ps = abs(vec[:,3])**2
        out["plus2"+label] = ps[5]
        out["minus2"+label] = ps[8]
        out["blank"+label] = ps[0]
    gauss = np.max(abs(grams[0][0]-[exp(-(x*x+y*y)/2) for x,y in points]))
    return dict(depth=depth,**out,gaussian_error=gauss,second_error=abs(out["plus2A"]-exp(-1)/8),
                fidelity_error=np.max(abs(abs(grams[0])**2-abs(grams[1])**2)),
                phase_sensitive=np.max(abs(grams[0]-grams[1])))


def main():
    examples = [("A",*ladder(3,wa)[:2]),("B",*ladder(3,wb)[:2]),
                ("interior",*ladder(3,[.2,.3,.4,.1])[:2]),
                ("qubit",np.array([[0.,1],[1,0]]),np.array([[0.,-1j],[1j,0.]])),
                ("held",*calibrated())]
    allrows = []
    for name,p,q in examples:
        d = predictions(p,q)
        for h in [.06,.03,.015,.0075,.00375,.001875,.0009375]:
            K = intrinsic(p,q,h)
            allrows.append(dict(example=name,step=h,**d,measured=K,error=abs(K-d["corrected"])))
        assert allrows[-1]["error"] < 1e-5, allrows[-1]
        print(allrows[-1])
    save("signedcurve-data",allrows)
    sizes = [grid(n) for n in [2,3,4,6,8,10,12,16,20]]
    assert max(r["fidelity_error"] for r in sizes)<1e-12
    assert max(sizes[-1][k] for k in ("gaussian_error","second_error")) < 1e-12
    save("signedcurve-depth",sizes)
    rows = []
    for r in np.linspace(0.,2.,81):
        rec = dict(radius=r,exact=r**4*exp(-r*r)/8)
        for label,w in (("A",wa),("B",wb)):
            p,q,k = ladder(16,w)
            s = pulse(p,q,r,0.)
            rec["survival"+label] = abs(np.vdot(s,pulse(p,q,0.,r)))**2
            rec["plus2"+label] = abs(s[5])**2
            rec["minus2"+label] = abs(s[8])**2
        rows.append(rec)
    save("signedcurve-pulse",rows)
    gap = exp(-1)/8
    stats = []
    for frac in [0,.05,.1,.2]:
        margin = gap*(.5-frac)
        n = ceil(log(100)/(2*margin**2))
        stats.append(dict(bias=frac*gap,shots=n,cut=gap/2,tail=exp(-2*n*margin**2)))
    print(stats[2])
    save("signedcurve-sampling",stats)


if __name__ == "__main__":
    main()
