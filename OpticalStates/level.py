"""38N. Probability outside a finitely degenerate detector level."""
from math import pi,sqrt,log,ceil,exp
import numpy as np
from scipy.special import roots_hermitenorm, gammaln
from scipy.integrate import quad
from common import save

B=1/sqrt(2)
S=1-B
R=2-sqrt(3)
FIRST=(1-R)*R


def kernel(g,n,subtract=True):
    # Discretized orbit Gram matrix in the incoming quadrature.
    x,w=roots_hermitenorm(n)
    w=np.sqrt(w/sqrt(2*pi))
    u=g*x
    m=np.exp(-.25*(u[:,None]-u[None,:])**2)
    if subtract:
        v=np.exp(-u*u/4)
        m-=np.outer(v,v)
    return np.linalg.eigvalsh((m*w)*w[:,None])[::-1]


def number(g,n):
    # Direct Gaussian moments between oscillator levels 1,...,n.
    if g==0:
        return np.zeros((n,n))
    i=np.arange(1,n+1)[:,None]
    k=(i+i.T)/2
    q=g*g/(4*(1+g*g))
    a=gammaln(2*k+1)-gammaln(k+1)+k*log(q)-.5*log(1+g*g)
    a-=.5*(gammaln(i+1)+gammaln(i.T+1))
    return np.where((i+i.T)%2==0,np.exp(a),0.)


def work():
    rows=[]
    for g in (1.,.5,1.5,0.):
        signal=1-1/sqrt(1+g*g)
        t=g*g/(1+g*g)
        ratio=(sqrt(1+2*g*g)-1)/(sqrt(1+2*g*g)+1)
        ref=np.linalg.eigvalsh(number(g,144))[::-1]
        for n in [8,16,32,64,96,144]:
            M=number(g,n)
            spec=np.linalg.eigvalsh(M)[::-1]
            direct=kernel(g,n)
            full=kernel(g,n,False)
            lam=(1-ratio)*ratio**np.arange(n)
            n0=min(8,n)
            err=np.max(abs(direct[:n0]-ref[:n0]))
            loss=t**(n+1)/((1-t)*sqrt(1+g*g))
            ladder=np.arange(1,n+1)@spec
            omitted=loss*(n+1+t/(1-t))
            up=ladder+omitted
            assert np.max(abs(spec[:n0]-ref[:n0]))<=loss+2e-13
            rows.append(dict(g=g,order=n,gram_first=direct[0],number_first=spec[0],
                             gram_first8_error=err,number_first8_error=np.max(abs(spec[:n0]-ref[:n0])),
                             full_spectrum_error=np.max(abs(full-lam)),
                             missed_mass=signal-np.trace(M),mass_bound=loss,
                             ladder_lower=ladder,ladder_upper=up))
        assert err<1e-10 and rows[-1]['full_spectrum_error']<1e-10
    save('level-grid',rows)


def storage():
    M=number(1.,128)
    vals,vecs=np.linalg.eigh(M)
    vec=vecs[:,-1]
    vec*=np.sign(vec[0])
    vals=vals[::-1]
    assert abs(vals[0]-FIRST)<1e-13
    assert abs(np.trace(M)-S)<1e-13
    a=np.arange(1,len(vals)+1)
    rows=[]
    for d in range(1,19):
        captured=vals[:d].sum()
        lost=vals[d:].sum()
        direct=np.diag(M)[:d].sum()
        rows.append(dict(rank=d,additional=vals[d-1],best_joint=captured,
           best_given=captured/S,lost=lost,lost_given=lost/S,lower=R**(d+1),
           upper=R**d,first_d_ordinary=direct/S))
        assert R**(d+1)-1e-14<lost<R**d+1e-14
    assert abs(M[0,0]-1/(4*sqrt(2)))<1e-13
    save('level-data',rows)
    # Compare the numerical optimum with a squeezed first-excited state.
    c=(1-R*R)**.75
    model=np.zeros(len(vec))
    for k in range(len(vec)//2):
        model[2*k]=c
        c*=R*sqrt((2*k+3)/(2*k+2))
    assert max(abs(vec-model))<1e-12
    save('level-vector',[dict(n=int(i),numerical=z,analytic=y,weight=v)
                    for i,z,y,v in zip(a[:16],vec,model,np.diag(M))])
    save('level-ladder',[dict(actual=a@np.diag(M),best=a@vals,
             best_given=(a@vals)/S,first=FIRST,even_bound=S-R/(1+R),
             odd_trace=R/(1+R),tail_bound=2**(-128)/sqrt(2)*130)])


def average(fun,width):
    return 2*quad(lambda x:exp(-x*x/(2*width))*fun(x)/sqrt(2*pi*width),
                  0,np.inf,epsabs=1e-13,epsrel=1e-13)[0]


def scores():
    rows=[]
    for name,fn in [('gaussian',lambda x:exp(-x*x/2)),
         ('spin',lambda x:np.cos(x/sqrt(2))**2),('zero',lambda x:1.),
         ('broader',lambda x:exp(-x*x/8)),('narrower',lambda x:exp(-2*x*x))]:
        b=average(fn,1.)
        c=average(fn,2.)
        x,w=roots_hermitenorm(96)
        w=w/sqrt(2*pi)
        purity=w@np.array([[fn(u-v) for v in x] for u in x])@w
        assert abs(purity-c)<1e-10
        match=b*b+(1-b)**2
        lower=max(0.,1-b-sqrt(max(0.,c-b*b)))
        rows.append(dict(case=name,blank=b,pair_match=match,broad=c,
                      direct_purity=purity,score=match-c,loss_lower=lower))
    save('level-scores',rows)
    D=rows[0]['score']
    assert D>.003 and abs(rows[0]['broad']-1/sqrt(3))<1e-12
    err=D/2-.0015
    n=ceil(log(100)/(err*err))
    save('level-test',[dict(score=D,midpoint=D/2,bias=.0015,triples=n,
                  launches=3*n,risk=exp(-n*err**2))])


if __name__=='__main__':
    work()
    storage()
    scores()
