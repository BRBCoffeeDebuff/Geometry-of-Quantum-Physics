"""39A. Momentum bandwidth under a prescribed exchange. No optimizer or fitted parameters."""
import numpy as np
from scipy.linalg import eigh_tridiagonal, expm
from scipy.integrate import solve_ivp, quad_vec
from scipy.special import roots_legendre
from math import pi, exp, log, ceil
from common import save

g=1/32
T=pi/(2*g)
W=.5
cases=['flat','flip','rotation','scan','reverse','double_scan','informed','off']


def segments(label,q):
    """Each triple is (duration, signed strength, slope of phase), v=strength*exp(-i phase)."""
    if label=='flip':
        return [(T/2,g,0.),(T/2,-g,0.)]
    if label in ('scan','reverse','double_scan'):
        r=(np.arange(8)-3.5)*W/8
        if label=='reverse':
            r=r[::-1]
        return [(T*(2 if label=='double_scan' else 1)/8,g,2*x) for x in r]
    rate={'rotation':.25,'informed':2*q,'off':0,'flat':0}[label]
    return [(T,0. if label=='off' else g,rate)]


def profile(label,q,M=12):
    # N=0,...,M. Column 0 tests return and column 1 tests transfer.
    n=np.arange(M+1)
    z=np.eye(M+1,2,dtype=complex)
    for dt,a,f in segments(label,q):
        d=n*(n-1.+f-2*q)
        e,V=eigh_tridiagonal(d,-a*np.sqrt(n[1:]))
        z=V@(np.exp(-1j*dt*e)[:,None]*(V.T@z))
    p=abs(z)**2
    err=np.linalg.norm(z.conj().T@z-np.eye(2))
    assert err<1.e-10 and p[0].sum()<=1+1.e-10
    return z,dict(hit=p[0,1],return0=p[0,0],miss=p[1,1],back=p[2:,1].sum(),
                  row_margin=p[1:,0].sum()-p[0,1],unitarity=err)


def mean(label,S,M):
    q,w=roots_legendre(S)
    data=[profile(label,x*W/2,M)[1] for x in q]
    r={k:np.array([a[k] for a in data]) for k in data[0]}
    assert max(r['hit'])<1. and min(r['return0'])>0
    F=sum(dt*a*a for dt,a,_ in segments(label,0.))
    # Logs restricted to the band only. Zero-amplitude events at isolated points
    # have measure zero. This quadrature is diagnostic, never used as the theorem.
    return dict(pulse=label,duration=sum(d[0] for d in segments(label,0.)),F=F,
                applies=int(label!='informed'),limit=1-exp(-pi*F/W),
                mean_hit=w@r['hit']/2,mean_miss=w@r['miss']/2,mean_back=w@r['back']/2,
                log_hit=W/2*(w@(-np.log1p(-r['hit']))),
                log_return=W/2*(w@(-np.log(r['return0']))),budget=pi*F,
                min_margin=min(r['row_margin']),unitarity=max(r['unitarity']))


def check_time(label,q,M,tol):
    # In the bare interaction picture, integrate the complex drive without
    # using rotating-frame slopes as detunings. Maintain the phase across jumps.
    n=np.arange(M+1)
    d=n*(n-1-2*q)
    b=np.sqrt(n[1:])
    z=np.eye(M+1,2,dtype=complex)
    start=phi=0.
    steps=0
    for dt,a,f in segments(label,q):
        def rhs(t,x):
            y=x.reshape(z.shape)
            link=1j*a*b*np.exp(1j*((d[:-1]-d[1:])*(start+t)-phi-f*t))
            u=np.zeros_like(y)
            u[:-1]+=link[:,None]*y[1:]
            u[1:]-=link[:,None].conj()*y[:-1]
            return u.ravel()
        s=solve_ivp(rhs,(0,dt),z.ravel(),method='DOP853',atol=tol/30,rtol=tol)
        assert s.success
        z=s.y[:,-1].reshape(z.shape)
        start+=dt
        phi+=f*dt
        steps+=len(s.t)-1
    z*=np.exp(-1j*(d*start+phi*n))[:,None]
    ref=profile(label,q,M)[0]
    return dict(pulse=label,q=q,M=M,tol=tol,steps=steps,state_error=np.linalg.norm(z-ref),
                prob_error=np.max(abs(abs(z)**2-abs(ref)**2)))


