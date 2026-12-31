"""Two bounded scores, fresh repeat and failure cases. No simulated postselection."""
from math import ceil,log,factorial
import numpy as np
from scipy.special import gammainc
from scipy.stats import poisson,binom
from scipy.integrate import quad
from common import save

s=log(2.)
def parameters(name):
    if name=='coins' or name=='copied':
        return .625,.53125
    if name=='continuous':
        return 1/(1+s),1/(1+2*s)
    if name=='even':
        return .5,.375
    return .5,.25


def row(n,name):
    # Conditional joint distribution for a fixed initial number.
    if name=='continuous':
        if n==0:
            return (0.,0.,1.,1.)
        def integrate(f):
            return quad(lambda t:f(np.exp(-s*t))*np.exp((n-1)*np.log(t)-t)/factorial(n-1),
                        0,np.inf,epsabs=2e-13,epsrel=2e-13)[0]
        a,b=integrate(lambda u:u),integrate(lambda u:u*u)
        W=integrate(lambda u:min(u,1-u)**2)
        return 2*(b-a*a),W,a,b
    if name in ['coins','copied']:
        j=np.arange(n+1)
        p=binom.pmf(j,n,.5)
        y=2*j
    elif name=='even' and n%2:
        p=np.array([1/3,2/3])
        y=np.array([n-1,n+1])
    else:
        p=np.array([1.])
        y=np.array([n])
    u=2.**(-y)
    if name in ['copied','even']:
        joint=np.diag(p)
        v=u
    elif name=='destroy':
        joint=p[:,None]
        v=np.ones(1)
    else:
        joint=np.outer(p,p)
        v=u
    T=np.sum(joint*(u[:,None]-v[None,:])**2)
    W=p@np.minimum(u,1-u)**2
    return T,W,p@u,p@u**2


def compare():
    rows=[]
    record=[]
    for name in ['unit','coins','continuous','destroy','copied','even']:
        a,b=parameters(name)
        # Independent quadrature over continuous responses or two explicit readings.
        values=np.array([row(n,name) for n in range(32)])
        if name=='continuous':
            for n in range(1,32):
                theory=gammainc(n,1)-2*a**n*gammainc(n,1+s)+b**n
                assert abs(values[n,1]-theory)<1e-9
        for L in [3,6,12,24,32]:
            k=np.arange(L)
            p=poisson.pmf(k,1.)
            q=poisson.pmf(k,.5)
            T,W,A,B=p@values[:L]
            _,_,c,d=q@values[:L]
            target=0.
            if name in ['coins','continuous']:
                target=2*(np.exp(b-1)-np.exp(a*a-1))
            elif name=='destroy':
                target=1-2*np.exp(a-1)+np.exp(b-1)
            lower=(1-a*a/b)*W
            if L>=24:
                assert abs(target-T)<1e-9 and abs(A-c*c)<1e-9
                if name!='even':
                    assert abs(B-d*d)<1e-9
                if name not in ['even','copied']:
                    assert T>=lower-1e-9
            rows.append(dict(meter=name,L=L,T=T,expected=target,W=W,lower_if_valid=lower,
                             first=A,first_gap=A-c*c,second=B,second_gap=B-d*d,
                             relative_noise=1-a*a/b))
            if L==32 and name=='coins':
                m=target/2-.0015
                N=ceil(log(100)/(2*m**2))
                record.append(dict(ideal=0.,coins=target,threshold=target/2,
                                   bias=.0015,risk=.01,pairs=N))
    save("again-data",rows)
    save("again-test",record)


def checks():
    rows=[]
    for name in ['unit','coins','continuous']:
        a,b=parameters(name)
        n=np.arange(256)
        m=1-a*a/b
        for u in [0.,.001,.01,.1,.25,.5,.65,.8,.99,1.]:
            v=(a**n-u)**2+b**n-a**(2*n)
            k=int(v.argmin())
            l=min((1-u)**2,m*u*u)
            assert v[k]>=l-1e-11
            rows.append(dict(meter=name,desired=u,best_n=k,error=v[k],bound=l))
    save("again-state",rows)
    rows=[]
    for name in ['unit','coins','continuous']:
        a,b=parameters(name)
        for phi in [0.,.25,1.,np.pi]:
            x=np.array([np.sqrt(.7),np.exp(1j*phi)*np.sqrt(.3)])
            for u in [.25,.5]:
                err=(x.conj()@np.diag([b**k-2*u*a**k+u*u for k in [1,2]])@x).real
                lower=min((1-u)**2,(1-a*a/b)*u*u)
                assert err>=lower-1e-11
                rows.append(dict(meter=name,phase=phi,desired=u,error=err,lower=lower))
    save("again-super",rows)
    rows=[]
    for W in [.00001,.01,.10,.20]:
        for d in [0.,1e-6,1e-4,.001]:
            for T in [0.,.0001,.001]:
                bound=min(1,(T+3*d)/W)
                rows.append(dict(informative=W,error_per_effect=d,repeat=T,bound=bound,
                                 one_score_sd_bound=.5*np.sqrt(bound/(1-bound)) if bound<1 else ''))
    save("again-precision",rows)
    a,b=parameters('coins')
    n=np.arange(32)
    T,W,*_=poisson.pmf(n,1)@np.array([row(k,'coins') for k in n])
    rows=[]
    for missed in [0.,.001,.1,.3]:
        rows.append(dict(missing=missed,T_low=(1-missed)*T,T_high=(1-missed)*T+missed,
                         W_low=(1-missed)*W,W_high=(1-missed)*W+missed/4))
    save('again-missing',rows)


if __name__=='__main__':
    compare()
    checks()
