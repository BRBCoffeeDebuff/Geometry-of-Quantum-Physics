"""37X. Gate a planar area. Compare trace energy, a log series and direct meters."""
from math import ceil,log,pi,sqrt
import numpy as np
from scipy.integrate import quad, simpson
from scipy.special import beta, zeta
from common import save

tol=dict(epsabs=2e-13,epsrel=2e-13)


def cost(L):
    def fn(h):
        v=(h*h/L)*(1-h/(3*L)) if h<L else h-L/3
        e=np.exp(-h)
        return 4*e*((-np.expm1(-h))**(-2)+(1+e)**(-2))*v
    return (quad(fn,0,L,**tol)[0]+quad(fn,L,np.inf,**tol)[0])*L/(2*pi*pi)


def series(L):
    n=np.arange(1.,501.,2.)
    return 1-8/(pi*pi*L)*(7*zeta(3.)/8-(np.exp(-n*L)/n**3).sum())


def reader(L,width,sign,N):
    t=np.linspace(-1,1,N+1)*width
    u=t/width
    chi=(1-u*u)**3
    gp=sign*(chi-6*u*u*(1-u*u)**2)/width
    # Integrate the actual positive field ramp in log radius to the anchor.
    a=np.linspace(0,L,N+1)
    r=2*width*np.exp(a)
    field=1/(sqrt(pi*L)*r)
    pre=simpson(field*r,x=a)
    # f' vanishes throughout this gate and the preceding reference interval.
    raw=.5*simpson(chi*pre*gp,x=t)
    return raw,.5*simpson(chi*(pre-reference(L,sqrt(L/pi),1.,1.))*gp,x=t),.5*simpson(pre*gp,x=t)


def reference(L,M,h,b):
    # Unit-width trace, uniform reference over [-(b+h),-b].
    return M*quad(lambda t:max(0.,min(1.,1-log(t/2)/L)),b,b+h,
                  points=[2,2*np.exp(L)],**tol)[0]/h


def polygon(wait,reverse=False):
    # Exact area of straight legs. Centring anew inside each block loses the offsets.
    d=np.array([[1,0],[0,1],[-1,0],[0,-1]],float)
    if reverse:
        d=d[:,::-1]
    start=np.zeros(2)
    raw=local=cross=0.
    rows=[]
    def wedge(v,w):
        return v[0]*w[1]-v[1]*w[0]
    for j,v in enumerate(d):
        t=np.linspace(0.,1.,129)
        points=start+t[:,None]*v
        absolute=simpson(wedge(points.T,v),x=t)/2
        centered=simpson(wedge((points-start).T,v),x=t)/2
        correction=wedge(start,v)/2
        raw+=absolute
        local+=centered
        cross+=correction
        rows.append(dict(wait=wait,reversed=int(reverse),time=(1+wait)*j+1,
                         f=points[-1,0],g=points[-1,1],absolute_sum=raw,
                         local_sum=local,corrected_sum=local+cross))
        start+=v
    assert raw==(-1 if reverse else 1) and local==0 and cross==raw
    return rows


def main():
    rows,grid=[],[]
    a=beta(.5,7)/4
    for L in (.5,1.,2.,pi,2*pi,10.,20.,40.,80.,160.):
        M=sqrt(L/pi)
        energy=cost(L)
        assert abs(energy-series(L))<1e-9 and 0<energy<1
        rows.append(dict(log_extent=L,outer_radius=2*np.exp(L),height=M,
                         trace_action=energy,series=series(L),sheet_bound=1.,
                         field_energy=(1-np.exp(-L))/(pi*L),raw=a*M,anchored=0.,
                         full=0.,ratio=a*M/sqrt(energy)))
        for width,sign in ((1.,1.),(.5,-1.),(4.,1.)):
            for N in (16,64,256,1024):
                raw,local,full=reader(L,width,sign,N)
                grid.append(dict(log_extent=L,width=width,orientation=sign,panels=N,
                                 raw=raw,raw_error=raw-sign*M*a,centered=local,full=full))
            assert max(abs(raw-sign*M*a),abs(local),abs(full))<1e-9
    save("gated-data",rows)
    save("gated-grid",grid)
    r=[]
    for b in (1,2,4,8,16,32,48,64):
        m=reference(pi,1.,1.,b)
        r.append(dict(left=-b-1,right=-b,offset=m,local=(1-m)*a,raw=a))
    save("gated-origin",r)
    q=[]
    for gap in (0,4,64):
        for reverse in (False,True):
            q.extend(polygon(gap,reverse))
    save("gated-rectangle",q)
    p=(1+a)/2
    save("gated-test",[dict(raw=a,local=0.,p_raw=p,p_anchor=.5,midpoint=(p+.5)/2,
                            bias=.005,risk=.01,launches=ceil(log(100)/(2*((p-.5)/2-.005)**2)))])


if __name__=="__main__":
    main()
