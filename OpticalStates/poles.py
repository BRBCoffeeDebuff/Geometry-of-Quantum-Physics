"""37Y. Finite linear memories on a square, on tones and under remote translations."""
from math import exp, expm1, ceil, log
import numpy as np
from scipy.integrate import solve_ivp
from common import save


def formula(rate,move,gap):
    a=rate*move
    step=-expm1(-a)/a if a else 1.
    return step**2*(3*exp(-rate*gap)-exp(-rate*(3*gap+2*move)))/2


def path(rate,move,gap,sign=1,panels=None):
    """Restart at the four changes of direction. No analytic leg values in either solver."""
    y=np.zeros(3)
    for i,(dx,dy) in enumerate([(1,0),(0,sign),(-1,0),(0,-sign)]):
        for span,u,v in [(move,dx/move,dy/move),(gap if i<3 else 0.,0.,0.)]:
            if not span:
                continue

            def rhs(t,z):
                a,b,_=z
                return np.array([u-rate*a,v-rate*b,(a*v-b*u)/2])

            if panels is None:
                sol=solve_ivp(rhs,(0.,span),y,method="DOP853",atol=3e-14,rtol=2e-13)
                assert sol.success
                y=sol.y[:,-1]
            else:
                h=span/panels
                for _ in range(panels):
                    k1=rhs(0,y)
                    k2=rhs(0,y+h*k1/2)
                    k3=rhs(0,y+h*k2/2)
                    k4=rhs(0,y+h*k3)
                    y+=h*(k1+2*k2+2*k3+k4)/6
    # No area is added on the final radial relaxation to zero.
    return y[2]


def tone(omega):
    # Drive with fields corresponding to f=cos, g=sin. Rate one. Start from rest.
    def rhs(t,y):
        a,b,c=y
        theta=t*omega
        u,v=-omega*np.sin(theta),omega*np.cos(theta)
        return u-a,v-b,(a*v-b*u)/2
    sol=solve_ivp(rhs,(0.,34.),np.zeros(3),atol=1e-12,rtol=1e-11,method="DOP853")
    assert sol.success
    y=sol.y[:,-1].copy()
    y[2]=0.
    sol=solve_ivp(rhs,(34.,34+2*np.pi/omega),y,atol=1e-13,rtol=2e-12,method="DOP853")
    assert sol.success
    return sol.y[2,-1]/np.pi


def translated():
    # Fixed compact polynomial pulse in [-1-R,-R] against a gate on [0,1].
    # Use a unit second input on the gate with compact taper outside it.
    z,w=np.polynomial.legendre.leggauss(40)
    t=(z+1)/2
    w=w/2
    b=30*t*t*(1-t)**2
    out=[]
    for wait in (0,1,2,4,8,16,32,48):
        elapsed=wait+1+t[:,None]-t[None,:]
        def value(kernel):
            return (w*b)@kernel@(w*b)
        grow=np.exp(elapsed/4)
        decay=np.exp(-elapsed)
        clean=value(decay)
        cancelled=value((grow+decay)-grow)
        assert abs(cancelled-clean)<1e-9
        assert abs(value(elapsed)-(1+wait))<1e-9
        out.append(dict(wait=wait,decay=clean,constant=value(elapsed**0),
                        double_pole=value(elapsed),oscillatory=value(np.cos(elapsed)),
                        growing=value(grow),cancelled=cancelled,
                        mismatch=value((grow+decay)-(1-1e-4)*grow)))
    return out


def main():
    data=[]
    for lam in (0.,.1,1.):
        for gap in (0.,.5,1.,5.):
            for duration in (.01,.1,.25,.5,1.,2.,4.,10.,30.):
                z=formula(lam,duration,gap*duration)
                num=path(lam,duration,gap*duration)
                assert abs(num-z)<1e-9 and abs(path(lam,duration,gap*duration,-1)+z)<1e-9
                data.append(dict(rate=lam,move=duration,gap_ratio=gap,exact=z,from_rest=num,
                                 error=num-z,unit_reference=1.,uncoupled=path(lam,duration,gap*duration,0)))
    save("poles-data",data)
    grid=[]
    for gap in (.5,1.,5.):
        for n in (4,8,16,32,64,128,256):
            z=path(1.,1.,gap,panels=n)
            grid.append(dict(gap=gap,panels=n,rk4=z,error=z-formula(1.,1.,gap)))
        assert abs(grid[-1]["error"])<1e-9
    save("poles-grid",grid)
    bands=[]
    for w in (.1,.25,1.,2.,10.,30.,100.):
        z=tone(w)
        ref=w*w/(1+w*w)
        assert abs(z-ref)<1e-9
        bands.append(dict(omega=w,ratio=ref,integrated=z,error=z-ref,loss=1-ref))
    save("poles-band",bands)
    save("poles-tail",translated())
    p=(1+formula(1.,1.,1.))/2
    margin=(1-p)/2-.005
    save("poles-test",[dict(ideal=1.,leaky=p,midpoint=(1+p)/2,bias=.005,
                            risk=.01,launches=ceil(log(100)/(2*margin*margin)))])


if __name__=="__main__":
    main()
