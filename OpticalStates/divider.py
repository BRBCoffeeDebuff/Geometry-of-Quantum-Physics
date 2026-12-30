"""44E. Compare independent splitter dynamics, reading histograms and noise budgets."""
from math import comb,pi,asin,sqrt
import numpy as np
from scipy.linalg import expm
from scipy.special import roots_legendre,expit
from scipy.stats import binom
from common import save

# Each sector gives probability, input number and amount per elementary transfer.
cases = dict(pair=[(1.,2,1.)], whole=[(1.,1,2.)], rescale=[(1.,2,3.7)],
             mixed=[(.2,0,1.),(.3,1,1.),(.5,4,1.)],
             incompatible=[(.5,1,1.),(.5,1,1.5)],
             fractional=[(1.,1,1.5)], odds=[(1.,2,1.)])


def model(u,name):
    p,q = np.sin(u)**2,np.cos(u)**2
    alpha = 1.5 if name=="fractional" else 1.
    offset = np.log(2.) if name=="odds" else 0.
    z = alpha*np.log(p/q)+offset
    r,s = expit(z),expit(-z)
    f,df,x,y = [],[],[],[]
    for weight,n,unit in cases[name]:
        for j in range(n+1):
            a = np.sqrt(weight*comb(n,j)*r**j*s**(n-j))
            f.append(a)
            df.append(a*alpha*(j-n*r)/np.sqrt(p*q))
            x.append(j*unit)
            y.append((n-j)*unit)
    return np.stack(f),np.stack(df),np.array(x),np.array(y)


def budget(name,n,h):
    t,w = roots_legendre(n)
    u = (1+t)*pi/4
    p,q = np.sin(u)**2,np.cos(u)**2
    w *= pi/2*np.sqrt(p*q)
    f,df,x,y = model(u,name)
    if h:
        step = np.minimum(h,.35*np.minimum(u,pi/2-u))
        df = (model(u+step,name)[0]-model(u-step,name)[0])/(2*step)
    z = (x[:,None]*q-y[:,None]*p)/np.sqrt(p*q)
    mu = ((x+y)@f**2)@w
    c = np.sum(df**2,axis=0)@w
    d = np.sum((z*f)**2,axis=0)@w
    bias = np.sum(z*f**2,axis=0)**2@w
    centered = d-bias
    residual = np.sum((df-z*f)**2,axis=0)@w
    assert abs(f**2 @ w @ (x+y)-mu)<1e-10
    return dict(law=name,n=n,h=h,mu=mu,C=c,D=d,centered=centered,
                lower=mu/c,upper=d/mu,slack=c*d-mu**2,
                residual=residual,centered_residual=c+centered-2*mu,
                identity_error=abs(residual-(c+d-2*mu)))


def wave():
    # A real skew generator of a passive two-mode rotation in a number sector.
    rows = []
    for n in [0,1,2,4,9]:
        links = np.sqrt((n-np.arange(n))*(1+np.arange(n)))
        g = np.diag(links,-1)-np.diag(links,1)
        for p in [0.,.1,.33,.5,.7,.97,1.]:
            a = expm(g*asin(sqrt(p)))[:,0]
            exact = binom.pmf(np.arange(n+1),n,p)
            for j in range(n+1):
                rows.append(dict(n=n,p=p,x=j,y=n-j,from_wave=a[j]**2,
                                 reference=exact[j],error=abs(a[j]**2-exact[j])))
    assert max(r["error"] for r in rows)<1.e-12
    save("divider-wave",rows)


def main():
    wave()
    data,refinement,curve = [],[],[]
    for name in cases:
        fine = budget(name,384,0.)
        data.append(fine)
        assert fine["identity_error"]<1e-9
        for n,h in [(n,0.) for n in [4,8,16,32,64,128]]+[(128,h) for h in [.03,.003,.0003,.00003]]:
            row = budget(name,n,h)
            row["max_change"] = max(abs(row[k]-fine[k]) for k in ("mu","C","D","centered"))
            refinement.append(row)
        assert row["max_change"]<1e-7
        ps = np.arange(1,200)/200
        f,df,x,y = model(np.arcsin(np.sqrt(ps)),name)
        for p,m,sp in zip(ps,x@f**2,np.sum(df**2,axis=0)):
            curve.append(dict(law=name,p=p,mean=m,share=m/fine["mu"],speed2=sp))
    for r in data:
        if r["law"] in ("odds","fractional"):
            assert abs(r["centered_residual"])<1e-8 and r["slack"]>.01
        elif r["law"]=="incompatible":
            assert r["slack"]>.01
        else:
            assert abs(r["slack"])<1.e-8
    save("divider-data",data)
    save("divider-convergence",refinement)
    save("divider-curve",curve)
    test = []
    for n in range(1,1000):
        k = int(binom.isf(.01,n,.02))+1
        size,miss = binom.sf(k-1,n,.02),binom.cdf(k-1,n,.40)
        if size<.01 and miss<.01:
            test.append(dict(n=n,k=k,size=size,miss=miss))
            break
    assert test
    save("divider-test",test)
    print("Largest wave and derivative errors below tolerance.",test)


if __name__=="__main__":
    main()
