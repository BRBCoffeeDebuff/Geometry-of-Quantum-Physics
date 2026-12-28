"""Finite Gaussian examples at the declared gate. No use of limiting efficiency."""
import numpy as np
from scipy.integrate import quad_vec
from scipy.optimize import minimize, brentq
from scipy.stats import beta
from regions import grid, save
from quiet import reduce_mode,thermal,physical
from fixed import inputs
from fixed_read import solve

DARK = 1.e-4
A = -np.log(DARK)/(2*np.pi)


class Carrier:
    def __init__(self,centers,sigma,order=32):
        c = np.r_[centers,-np.array(centers)]
        self.c,self.s = c,sigma
        t,w = grid(order)
        k = (np.arange(-18,18)[:,None]+t).ravel()
        w = np.tile(w,36)
        modes = np.sqrt(2*np.pi)/sigma*np.exp(-.5*((k[:,None]-c[None,:])/sigma)**2)
        B = thermal(k)*w
        self.N = modes.T@(B[:,None]*modes)
        self.psi = (2*np.exp(-np.pi*k/2)*B)@modes
        m = .5*np.add.outer(c,c)
        diff = np.subtract.outer(c,c)
        O = 2*np.pi**1.5/sigma*np.exp(-(.5*diff/sigma)**2)
        t = m*m+sigma**2/2
        self.cost = O*(t+np.exp(.25/sigma**2)*np.cos(.5*diff/sigma**2)*(t+.25))

    def evaluate(self,amp):
        f = np.r_[amp,amp*0.]
        b = np.r_[amp*0.,amp]
        z,r = reduce_mode(f@self.N@f,b@self.N@b,f@self.N@b)
        f,b = f-z*b,b-z*f
        f /= np.sqrt(f@self.N@f)
        b /= np.sqrt(b@self.N@b)
        u,v = self.psi@f,self.psi@b
        hit = r+(1-r)*(u*u+r*v*v)
        return dict(dark=r,hit=hit,cost=(f@self.cost@f)/A,u=u,v=v,squeeze=z),f,b

    def direct(self,amp):
        # Current transition in ordinary time with t=tanh(s/2), and full
        # derivative cost from both signs. Truncate only after Gaussian decay.
        rec,f,b = self.evaluate(amp)
        def kernel(s):
            t = np.tanh(.5*s)
            y = np.exp(-.5*(s*self.s)**2-1j*self.c*s)
            deriv = f@(y*(-s*self.s**2-1j*self.c))
            z = 1/np.cosh(s/2)**2/(1-1j*t)**2
            return np.array([(f@y*z).real,(b@y*z).real,
                             2*np.pi*(1+np.cosh(s))*abs(deriv)**2/A])
        result = quad_vec(kernel,-42,42,epsabs=1.e-12,epsrel=1.e-12)[0]
        return np.max(abs(result-[rec["u"],rec["v"],rec["cost"]]))


def single(sigma):
    def test(c):
        return Carrier([c],sigma).evaluate(np.ones(1))[0]["dark"]-DARK
    c = brentq(test,.5,6.,xtol=1.e-14)
    return Carrier([c],sigma)


def mixture(centers,sigma):
    # Exploratory improvement at finite noise. Optimize only a construction,
    # never use the continuum optimum as a constraint or initialization.
    bank = Carrier(centers,sigma)
    def full(x):
        return np.r_[x[:2],1.,x[2:]]
    def state(x):
        return bank.evaluate(full(x))[0]
    def constraints(x):
        row = state(x)
        return (0.99999-row["dark"]/DARK,3.9999-row["cost"])
    sol = minimize(lambda x:-state(x)["hit"],np.zeros(len(centers)-1),
                   constraints=[dict(type="ineq",fun=constraints)],method="SLSQP",
                   bounds=[(-2.,2.)]*(len(centers)-1),
                   options=dict(ftol=1e-12,maxiter=500))
    return bank,full(sol.x),int(sol.status)


def main():
    records,weights = [],[]
    def append(name,bank,x,flag=0):
        rec,_,_ = bank.evaluate(x)
        assert rec["u"]**2+rec["v"]**2 < 1+1e-9
        test = bank.direct(x)
        c = bank.c[:len(x)]
        again = Carrier(c,bank.s,order=64).evaluate(x)[0]
        err = max(abs(rec[t]/again[t]-1) for t in ("dark","hit","cost"))
        assert err < 1e-6 and test < 1e-7
        records.append(dict(label=name,sigma=bank.s,**rec,
                       meets_cap=int(rec["cost"]<=4. and rec["dark"]<=DARK*(1+1e-9)),
                       direct_err=test,order_err=err,optimizer_status=flag))
        for a,b in zip(c,x):
            weights.append(dict(label=name,carrier=a,weight=b))
    for i,s in enumerate((.5/np.sqrt(np.log(3)),.5,.6,.7,.75,.8,1.)):
        append("single"+str(i),single(s),np.ones(1))
    for i,s in enumerate((.55,.7,.85)):
        append("mix"+str(i),*mixture([1.,1.5,2.,2.5,3.],s))
    save("sensitivity-profiles",records)
    save("sensitivity-carriers",weights)
    print("Example",records[4])
    print("Mixtures",[(r["label"],r["hit"],r["cost"],r["meets_cap"])
                       for r in records[-3:]])
    primary = records[4]
    planning(primary)
    c = next(r["carrier"] for r in weights if r["label"]=="single4")
    checks = []
    for cut in (128,256,1024,4096):
        v,b,m,p,q = physical(c,.75,1.,32768,32,cut,primary["squeeze"])
        checks.append(dict(cutoff=cut,ratio=b/v,plus=p/(v*A),minus=q/(v*A),
                           total_error=(p+q)/(v*A)-primary["cost"]))
    save("sensitivity-physical",checks)
    assert abs(checks[-1]["total_error"]) < 1.e-6 and checks[-1]["plus"] > 4.
    assert records[7]["meets_cap"] and records[7]["hit"]>.053


def planning(primary):
    # Two fixed devices, two independently randomized input states. Exact
    # central intervals with error .05/4 and allowance per probability.
    fixed = solve(*inputs(3),DARK,40)[0]
    data=[]
    for n in [500_000,2_000_000,5_000_000]:
        for name,row in (("single4",primary),("fixed26F",fixed)):
            for arm,key in (("vacuum","dark"),("photon","hit")):
                p = row[key]
                k = int(round(n*p))
                tail = .05/8
                lower = beta.ppf(tail,k,n-k+1)-1e-5
                upper = beta.ppf(1-tail,k+1,n-k)+1e-5
                data.append(dict(n=n,mode=name,arm=arm,mean=p,reference_count=k,
                                 lower=lower,upper=upper,radius=max(p-lower,upper-p)))
    save("sensitivity-gates",data)


if __name__=="__main__":
    main()
