"""Threshold tests, one-mode reference filtering and relative-mode purity."""
from math import ceil, exp, log, sqrt, factorial, comb
import numpy as np
from numpy.polynomial.hermite import hermgauss
from common import save


def generating(k,t,thermal=False):
    v = sqrt(1-k*k)
    if thermal:
        return v/(1-(1-v)*t)
    return v/sqrt(1-k*k*t*t)


def derivative(k,t):
    return sqrt(1-k*k)*k*k*t/(1-k*k*t*t)**1.5


def occupations(k,thermal=False,cut=160):
    v = sqrt(1-k*k)
    if thermal:
        return v*(1-v)**np.arange(cut+1)
    p = np.zeros(cut+1)
    p[0] = v
    for j in range(2,cut+1,2):
        p[j] = p[j-2]*k*k*(j-1)/j
    return p


def integral(k,t,thermal,n):
    x,w = hermgauss(n)
    v = sqrt(1-k*k)
    a,b = ((v,v) if thermal else (1+k,1-k))
    # T_t f(0) uses a vacuum-weighted average of measured quiet scans.
    s = sqrt(t/(1-t))*x
    f = v*np.exp(-a*s[:,None]**2-b*s[None,:]**2)
    return w@f@w/(np.pi*(1-t))-v


def compare():
    data,mesh,loss = [],[],[]
    for name,k,thermal in [("squeezed",.6,False),("thermal",.6,True),
                           ("clock_gain",sqrt(.0576/1.0576),False)]:
        p = occupations(k,thermal)
        for t in (.5,.25,.125,.0625,.03125,.015625,.001):
            exact = generating(k,t,thermal)-p[0]
            count = np.dot(p[1:],t**np.arange(1,len(p)))
            for n in (4,8,16,32,64):
                value = integral(k,t,thermal,n)
                mesh.append(dict(source=name,tap=t,n=n,integral=value,error=value-exact))
            assert max(abs(count-exact),abs(value-exact))<1e-11
            data.append(dict(source=name,tap=t,quiet=p[0],closed=exact,
                             paths=count,integral=value,ratio=count/t,p1=p[1],p2=p[2]))
        for eta in (1.,.999,.99,.98,.9,.8,.5):
            j = np.arange(1,len(p))
            p1 = np.dot(p[1:],j*eta*(1-eta)**(j-1))
            blank = generating(k,1-eta,thermal)
            nxt = generating(k,1-eta+.25*eta,thermal)
            q = np.dot(p,(1-eta+.25*eta)**np.arange(len(p))-(1-eta)**np.arange(len(p)))
            assert abs(nxt-blank-q)<1e-12
            loss.append(dict(source=name,transmission=eta,blank=blank,first=p1,event=q,
                             event_dark_001=.999*(nxt-.999*blank)))
    save("missing-data",data)
    save("missing-integral",mesh)
    save("missing-loss",loss)
    a,b = [row["closed"] for row in data if row["tap"]==.25][:2]
    bias = .001
    save("missing-test",[dict(squeezed=a,thermal=b,gap=b-a,midpoint=(a+b)/2,bias=bias,
                               directional_risk=.01,
                               launches=ceil(log(100)/(2*((b-a)/2-bias)**2)))])


def herald():
    k=.6
    data = []
    p = occupations(k)
    for eta in (1.,.999,.99,.98,.9):
        # The two-or-more contribution must include the binomial factors.
        loss = 1-eta
        def G(z):
            return generating(k,loss+eta*z)
        def D(z):
            return eta*derivative(k,loss+eta*z)
        # independent calculation by thinning occupations then routing
        u = np.array([sum(p[n]*comb(n,j)*eta**j*loss**(n-j) for n in range(j,len(p)))
                      for j in range(len(p))])
        assert abs(u.sum()-1)<1e-12
        for t in (.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
            for b in (.01,.001,.0001):
                prob = G(t+b)-G(t)
                good = t*(D(b)-D(0))
                ns = np.arange(1,len(u))
                diag = np.dot(u[1:],(t+b)**ns-t**ns)
                term = t*np.dot(u[2:]*ns[1:],b**(ns[1:]-1))
                assert max(abs(prob-diag),abs(good-term))<2e-14
                lower = 2*u[2]*t/(u[1]+2*u[2]*t+3*t*t+2*b)
                assert lower-1e-9<=term/diag<=1+1e-12
                data.append(dict(transmission=eta,kept=t,tap=b,success=diag,
                                 one_given_success=term/diag,analytic=good/prob,
                                 weak_limit=2*t*u[2]/D(t),bound=lower))
    save("missing-herald",data)


def difference(n,m,j):
    # balanced splitter on |n,m>, relative port j
    if j>n+m:
        return 0.
    c = sum((-1)**(j-k)*comb(n,k)*comb(m,j-k)
            for k in range(max(0,j-m),min(n,j)+1))
    return c*sqrt(factorial(j)*factorial(n+m-j)/(2**(n+m)*factorial(n)*factorial(m)))


def wrinkle(f,g):
    # coefficient of the first power of relative coordinate
    val = np.zeros(len(f)+len(g),complex)
    for n,a in enumerate(f):
        for m,b in enumerate(g):
            if n+m:
                val[n+m-1] += (n-m)*a*b*sqrt(factorial(n+m-1)
                                             /(2**(n+m)*factorial(n)*factorial(m)))
    return np.vdot(val,val).real


def purity():
    data = []
    for name,seq in [("pure",[[.8,0,.6j]]),("mixture",[[.8,0,0],[0,0,.6j]]),
                     ("held_out",[[.6,.3j,0,.2],[.25j,0,.7j,.9]]),
                     ("adjacent",[[.6,0],[0,.8]])]:
        V = np.array(seq,complex)
        V /= np.linalg.norm(V)
        rho = V.T@V.conj()
        wron = rel = odd = 0.
        for f in V:
            for g in V:
                wron += wrinkle(f,g)
                paths = {}
                for n,a in enumerate(f):
                    for m,b in enumerate(g):
                        for j in range(n+m+1):
                            idx = (n+m-j,j)
                            paths[idx] = paths.get(idx,0)+a*b*difference(n,m,j)
                rel += sum(abs(z)**2 for (_,j),z in paths.items() if j==1)
                odd += sum(abs(z)**2 for (_,j),z in paths.items() if j%2)
        purity = np.vdot(rho,rho).real
        assert max(abs(wron-rel),abs(odd-(1-purity)/2))<1e-12
        data.append(dict(source=name,first=rel,wronskian=wron,odd=odd,purity=purity))
    save("missing-purity",data)
    save("missing-escape",[dict(alpha=a,first=a*a*exp(-2*a*a),
                                odd=(1-exp(-4*a*a))/4,purity=(1+exp(-4*a*a))/2)
                           for a in np.linspace(0,4,161)])


if __name__=="__main__":
    compare()
    herald()
    purity()
