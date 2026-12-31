"""38L. A signal and the number of excitations left in the outgoing wave."""
from math import pi, exp, sqrt, ceil, log
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_hermitenorm, zeta
from common import save

B=1/sqrt(2)
S=1-B
SINGLE=8/(9*pi)


def moments(g):
    h=g*g
    b=1/sqrt(1+h)
    n_b=h*h/(4*(1+h)**1.5)
    n_min=g/4*zeta(1.5,1+1/h) if g else 0.
    return b,n_b,n_min


def counts(g,n):
    # Coefficients of unconditional and blank generating functions by recurrence.
    h=g*g
    p=np.zeros(n+1)
    b=np.zeros_like(p)
    p[0]=1/sqrt(1+h)
    b[0]=2/(2+h)
    for j in range(1,n+1):
        p[j]=p[j-1]*h/(1+h)*(1-.5/j)
        if j%2==0:
            b[j]=b[j-2]*(h/(2+h))**2*(1-1/j)
    return p,b,p-b


def joint_wave(g,N,K,order):
    # Project the translated ground wave onto oscillator k and field n
    # independently. Factor the extra Gaussian into the integration weight.
    y,w=roots_hermitenorm(order)
    scale=sqrt(1+g*g/2)
    x=y/scale
    w=w/(sqrt(2*pi)*scale)
    u=np.ones((N+1,order))
    v=np.ones((K+1,order))
    u[1]=x
    for j in range(2,N+1):
        u[j]=(x*u[j-1]-sqrt(j-1)*u[j-2])/sqrt(j)
    for k in range(1,K+1):
        v[k]=v[k-1]*g*x/sqrt(2*k)
    return ((u*w)@v.T)**2


def remainder(g,K):
    t=g*g/(1+g*g)
    return t**(K+1)/sqrt(1+g*g)/(1-t)


def check_pointer():
    rows=[]
    grid=[]
    for g in (1.,0.,.5,1.5):
        pb,nb,nmin=moments(g)
        p,b,s=counts(g,144)
        assert min(s)>-1e-14
        for k in range(17):
            rows.append(dict(g=g,n=k,total=p[k],blank=b[k],signal=s[k],
                     conditional_blank=b[k]/pb,conditional_signal=s[k]/(1-pb) if g else ''))
        assert abs(np.arange(len(p))@p-g*g/2)<1e-10
        assert abs(np.arange(len(b))@b-nb)<1e-11
        for N,K,order in [(8,8,8),(8,8,16),(8,32,24),(8,80,48),
                          (8,80,96),(32,100,96),(96,128,128)]:
            a=joint_wave(g,N,K,order)
            err=np.max(abs(a.sum(axis=1)-p[:N+1]))
            grid.append(dict(g=g,N=N,K=K,order=order,tail_k=remainder(g,K),
                missing=1-a.sum(),max_n_error=err,max_b_error=np.max(abs(a[:,0]-b[:N+1])),
                wrong_parity=a[(np.indices(a.shape).sum(axis=0)%2)==1].sum()))
        assert err<1e-10 and abs(a.sum()-1)<1e-10
    save('payment-data',rows)
    save('payment-grid',grid)


def phi(x):
    return exp(-x*x/2)/sqrt(2*pi)


def integral(func):
    return 2*quad(lambda x:phi(x)*func(x),0,np.inf,epsabs=1e-13,epsrel=1e-13)[0]


def sharp():
    p,b,s=counts(1.,144)
    _,nb,nmin=moments(1.)
    signal=lambda x:sqrt(-np.expm1(-x*x/2))
    # Direct quadrature of the two Kraus derivative energies.
    c0=integral(lambda x:x*x/4*exp(-x*x/2))
    c1=integral(lambda x:x*x/4*exp(-x*x)/(-np.expm1(-x*x/2)))
    even0=integral(signal)**2
    odd1=integral(lambda x:x*signal(x))**2
    assert max(abs(c0-nb),abs(c0+c1-nmin),abs(odd1-SINGLE))<1e-11
    rows=[]
    for name,n,uncond0,uncond1 in [('translation',.5,s[0],s[1]),
       ('positive',nmin,even0,0.),('signed',nmin,0.,odd1),
       ('quarter_phase',nmin,even0/2,odd1/2),('replacement',S,0.,S)]:
        replace=name=='replacement'
        blank_mean=0. if replace else nb/B
        rows.append(dict(design=name,signal=S,mean_n=n,n_blank=blank_mean,
               n_signal=(n-blank_mean*B)/S,blank_zero=B if replace else b[0],
               signal_zero=uncond0,signal_one=uncond1,signal_multi=max(0.,S-uncond0-uncond1),
               one_if_signal=uncond1/S))
    save('payment-bounds',rows)
    rows=[]
    for deg in range(0,361,2):
        odd=np.sin(deg*pi/360)**2
        rows.append(dict(degrees=deg,mean_n=nmin,odd=odd,zero_if_signal=(1-odd)*even0/S,
                       one_if_signal=odd*odd1/S))
    save('payment-phase',rows)


