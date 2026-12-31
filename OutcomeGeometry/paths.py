"""Joint law tests on a few controls, with explicitly hidden alternative outputs."""
from math import ceil,log,sqrt
import numpy as np
from scipy.stats import poisson
from common import save
from ramp import drive

L = np.array([1.4,.6])
DIRECTIONS = {"first":(1,0),"second":(0,1),"sum":(1,1),
              "irrational":(1,sqrt(2)),"held":(1,1.5)}
S = np.array([[0,1,-1],[-1,0,1],[1,-1,0]])
A = .02


def arrays(n):
    base = np.outer(*(drive(sqrt(x),n) for x in L))
    altered = base.copy()
    altered[:3,:3] += A*S
    # Array coefficients of (x-1)(y-1)(x^3-y^2).
    t = np.zeros_like(base)
    for i,j,c in ((3,0,1),(0,2,-1)):
        t[i:i+2,j:j+2] += c*np.array([[1,-1],[-1,1]])
    rational = base+.5*np.min(base[t<0])*t
    assert min(altered.min(),rational.min())>=0
    return {"reference":base,"six":altered,"rational":rational}


def project(z,p):
    # Separate exact integer coincidences within the small numerical support.
    _,order = np.unique(np.round(z.ravel(),11),return_inverse=True)
    return np.bincount(order.ravel(),weights=p.ravel())


def response(c,z,u):
    f = np.sqrt(c)*np.exp(-u*z)
    return f/np.linalg.norm(f)


def panel(n):
    laws = arrays(n)
    result = []
    for label,b in DIRECTIONS.items():
        x,y = np.indices((n,n))
        z = x*b[0]+y*b[1]
        ref = project(z,laws["reference"])
        for source,c in laws.items():
            proj = project(z,c)
            tv = .5*np.sum(abs(proj-ref))
            v = c[abs(z-1)<.15].sum()
            r = np.array([np.sum(c*x),np.sum(c*y)])
            a = np.exp(-2*.37*np.array(b))
            target = np.exp(L@(a-1))
            transform = np.sum(c*np.exp(-2*.37*z))
            match = (source=="reference" or label in ("first","second") or
                    (source=="six" and label=="sum") or
                    (source=="rational" and label=="held"))
            if n>=32:
                assert (tv<1e-9)==match and max(abs(r-L))<1e-9
                if match:
                    assert abs(transform-target)<1e-9
            result.append(dict(cutoff=n,source=source,direction=label,expected_match=match,
                               total_variation=tv,window=v,transform=transform,
                               error=transform-target,mean_error=max(abs(r-L))))
    return result


def check_path():
    out = []
    laws = arrays(32)
    for name,b in DIRECTIONS.items():
        b = np.array(b)
        z = (b[:,None,None]*np.indices((32,32))).sum(axis=0)
        for source,c in laws.items():
            for u in (0.,.2,.6,1.2):
                t = L*np.exp(-2*u*b)
                mean,W = t@b,t@(b*b)
                p = response(c,z,u)**2
                m = np.sum(z*p)
                var = np.sum(p*(z-m)**2)
                for h in (.01,.001,.0001,.00001,.000005):
                    if u==0:
                        # Forward derivative with second-order endpoint correction.
                        deriv = (-3*response(c,z,u)+4*response(c,z,u+h)-response(c,z,u+2*h))/(2*h)
                    else:
                        deriv = (response(c,z,u+h)-response(c,z,u-h))/(2*h)
                    speed2 = np.sum(deriv**2)
                    out.append(dict(direction=name,source=source,u=u,step=h,mean=m,
                                    target_mean=mean,variance=var,bound=W,speed2=speed2,
                                    numerical_error=speed2-var))
                    if h==.000005:
                        assert abs(speed2-var)<1e-9
    return out


def pair_swap():
    # Initial distributions matching any two specified nonparallel projected laws.
    out = []
    for name,w in [("axes",[[1,0],[0,1]]),("sum and mixed",[[1,1],[1,sqrt(2)]]),
                   ("two positive",[[1,2],[3,1]])]:
        w = np.array(w)
        step = np.linalg.solve(w,np.array([sum(w[0]),0]))
        v = np.ceil(np.max(abs(step)))*np.ones(2)
        a = np.array([v,v+1])
        b = np.array([v+step,v+1-step])
        assert np.min(b)>=0 and np.max(abs(a.mean(axis=0)-b.mean(axis=0)))<1e-10
        assert np.max(abs(np.sort(w@a.T)-np.sort(w@b.T)))<1e-10
        for before,after in zip(a,b):
            out.append(dict(paths=name,x=before[0],y=before[1],changed_x=after[0],changed_y=after[1],
                            before_1=w[0]@before,before_2=w[1]@before,after_1=w[0]@after,after_2=w[1]@after))
    return out


def main():
    rows = sum((panel(n) for n in (8,16,32,64)),[])
    save("paths-data",rows)
    save("paths-tilt",check_path())
    save("paths-swaps",pair_swap())
    gaps = []
    for k in (1,2,4,8,16,32,64,128):
        x,y = np.indices((k+1,k+1))
        for g in (sqrt(2),1.5,1.414):
            vals = np.sort((x+g*y).ravel())
            d = min(np.diff(vals))
            d = 0 if d<1.e-11 else d
            if g==sqrt(2):
                assert d>=1/((1+sqrt(2))*k)-1e-10
            gaps.append(dict(cutoff=k,rate=g,gap=d,tail_union=sum(poisson.sf(k,L))))
    save("paths-gaps",gaps)
    p = 1.4*np.exp(-2)
    for row in rows:
        if row["cutoff"]>=32 and row["direction"]=="irrational" and row["source"]!="rational":
            assert abs(row["window"]-p+A*(row["source"]=="six"))<1e-9
    save("paths-test",[dict(reference=p,changed=p-A,threshold=p-A/2,bias=.002,risk=.01,
                            trials=ceil(log(100)/(2*(A/2-.002)**2)))])


if __name__=="__main__":
    main()
