"""A phase perturbation invisible at four marks. All comparisons in radians."""
from math import pi,cos,sin,log,sqrt,ceil
import numpy as np
from scipy.optimize import minimize_scalar,brentq
from scipy.integrate import quad
from join import save


def point(x,k,A):
    # Minimize the integrated full second-section cost plus the first cost.
    # The best second path is constant for a fixed entry by the total derivative.
    def energy(t):
        return t*t/2+1+A*(1-cos(k*(x+t)))/k**2
    direct=minimize_scalar(energy,method="bounded",bounds=(-pi,pi),
                          options={"xatol":1e-13}).x
    root=brentq(lambda t:t+A*sin(k*(x+t))/k,-pi,pi,xtol=1e-14)
    assert abs(direct-root)<1.e-7 and abs(root)<=A/k+1e-12
    return root,abs(direct-root)


def full_path(x,k,A):
    # Deliberately depart from the best constant second path.
    noise=.17
    def integrand(t):
        y=x+noise*sin(2*pi*t)
        v=2*pi*noise*cos(2*pi*t)
        return .5*v*v+1+A*(1-cos(k*y))/k**2-(1-t)*A*sin(k*y)*v/k
    val=quad(integrand,0,1,epsabs=1e-12,epsrel=1e-12)[0]
    return abs(val-(1+A*(1-cos(k*x))/k**2+noise**2*pi**2))


def main():
    rows=[]
    curves=[]
    for k,A in [(1,0.),(1,.35),(4,.35),(8,.35)]:
        for n in (32,128,512):
            series=[]
            for i in range(n):
                x=2*pi*i/n
                d,err=point(x,k,A)
                series.append((abs(d),err))
                if n==512:
                    curves.append(dict(k=k,weight=A,x=x,displacement=d,
                            visible_power=(1+sin(d))/2,hidden_phase_power=.5))
            grid=max(q[0] for q in series)
            four=max(q[0] for q in series[::n//4])
            if k in [4,8]: assert four<1e-12
            if A==0: assert grid==0
            delta=point(pi/(2*k)+A/k,k,A)[0]
            assert abs(delta+A/k)<1e-12
            path_err=full_path(pi/16,k,A)
            assert path_err<1e-10
            d=point(pi/16,k,A)[0]
            rows.append(dict(k=k,weight=A,n=n,cardinal=four,max_grid=grid,
                        sharp_max=A/k,held_shift=d,power=(1+sin(d))/2,
                        minimizer_error=max(q[1] for q in series),path_error=path_err))
    save("cuts-grid",rows)
    save("cuts-phase",curves)
    N,seed,bias=20000,270100,.001
    shift=point(pi/16,4,.35)[0]
    p=.5+.5*sin(shift)
    hits=np.random.default_rng(seed).binomial(N,p)
    radius=sqrt(log(200)/(2*N))+bias
    obs=hits/N
    n=ceil(log(200)/(2*(abs(p-.5)/2-bias)**2))
    out=dict(seed=seed,n=N,shift=shift,rate=p,hits=hits,other=N-hits,observed=obs,
        low=obs-radius,high=obs+radius,reject_identity=int(abs(obs-.5)>radius),
        reject_cost=int(abs(obs-p)>radius),sufficient=n)
    save("cuts-test",[out])
    print(out)


if __name__=="__main__":
    main()
