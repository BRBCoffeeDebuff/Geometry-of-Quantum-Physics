"""43Y. Four-setting consistency, one-angle calibration and a three-setting impostor."""
from math import pi,sqrt
import numpy as np
from scipy.special import eval_legendre,roots_legendre
from scipy.spatial.transform import Rotation
from scipy.stats import binom
from common import save

triad = np.array([[1.,0.,0.],[-.5,sqrt(3)/2,0.],[-.5,-sqrt(3)/2,0.]])
test = np.array([sqrt(3)/2,0.,.5])
laws = ["linear","cube","P5","P11","plateau","circle","miss"]


def K(x,law):
    x = np.clip(x,-1,1)
    if law=="linear": return x
    if law=="cube": return x**3
    if law=="circle": return np.cos(5*np.arccos(x))
    if law=="miss": return .96*(1+x)-1
    if law.startswith("P"): return eval_legendre(int(law[1:]),x)
    if law=="plateau":
        d = np.arccos(x)
        a = np.minimum(d,pi-d)
        h = np.where(a<pi/6,2*a,np.maximum(pi/3,a))
        return np.sign(x)*np.cos(h)
    raise ValueError(law)


def diagnostic(G):
    s = G[...,:3,3].sum(axis=-1)
    rhs = 3+2*(G[...,0,1]+G[...,0,2]+G[...,1,2])
    return s,rhs,s*s-rhs


def gap():
    # Direct trine sum for normalized zonal harmonics. Rotate the test instead of the trine.
    rows = []
    for n,m in [(12,48),(40,64),(110,128),(110,256),(150,320)]:
        z,w = roots_legendre(n)
        phase = 2*pi*np.arange(m)/m
        q = np.sqrt(1-z[:,None]**2)*np.exp(1j*phase)
        u = np.stack([q.real,q.imag,np.broadcast_to(z[:,None],q.shape)],-1)
        dp = u@triad.T
        p1,p0 = dp,np.ones_like(dp)
        for l in range(101):
            vals = p0.sum(axis=-1)
            val = (2*l+1)*(w@(vals**2).mean(axis=-1))/2
            ref = 3+6*eval_legendre(l,-.5)
            rows.append(dict(n=n,m=m,l=l,direct=val,spectral=ref,error=abs(val-ref)))
            if l==0:
                p0,p1 = p1,(3*dp**2-1)/2
            else:
                p0,p1 = p1,((2*l+3)*dp*p1-(l+1)*p0)/(l+2)
    save("threepoints-gap",rows)
    errs = [d["error"] for d in rows if d["n"]>=110 and d["m"]>=256]
    print("max resolved error",max(errs))
    assert max(errs)<1e-10


def stress():
    rng = np.random.default_rng(43025)
    n = 30000
    tr = triad@Rotation.random(n,random_state=rng).as_matrix()
    t = rng.normal(size=(n,1,3))
    t /= np.linalg.norm(t,axis=-1,keepdims=True)
    m = np.concatenate([tr,t],axis=1)
    x = m@m.swapaxes(1,2)
    other = rng.normal(size=(n,3,3))
    other /= np.linalg.norm(other,axis=-1,keepdims=True)
    dots = other@other.swapaxes(1,2)
    y = np.vstack([triad,test])
    rows = []
    for law in laws:
        pair = K(x,law)
        s,rhs,defect = diagnostic(pair)
        check = K(y@y.T,law)
        g = K(dots,law)
        p = (1+K(dots[:,0,1],law))/2
        diff = (p-(1+dots[:,0,1])/2)**2
        for size in [300,3000,n]:
            v = defect[:size]
            rows.append(dict(law=law,n=size,pass120=(1+pair[:size,0,1].mean())/2,
                       diag=pair[:size,0,0].mean(),min3=np.linalg.eigvalsh(g[:size]).min(),
                       min4=np.linalg.eigvalsh(pair[:size]).min(),max_defect=v.max(),
                       violation=np.mean(v>1e-9),se=np.std(v>1e-9,ddof=1)/sqrt(size),
                       mse=diff[:size].mean(),mse_se=diff[:size].std(ddof=1)/sqrt(size),
                       heldout=diagnostic(check)[2],heldout_eig=np.linalg.eigvalsh(check).min()))
        if law=="plateau":
            assert rows[-1]["min3"]>-1e-11 and rows[-1]["heldout"]>.1
        if law in ("linear","cube","P5","P11"):
            assert rows[-1]["min4"]>-1e-10 and rows[-1]["max_defect"]<1e-10
    save("threepoints-stress",rows)


def predictions():
    save("threepoints-data",[dict(degrees=d,**{law:(1+K(np.cos(d*pi/180),law))/2 for law in laws})
                             for d in np.arange(0.,180.01,.5)])
    names = []
    for deg in [0,30,60,90,120,150,180]:
        x = np.cos(pi*deg/180)
        spin = np.array([np.cos(deg*pi/360),np.sin(deg*pi/360)])
        a = np.diag([1.,-1.])
        u = np.kron(np.kron(spin,spin),spin)
        parity = np.kron(np.kron(a,a),a)
        p = abs(spin[0])**2
        q = np.sum(u[np.diag(parity)>0]**2)
        assert abs(p-(1+x)/2)+abs(q-(1+x**3)/2)<1e-14
        names.append(dict(degrees=deg,one=p,three=q,miss4=.96*p,plateau=(1+K(x,"plateau"))/2))
    save("threepoints-pairs",names)
    p0,p1 = .25,7/16
    rules = []
    for f in [0,.05,.1,.2]:
        b = f*(p1-p0)
        for n in range(1,5000):
            k = int(binom.ppf(.99,n,p0+b))+1
            size,miss = binom.sf(k-1,n,p0+b),binom.cdf(k-1,n,p1-b)
            if max(size,miss)<=.01:
                rules.append(dict(p0=p0,p1=p1,bias=b,n=n,k=k,size=size,miss=miss))
                break
    save("threepoints-sampling",rules)
    print(rules[2])


def distortion():
    # Anisotropic response on the sphere. Use independent spherical integration and a
    # rotated trine average, keeping both marginals uniform.
    out = []
    for beta in [0,.01,.1,.5,1.,pi]:
        for n,m in [(5,8),(12,24),(24,64),(48,128)]:
            a,w = roots_legendre(n)
            w = w/2
            phi = 2*pi*np.arange(m)/m
            r = np.sqrt(1-a*a)
            z2 = -.5*a[:,None]+sqrt(3)/2*r[:,None]*np.cos(phi)
            x2 = -.5*r[:,None]-sqrt(3)/2*a[:,None]*np.cos(phi)
            y2 = sqrt(3)/2*np.sin(phi)
            match = (a[:,None]*z2+r[:,None]*((x2+1j*y2)*np.exp(1j*beta*(z2-a[:,None]))).real)
            delta = (1+w@match.mean(axis=-1))/2-.25
            # For independent heights the mean over relative longitude is analytic.
            err = (r[:,None]*r[None,:])**2*(1-np.cos(beta*(a[:,None]-a[None,:])))/4
            mse = w@err@w
            out.append(dict(beta=beta,n=n,m=m,excess=delta,mse=mse,
                            bound=min(1.,768*max(0.,delta))))
            if n==48: assert mse<=out[-1]["bound"]+1e-12
    save("threepoints-bias",out)


if __name__=="__main__":
    gap()
    stress()
    predictions()
    distortion()