def vertical(label,y,M=5):
    n=np.arange(M+1)
    z=np.eye(M+1,dtype=complex)[:,0]
    F=0.
    for dt,a,f in segments(label,0.):
        diag=n*(n-1.+f-2j*y)
        low=np.diag(-a*np.sqrt(n[1:]),-1)
        z=expm(-1j*dt*(np.diag(diag)+low+low.T))@z
        F+=dt*a*a
    value=-2*y*log(abs(z[0]))
    assert np.linalg.norm(z)<=1+1e-10
    return dict(pulse=label,M=M,y=y,scaled=value,F=F,difference=value-F)


def log_check(label,tol):
    def integrand(x):
        r=profile(label,x)[1]
        return -np.log([r['miss']+r['back'],r['return0']])
    values,err,status=quad_vec(integrand,-W/2,W/2,epsabs=tol,epsrel=tol,
                      points=[-.125,0,.125],full_output=True)
    assert status.success
    return dict(pulse=label,tolerance=tol,count=status.neval,log_hit=values[0],
                log_return=values[1],estimated_error=err)


def run():
    data,scan,grid,ode,aux,logs=[],[],[],[],[],[]
    for label in cases:
        r=mean(label,256,12)
        for tol in (1e-6,1e-10):
            logs.append(log_check(label,tol))
        for key in ('log_hit','log_return'):
            r[key+'_coarse']=r[key]
            r[key]=logs[-1][key]
        r['pair_hit']=mean(label,128,1)['mean_hit'] if label!='informed' else 1.
        data.append(r)
        if r['applies']:
            assert r['mean_hit']<=r['limit']+1e-11
        for x in np.linspace(-W/2,W/2,241):
            scan.append(dict(pulse=label,q=x,**profile(label,x)[1]))
        for S,M in [(8,12),(16,12),(32,12),(64,12),(128,12),(256,3),(256,5),(256,16)]:
            alt=mean(label,S,M)
            delta=abs(alt['mean_hit']-r['mean_hit'])
            grid.append(dict(pulse=label,nodes=S,M=M,prob_error=delta,
                         log_error=abs(alt['log_hit']-r['log_hit_coarse'])))
            if S==128 or M==16:
                assert delta<1e-9
        if label in ('flat','flip','scan','reverse','informed'):
            for x in [-.143,.03125]:
                for tol in (1e-7,1e-10,1e-12):
                    ode.append(check_time(label,x,5,tol))
                assert ode[-1]['state_error']<1e-9
        if label in ('flat','flip','scan'):
            for y in (1,4,16,64,256,1024):
                aux.append(vertical(label,y))
    save('band-data',data)
    save('band-log',logs)
    save('band-scan',scan)
    save('band-grid',grid)
    save('band-rk',ode)
    save('band-vertical',aux)
    assert abs(data[0]['mean_hit']-.1243559023486)<1e-9
    assert abs(data[-1]['mean_hit'])<1e-14
    assert abs(data[-2]['mean_hit']-.9992682418547)<1e-9
    assert data[-2]['mean_hit']>data[0]['limit']
    # Conditional on the calibration allowance, only the common arm uses the bound.
    b=.02
    threshold=.60
    margin=min(threshold-data[0]['limit'],data[-2]['mean_hit']-threshold)-b
    assert margin>0
    count=ceil(log(200)/(2*margin**2))
    save('band-test',[dict(bound=data[0]['limit'],informed=data[-2]['mean_hit'],
           threshold=threshold,bias=b,N=count,risk=2*exp(-2*count*margin**2),
           F99=W*log(100)/pi,duration99=W*log(100)/(pi*g*g))])


if __name__=='__main__':
    run()
