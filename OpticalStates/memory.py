"""38F. How much field before the clock window is needed for a template match?"""
from math import pi,sqrt,log,ceil,exp
import numpy as np
from scipy.fft import dst
from scipy.integrate import quad
from scipy.special import roots_legendre
from common import save


def drives(t):
    # Causal half derivatives of the unit arch and its normalized odd partner.
    return np.array([sqrt(30/pi)*(2-8*t/3),
                     sqrt(840/pi)*(-1+4*t-16*t*t/5)])*np.sqrt(t)


def loss(L,n,j):
    # Rank expansion of the Green difference, with both square-root edges resolved.
    x,w=roots_legendre(n)
    a=pi*(x+1)/4
    z=np.cos(a)
    t=np.sin(a)**2
    y=z/(sqrt(L)+np.sqrt(L-1+t))
    wt=w*pi/2*np.sin(a)*z
    p=2*np.arange(j)+1
    c=(drives(t)*wt)@(y[:,None]**p)
    return (c*(4/pi)/p)@c.T


def independent(L,n,corrected=False):
    # In physical time use the known vacuum Gram eigenbasis in the weighted interval.
    a=pi*np.arange(1,n)/n
    t=1-L*np.sin(a/2)**2
    y=drives(np.maximum(t,0))*np.sin(a)*L/2
    if corrected:
        # Integrate each cell's field load exactly before sampling the sine.
        # This resolves a square-root cusp at the start of the template support.
        z=np.maximum(0.,1-L*np.sin(pi*(np.arange(n)+.5)/(2*n))**2)
        prim=np.array([sqrt(30/pi)*(4/3-16*z/15),
                     sqrt(840/pi)*(-2/3+8*z/5-32*z*z/35)])*z**1.5
        y=-np.diff(prim,axis=1)*n/pi
    m=dst(y,type=1,axis=1)*pi/(2*n)
    return np.eye(2)-(m*(2/pi)/np.arange(1,n))@m.T


def earlier(t):
    # Two successive differences with a rationalized second difference.
    a,b,c=np.sqrt(t+2),np.sqrt(t+1),np.sqrt(t)
    return -4/(sqrt(pi)*(a+c)*(a+b)*(b+c))


def control():
    # Independent time integral over the full record, including the late tail.
    def sq(t):
        return 4/pi*(sqrt(t)-2*sqrt(max(0,t-1)))**2
    A=quad(sq,0,1)[0]+quad(sq,1,2,epsabs=1e-13,epsrel=1e-13)[0]
    A+=quad(lambda t:earlier(t)**2,0,np.inf,epsabs=1e-13,epsrel=1e-13)[0]
    assert abs(A-4*log(2)/pi)<1e-10
    x,w=roots_legendre(64)
    t,w=(x+1)/2,w/2
    # sin(2 pi t) = 2 sin(pi t) cos(pi t), use the removable diagonal exactly.
    a,b=t[:,None],t[None,:]
    kernel=2*np.sin(pi*a)*np.sin(pi*b)*np.sin(pi*(a+b)/2)*np.sinc((a-b)/2)
    r=w@kernel@w
    assert abs(r-.6919596060719)<1e-10
    alpha=(1+r)/2
    rows=[]
    for gap in (0.,.25,1.,2.,5.,10.,50.):
        q=[sign*sqrt(8/A)*quad(lambda t:np.sin(k*pi*t)*earlier(t+gap),0,1,
             epsabs=1e-13,epsrel=1e-13)[0] for sign,k in ((1,1),(-1,2))]
        R2=sum(v*v for v in q)
        rows.append(dict(gap=gap,unit_drive_action=A,first=q[0],second=q[1],
               square=R2,vacuum_blank=alpha,history_blank=alpha*exp(-R2),
               history_difference=-alpha*np.expm1(-R2),fresh_difference=0.))
    save("memory-pulse",rows)
    d=rows[0]["history_difference"]
    margin=d/2-.003
    assert margin>0
    n=ceil(log(200)/margin**2)
    save("memory-test",[dict(difference=d,threshold=d/2,adverse_error=.003,
                     per_group=n,error_bound=exp(-n*margin**2))])


def main():
    data,grid,powers=[],[],[]
    for L in (1.,1.25,1.5,2.,4.,8.,16.,32.,64.,128.,256.,512.,1024.):
        exact=loss(L,256,512)
        arch,odd=exact.diagonal()
        worst=np.linalg.eigvalsh(exact)[-1]
        data.append(dict(length=L,extra_history=L-1,arch_squared=arch,odd_squared=odd,
                cross=exact[0,1],worst_pair_squared=worst,arch_scaled=L*arch,
                arch_limit=5/24,odd_scaled=L**3*odd,odd_limit=7/2560))
        if L in (1.,2.,4.,8.,32.,128.):
            for n,j in ((16,1),(32,2),(32,8),(32,64),(64,128),(128,256)):
                d=loss(L,n,j)
                powers.append(dict(length=L,order=n,terms=j,arch=d[0,0],odd=d[1,1],
                                   max_error=np.max(abs(exact-d))))
            assert np.max(abs(exact-d))<1e-7
            for n in (64,256,1024,4096,16384,65536,262144):
                raw=independent(L,n)
                e=independent(L,n,True)
                grid.append(dict(length=L,points=n,arch=e[0,0],odd=e[1,1],cross=e[0,1],
                             sampled_odd=raw[1,1],sampled_error=np.max(abs(raw-exact)),
                             max_error=np.max(abs(e-exact))))
            assert np.max(abs(e-exact))<1e-7
    save("memory-data",data)
    save("memory-grid",grid)
    save("memory-series",powers)
    control()


if __name__=="__main__":
    main()
