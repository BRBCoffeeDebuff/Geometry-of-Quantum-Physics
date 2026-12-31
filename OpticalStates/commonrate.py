"""44A. Sharp constraints between two mean binary probabilities on a sphere."""
from fractions import Fraction as F
from math import pi,log,ceil,sqrt
import numpy as np
from scipy.optimize import linprog
from scipy.special import eval_legendre,sph_harm_y
from scipy.spatial.transform import Rotation
from common import save
from seventyrate import bump
from threepoints import K

edge = F(-1,2)
targets = [F(2,5),F(1,5),F(-3,5)]


def values(x,L):
    p = [F(1),x]
    for l in range(1,L):
        p.append(((2*l+1)*x*p[-1]-l*p[-2])/(l+1))
    return p


def envelope(x,odd,L=100):
    p,q = values(x,L),values(edge,L)
    c = {l:(p[l]-x)/(q[l]-edge) for l in range(L+1) if l!=1 and (not odd or l%2)}
    a,b = min(c,key=c.get),max(c,key=c.get)
    # Bernstein with sin(theta)>=.8 and pi>3.14. For l>=101 take 9/100.
    assert F(2,1)/(F(314,100)*F(4,5)*F(203,2))<F(9,100)**2
    tail = [(u-x)/(v-edge) for u in [F(-9,100),F(9,100)] for v in [F(-9,100),F(9,100)]]
    assert c[a]<min(tail)<=max(tail)<c[b]
    return dict(x=float(x),odd=odd,low=a,high=b,low_ratio=str(c[a]),high_ratio=str(c[b]),
                lower=float(c[a]),upper=float(c[b]),tail_min=float(min(tail)),tail_max=float(max(tail)),
                interval=float(min(q[a]-edge,q[b]-edge)/2))


def lp(x,odd,L,d):
    l = np.arange(1 if odd else 0,L+1,2 if odd else 1)
    A = np.stack([np.ones(len(l)),eval_legendre(l,-.5)])
    ans = []
    for sign in [1,-1]:
        c = sign*eval_legendre(l,x)
        r = linprog(c,A_eq=A,b_eq=[1,-.5+2*d],method="highs")
        assert r.success
        ans.append((1+r.fun*sign)/2)
    return ans


def vectors(x,l):
    t = np.arccos(np.clip(x[:,2],-1,1))
    phi = np.arctan2(x[:,1],x[:,0])
    harmonics = sph_harm_y(l,np.arange(-l,l+1),t[:,None],phi[:,None])
    return np.column_stack([harmonics.real,harmonics.imag])*sqrt(4*pi/(2*l+1))


def realize(r,l,d,rng):
    n = 256
    rotations = Rotation.random(n,random_state=rng).as_matrix()
    x = r["x"]
    points = np.array([[0.,0.,1.],[sqrt(.75),0.,-.5],[sqrt(1-x*x),0.,x]])
    a = (points@rotations).reshape(-1,3)
    v = vectors(a,l)
    w = d*2/float(values(edge,max(l,1))[l]-edge)
    features = np.column_stack([a*sqrt(1-w),v*sqrt(w)])
    u = features.reshape(n,3,-1)
    tables = (1+u@u.swapaxes(1,2))/2
    gram = features[:90]@features[:90].T
    ref = (1+x)/2+d*(r["lower"] if l==r["low"] else r["upper"])
    discrepancy = max(np.max(abs(tables[:,0,1]-.25-d)),np.max(abs(tables[:,0,2]-ref)))
    assert discrepancy<1e-9
    return dict(x=x,odd=r["odd"],l=l,mass=w,d=d,actual=tables[:,0,2].mean(),
                expected=ref,error=discrepancy,min_eig=np.linalg.eigvalsh(gram).min())


def anisotropic(rng):
    # Change longitude by height. Check common geometry without covariance.
    raw = []
    for n in [1000,10000,100000]:
        U = Rotation.random(n,random_state=rng).as_matrix()
        x = U[:,2,:]
        def contrast(t):
            y = U[:,0,:]*sqrt(1-t*t)+t*x
            cross = (x[:,0]-1j*x[:,1])*(y[:,0]+1j*y[:,1])
            return x[:,2]*y[:,2]+(cross*np.exp(1j*pi*(y[:,2]-x[:,2]))).real
        e,r = (1+contrast(-.5))/2,(1+contrast(.4))/2
        d = e.mean()-.25
        raw.append(dict(n=n,delta=d,d_se=np.std(e,ddof=1)/sqrt(n),target=r.mean(),
                        target_se=np.std(r,ddof=1)/sqrt(n),minimum=r.min(),maximum=r.max(),
                        lo=.7-2.432*d,hi=.7+.4*d))
    save("commonrate-rotation",raw)


def main():
    rows,exact,numeric,arrows = [],[],[],[]
    rng = np.random.default_rng(4401)
    for x in targets:
        for odd in [0,1]:
            r = envelope(x,odd)
            print(r)
            exact.append(r)
            for d in [1e-4,.005,.05]:
                pred = (1+float(x))/2+d*np.array([r["lower"],r["upper"]])
                for L in [3,5,7,12,13,20,32,60,100]:
                    q = lp(float(x),odd,L,d)
                    err = max(abs(q-pred))
                    numeric.append(dict(x=float(x),odd=odd,L=L,d=d,low=q[0],high=q[1],err=err))
                    if L>=max(r["low"],r["high"]):
                        assert err<1e-9
            for l in [r["low"],r["high"]]:
                arrows.append(realize(r,l,.005,rng))
            for d in np.linspace(0,.01,101):
                rows.append(dict(x=float(x),odd=odd,delta=d,
                            low=(1+float(x))/2+d*r["lower"],high=(1+float(x))/2+d*r["upper"]))
    save("commonrate-exact",exact)
    save("commonrate-data",rows)
    save("commonrate-lp",numeric)
    save("commonrate-arrows",arrows)
    anisotropic(rng)
    controls = []
    u = rng.normal(size=(96,3))
    u /= np.linalg.norm(u,axis=1,keepdims=True)
    for label,f in [("plateau",lambda z:K(z,"plateau")),("bump",bump),
                    ("P101",lambda z:eval_legendre(101,z)),("P13",lambda z:eval_legendre(13,z)),
                    ("P4",lambda z:eval_legendre(4,z))]:
        g = f(u@u.T)
        d = (1+f(-.5))/2-.25
        p = (1+f(.4))/2
        controls.append(dict(label=label,delta=d,p=p,complement=f(.4)+f(-.4),
                             min_eig=np.linalg.eigvalsh(g).min(),lo=.7-2.432*d,hi=.7+.4*d))
    save("commonrate-controls",controls)
    sizes = []
    for mode,R in [("three_shapes",None),("common",2.432),("odd",-exact[1]["lower"])]:
        for eta in [0.,.0001,.0005,.001,.002]:
            d = 1e-5 if R is None else (.008-eta)/R-eta
            ok = d>0 and (R is not None or eta==0)
            sizes.append(dict(mode=mode,bias=eta,edge=d if ok else "NA",
                         bound_systematic=d/10 if ok else "NA",gate=.25+d/2 if ok else "NA",
                         n=ceil(log(500)/(2*(.4*d)**2)) if ok else "NA"))
    save("commonrate-sampling",sizes)
    one = []
    for name,d in [("common",.008/.4),("odd",None)]:
        one.append(dict(mode=name,delta=d if d else "unrestricted",
                gate=.25+d/2 if d else "NA",
                n=ceil(log(500)/(2*(.4*d)**2)) if d else 0))
    save("commonrate-upper",one)


if __name__=="__main__":
    main()
