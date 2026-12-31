"""One retained measurement and two time-dependent Fisher limits."""
from math import pi,log,sqrt,asin,cos,ceil
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtri
from scipy.optimize import minimize
from common import save

balanced=1/sqrt(2)
alphas=(balanced,.25,.8)


def lobe(x):
    return sqrt(30)*x*(1-x)


def symbol(x):
    # Hilbert transform of the early waveform, evaluated in the open intervals.
    x=np.asarray(x)
    return sqrt(30)/pi*(.5+x-x*(1+x)*np.log(np.abs(1+1/x)))


def tail(z):
    # Reciprocal time turns the semi-infinite tail into a finite integral.
    return quad(lambda u:lobe(u)/(pi*(1+z*u)),0,1,epsabs=1e-13)[0]**2


def constants():
    coupling=(6.5-8*log(2))/pi
    check=quad(lambda x:lobe(x)*symbol(x),0.,1.,epsabs=1e-12,epsrel=1e-12)[0]
    assert abs(check-coupling)<1e-10
    missing=quad(tail,0,1,epsabs=1e-13,epsrel=1e-13)[0]
    return coupling,1-missing


def grid(d,S):
    rows=[]
    for n in (32,64,128,256,512,1024,2048):
        x=(np.arange(n)+.5)/n
        u=lobe(x)
        # Direct quadrature of off-diagonal Hilbert kernel, no PV needed.
        H=1/(pi*n*(x[:,None]+x[None,:]))
        coupling=u@(H@u)/n
        del H
        r=(1/(pi*n*(1+x[:,None]*x[None,:])))@u
        norm=1-(r@r)/n
        rows.append(dict(n=n,half_lobe=u@u/n,direct=coupling,
                    d_error=abs(coupling-d),S=norm,S_error=abs(norm-S)))
    assert max(rows[-1]["d_error"],rows[-1]["S_error"])<1e-5
    save("retain-grid",rows)
    save("retain-tail",[dict(stop=L,omitted=quad(tail,0,1/L)[0],
              naive_S=S+quad(tail,0,1/L)[0],full_S=S)
              for L in (2,4,8,16,64,256,1024,8192,16384)])


def numeric_modes(alpha,d,S):
    # Real orthonormal basis in the later past, containing the two lobes and
    # the part of the early lobe's quadrature orthogonal to both.
    e1=np.array([1.,0.,0.])
    b=np.array([alpha,sqrt(1-alpha**2),0.])
    j=np.array([0.,d,sqrt(S-d*d)])
    result=minimize(lambda z:-z@b,e1,method="SLSQP",
                constraints=[dict(type="eq",fun=lambda z:z@j),
                             dict(type="ineq",fun=lambda z:1-z@z)],
                options=dict(ftol=1e-13,maxiter=500))
    assert result.success
    h=result.x/np.linalg.norm(result.x)
    M=np.vstack([e1,h])
    mean=M@b
    cov=M@M.T
    info=mean@np.linalg.solve(cov,mean)
    return h,info,mean[1]**2,h@j


def scan(d,S):
    data=[]
    samples=[]
    paths=[]
    designs=[]
    for alpha in alphas:
        beta=sqrt(1-alpha**2)
        c=beta*d
        late=1-c*c/S
        h,joint,scalar,bracket=numeric_modes(alpha,d,S)
        assert abs(joint-late)<1.e-6 and abs(scalar-late)<1.e-6 and abs(bracket)<1e-7
        data.append(dict(alpha=alpha,beta=beta,d=d,accessible_square=S,c=c,
                    early_fisher=4*alpha**2,late_fisher=4.,
                    generic_late=1-c*c,late_fraction=late,
                    joint=joint,late_alone=scalar,commutator=bracket,
                    conditional_fisher=4*(joint-alpha**2),
                    equal_fraction_ceiling=(1+sqrt(1-c*c))/2,
                    classical_joint=1.,two_channels=1.,fresh_copy=1.))
        for r in np.r_[np.arange(.94,1,.0005),1.]:
            r=min(1.,float(r))
            loss=sqrt(max(0.,1-r*r))
            generic=cos(max(0.,asin(c)-asin(loss)))
            improved=cos(max(0.,asin(c/sqrt(S))-asin(min(1.,loss/sqrt(S)))))
            paths.append(dict(alpha=alpha,early_response=r,early_fraction=r*r,
                 generic=generic**2,later_bound=improved**2))
        N=ceil(ndtri(.9975)**2/(2*alpha**2*.005**2))
        threshold=sqrt(.5*(1+sqrt(1-c*c)))+.007
        prob=ndtri(.9975)/sqrt(2*N*alpha**2)
        designs.append(dict(alpha=alpha,launches_per_sign=N,total=2*N,
                            simultaneous=prob,bias=.002,rejection=threshold,
                            nominal_detect=1>threshold,robust_detect=.993>threshold))
        for j,x in enumerate(h):
            samples.append(dict(alpha=alpha,basis_index=j,coefficient=x))
    save("retain-data",data)
    save("retain-limit",paths)
    save("retain-mode",samples)
    save("retain-test",designs)


def wave(d,S):
    a=balanced
    c=a*d
    rows=[]
    for x in (np.arange(-2400,1200)+.5)/600:
        left=lobe(-x) if -1<x<0 else 0.
        right=lobe(x) if 0<x<1 else 0.
        rot=symbol(x)
        raw=a*(left+right)
        late=(raw-c/S*rot)/sqrt(1-c*c/S) if x<1 else 0.
        rows.append(dict(t=x,early=left,raw_late=raw,partner=rot,compatible=late))
    save("retain-wave",rows)


if __name__=="__main__":
    d,S=constants()
    grid(d,S)
    scan(d,S)
    wave(d,S)
