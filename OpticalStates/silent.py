"""Four quiet/click flags, a radial integral, and costs of synthesizing a reference."""
from math import exp,log,ceil,comb,factorial
from itertools import product
import numpy as np
from scipy.special import roots_laguerre,i0
from common import save


def pattern(n,t,eff,dark):
    # One output port with a weak tap. The main detector must stay quiet.
    return sum(comb(n,j)*t**j*(1-t)**(n-j)*(1-dark)*(1-eff)**(n-j)
               *(1-(1-dark)*(1-eff)**j) for j in range(n+1))


def direct(h,t,eff=1,dark=0):
    return sum(c*sum(comb(n,j)*pattern(j,t,eff,dark)*pattern(n-j,t,eff,dark)
                     for j in range(n+1))/2**n for n,c in enumerate(h))


def radial(h,t,d,coherent):
    x,w=roots_laguerre(d)
    def F(u):
        if coherent:
            return exp(-1)*i0(2*np.sqrt(u))
        return sum(c*u**j/factorial(j) for j,c in enumerate(h))
    # Coherent input uses the angular average of the displaced Gaussian.
    a,b,c=w@F(t*x),w@F(t*x/2),F(0)
    return a-2*b+c,a-2*b-c


def compare():
    data,mesh=[],[]
    h0=[.5,.25,-.01,.26]
    for name,h in [('signed',h0),('two',[0,0,1]),('three',[0,0,0,1]),
                   ('wave',[exp(-1)/factorial(i) for i in range(18)])]:
        for t in [.5,.25,.1,.04,.025,.02,.01,.005,.001,.0001,.00001]:
            target=direct(h,t)
            for d in [1,2,3,4,8,16,32]:
                q,bad=radial(h,t,d,name=='wave')
                mesh.append(dict(label=name,tap=t,nodes=d,integral=q,abs_error=abs(q-target),
                                 rescaled_error=abs(q-target)/t**2))
            assert abs(q-target)<1e-8
            data.append(dict(label=name,tap=t,flags=target,integral=q,wrong_sign=bad,
                             ratio=target/t**2,limit=h[2]/2))
    save('silent-data',data)
    save('silent-mesh',mesh)
    events=[]
    for eta,dark in [(1,0),(.995,0),(.99,0),(.98,0),(.95,0),(.995,.0001)]:
        for t in [.025,.02,.01,.005,.001]:
            direct_value=direct(h0,t,eta,dark)
            F=lambda z:sum(c*z**n for n,c in enumerate(h0))
            z=1-eta
            x=eta*t
            formula=(1-dark)**2*(F(z+x)-2*(1-dark)*F(z+x/2)+(1-dark)**2*F(z))
            assert abs(direct_value-formula)<1e-10
            events.append(dict(eta=eta,dark=dark,tap=t,prediction=direct_value,rescaled=direct_value/t**2))
    save('silent-loss',events)


def ancilla():
    # t is fraction surviving an initial attenuation with a blank guard.
    # r is power tapped in each of k-1 auxiliary outputs after division into k ports.
    # Enumerate every assignment of the surviving photons to labelled ports.
    rows=[]
    for k in [1,2,3]:
        for name in ['gap','vacuum','lower']:
            if k==1 and name=='lower':
                continue
            h=np.zeros(k+2)
            h[k],h[k+1]=.6,.4
            if name!='gap':
                h[k]-=.001
                h[0 if name=='vacuum' else k-1]+=.001
            for t,r in [(1,.1),(.1,.1),(.1,.01),(.03,.01),(.01,.01),(.001,.001),(.0001,.0001)]:
                rem=np.zeros_like(h)
                for n,c in enumerate(h):
                    if c==0:
                        continue
                    for assignment in product(range(k),repeat=n):
                        occ=np.bincount(assignment,minlength=k)
                        prob=np.prod([pattern(j,r,1,0) for j in occ[1:]])
                        rem[occ[0]]+=c*(t/k)**n*prob
                expected=h[k]*t**k*factorial(k)/k**k*r**(k-1)
                rows.append(dict(k=k,source=name,retained=t,weak_tap=r,success=rem.sum(),
                                 desired_leading=expected,vacuum=rem[0]/rem.sum(),
                                 one=rem[1]/rem.sum(),many=rem[2:].sum()/rem.sum()))
    save('silent-source',rows)


def primary():
    tests=[]
    for eta,dark in [(.95,.0001),(1,0),(.8,.001)]:
        for t in [.25,.1,.5]:
            g=[pattern(i,t,eta,dark) for i in range(3)]
            # Two indistinguishable single photons bunch. Distinct photons choose independently.
            same=g[2]*g[0]
            diff=(same+g[1]**2)/2
            # Independent one-port no-registration probabilities combined by exclusion.
            v=[(1-dark)*(1-eta+eta*t)**i-(1-dark)**2*(1-eta)**i for i in range(3)]
            assert max(abs(x-y) for x,y in zip(g,v))<1e-12
            margin=(diff-same)/2-.0005
            n=ceil(log(100)/(2*margin**2))
            tests.append(dict(efficiency=eta,dark=dark,tap=t,identical=same,distinct=diff,
                              midpoint=(same+diff)/2,launches=n,bias=.0005,
                              risk=exp(-2*n*margin**2)))
    save('silent-test',tests)


if __name__=="__main__":
    compare()
    ancilla()
    primary()
