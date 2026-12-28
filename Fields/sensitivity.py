"""Limiting one-mode frontier in the strip and a separate frequency-basis test."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq,minimize
from scipy.linalg import solve
from regions import save


def constant(a):
    # Maximum squared integral of v(z) times exp(-pi*a*z).
    return (a/(1-a))**(-a)/(2*(1-a)*np.sin(np.pi*a))


def expectation(a,func):
    # Normalized harmonic measure on the upper line. Fold across s=0.
    c = np.sin(np.pi*a)/(np.pi*(1-a))
    def term(s):
        w = 2*np.sinh(s/2)**2
        return c*func(w)/(w+2*np.sin(np.pi*a/2)**2)
    return quad(term,0,120,points=[1.,4.,10.,20.,40.,80.],
                epsabs=1.e-13,epsrel=2.e-12,limit=300)[0]


def boundary(a,logk):
    k = np.exp(logk)
    # Use complementary integrals for stability in either tail.
    b = expectation(a,lambda w:k/(w+k))
    excess = expectation(a,lambda w:k*w/(w+k))/b
    divergence = np.log(b)+expectation(a,lambda w:np.log1p(w/k))
    power = np.exp(-(1-a)*divergence)
    return excess+2,power,b/k


def frontier(a,L):
    x = brentq(lambda x:boundary(a,x)[0]-L,-15.,60.,xtol=2.e-12)
    _,power,Z = boundary(a,x)
    return power,x,Z


def basis(a,L,step,sigma,end,start):
    # v(z)=sum_i b_i exp(-(z-t_i)^2/(2*sigma^2))/(pi*sigma^2)^.25
    # Diagonal rescaling does not change the span.
    t = np.arange(int(round(start/step)),int(round(end/step))+1)*step
    d = np.subtract.outer(t,t)
    N = np.exp(-.25*(d/sigma)**2)
    B = N*np.exp(-np.pi*np.add.outer(t,t)+(np.pi*sigma)**2)
    W = N*(np.exp(.25/sigma**2)*np.cos(d/(2*sigma**2))-1)
    h = np.sqrt(2*sigma*np.sqrt(np.pi))*np.exp(-np.pi*a*t+.5*(np.pi*a*sigma)**2)
    forms = np.stack((N,B,W/(L-2)))
    scale = np.sqrt(np.diag(sum(forms)))
    forms /= np.outer(scale,scale)
    h /= scale

    def evaluate(logits,full=False):
        y = np.r_[logits,0.]
        w = np.exp(y-y.max())
        w /= w.sum()
        G = np.einsum("i,ijk->jk",w,forms)
        v = solve(G,h,assume_a="pos")
        val = v@h
        norms = np.array([v@M@v for M in forms])
        if full:
            v /= np.sqrt(norms.max())
            return (v@h)**2/constant(a),val/constant(a),norms/norms.max(),np.linalg.cond(G)
        return val,-(w*(norms-val))[:2]

    opt = minimize(evaluate,[0.,0.],method="L-BFGS-B",jac=True,
                   bounds=[(-28,28)]*2,options=dict(ftol=1.e-15,gtol=1.e-12))
    p,dual,fields,cond = evaluate(opt.x,True)
    return dict(alpha=a,cap=L,first=start,last=end,step=step,width=sigma,size=len(t),primal=p,
                dual_in_span=dual,number=fields[0],noise=fields[1],excess=fields[2],
                condition=cond,optimizer_status=int(opt.status))


def gaussian(a,L):
    sig2 = .25/np.log(L-1)
    return 2*np.sqrt(np.pi*sig2)*np.exp(-np.pi**2*a*(1-a)*sig2)/constant(a)


def main():
    assert abs(boundary(.5,np.log(2))[2]-(1-2/np.pi))<1.e-10
    rows,checks,tail = [],[],[]
    for a in (.5,.25,.75):
        for L in (2.5,3.,4.,6.,10.):
            eff,x,Z = frontier(a,L)
            for start,end,step,sigma in [(-2,3,.25,.30),(-2,7,.25,.30),(-2,14,.25,.30),
                                         (-2,14,.2,.25),(-2,14,.16,.20),
                                         (-7,14,.25,.30),(-14,14,.25,.30),
                                         (-14,14,.2,.25),(-14,14,.16,.20)]:
                item = basis(a,L,step,sigma,end,start)
                item["difference"] = eff-item["primal"]
                checks.append(item)
                assert item["difference"] > -1.e-6
            best = max(z["primal"] for z in checks[-9:])
            # A Gaussian using less than the cap may be better.
            gauss = gaussian(a,max(L,2.0001))
            rows.append(dict(alpha=a,cap=L,efficiency=eff,log_kappa=x,Z=Z,
                             gaussian_full_budget=gauss,best_basis=best,
                             shortfall=eff-best))
            if L==4.:
                print(rows[-1])
                if a==.5:
                    assert abs(best-eff)<.005
        for x in (1.,2.,4.,6.,8.,10.,12.,14.,16.,18.,20.,22.):
            L,p,_ = boundary(a,x)
            tail.append(dict(alpha=a,log_kappa=x,cap=L,efficiency=p,
                             loss_scaled=np.exp(x)*(1-p),prediction=np.sin(np.pi*a)/np.pi,
                             leading_slope=np.sin(np.pi*a)/(np.pi*(1-a))))
    save("sensitivity-limits",rows)
    save("sensitivity-basis",checks)
    save("sensitivity-tail",tail)


if __name__=="__main__":
    main()