def alt_amplitudes(n,order):
    # Independent half-axis quadrature, using x>0 and Hermite parity.
    from scipy.special import roots_legendre
    t,w=roots_legendre(order)
    x=(1+t)*5
    w=10*w*np.exp(-x*x/2)/sqrt(2*pi)*np.sqrt(-np.expm1(-x*x/2))
    h0,h1=np.ones_like(x),x
    coeff=[h0@w,h1@w]
    for j in range(2,n+1):
        h0,h1=h1,(x*h1-sqrt(j-1)*h0)/sqrt(j)
        coeff.append(h1@w)
    return np.square(coeff)


def convergence():
    rows=[]
    _,nb,nmin=moments(1.)
    for order in (32,96,240,512):
        a=alt_amplitudes(1024,order)
        for n in (8,32,128,512,1024):
            for j in (0,1):
                z=a[j:n+1:2]
                mass=z.sum()
                energy=z@np.arange(j,n+1,2)
                rows.append(dict(nodes=order,nmax=n,parity=j,mass=mass,mean=energy,
                       missing=S-mass,missing_mean=nmin-nb-energy,first=z[0]))
    assert abs(a[1]-SINGLE)<1e-10 and abs(rows[-1]['missing_mean'])<1e-9
    assert abs(rows[-2]['missing_mean'])>.001
    save('payment-alternatives',rows)


def pgf(g,z,blank):
    h=g*g
    if blank:
        v=(2+h)**2-h*h*z*z
        return np.array([2/sqrt(v),2*h*h*z/v**1.5])
    v=1+h*(1-z)
    return np.array([1/sqrt(v),.5*h/v**1.5])


def observed(eta,mu,replace,flag):
    z=1-eta
    mass=B if flag=='blank' else S
    if replace:
        G,D=(mass,0.) if flag=='blank' else (mass*z,mass)
    else:
        pair=pgf(1.,z,True)
        G,D=pair if flag=='blank' else pgf(1.,z,False)-pair
    p0=exp(-mu)*G
    p1=exp(-mu)*(eta*D+mu*G)
    return np.array([p0,p1,mass-p0-p1])


def design():
    rows=[]
    for eta,mu in [(.8,.001),(1.,0.),(.6,.001),(.8,.01)]:
        for replace in [False,True]:
            for flag in ('signal','blank'):
                p=observed(eta,mu,replace,flag)
                if not replace:
                    _,b,s=counts(1.,96)
                    t=b if flag=='blank' else s
                    j=np.arange(len(t))
                    zero=(1-eta)**j
                    one=j*eta*(1-eta)**np.maximum(j-1,0)
                    assert abs(t@zero*exp(-mu)-p[0])<1e-12
                    assert abs(t@(one+mu*zero)*exp(-mu)-p[1])<1e-12
                rows.append(dict(eta=eta,dark=mu,model='replace' if replace else 'line',
                                 flag=flag,zero=p[0],one=p[1],multiple=p[2]))
    save('payment-observed',rows)
    lo=rows[2]['multiple']
    hi=rows[0]['multiple']
    eps=.004
    r=(hi-lo)/2-eps
    assert r>0
    n=ceil(log(100)/(2*r*r))
    save('payment-test',[dict(one_per_signal=lo,translation=hi,contrast=hi-lo,
                    midpoint=(lo+hi)/2,bias=eps,n=n,risk=exp(-2*n*r*r))])


if __name__=='__main__':
    check_pointer()
    sharp()
    convergence()
    design()
