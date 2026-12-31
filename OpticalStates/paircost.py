"""40E. The two real weights determining the weak-energy coefficient."""
from math import pi,sqrt
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
from scipy.stats import binom
from common import save

F=sqrt(288*pi)
deltas=[.01,1.,.1,.001,.03,.003]


def matrices(N):
    # Orthonormal derivatives P_n on the unit interval, n from 1.
    n=np.arange(1,N+1,dtype=float)
    i=n[:,None]
    j=n[None,:]
    c=np.sqrt((2*i+1)*(2*j+1))
    diff=i-j
    same=diff%2==0
    K=2*c/(pi*(i+j)*(i+j+2)*np.where(same,1-diff**2,1))*same
    H=np.where(abs(diff)==1,diff/(2*c),0.)
    B=np.where(i%2==0,-H,H)
    Q=K+B
    g=np.zeros(N)
    g[0],g[2]=-F/(10*sqrt(3)),F/(10*sqrt(7))
    L=(K-B)@g
    assert abs(g@K@g-1)<1.e-12 and np.allclose(Q,Q.T)
    return Q,L,K,H


def solve(N,delta):
    Q,L,K,H=matrices(N)
    odd=np.arange(N)%2==0

    def trial(lam):
        def get(r):
            G=np.where(odd,r,1-r)
            w=np.linalg.solve(np.eye(N)+lam*Q*G,L)
            return G*w,w
        def test(r):
            w=get(r)[1]
            return w[odd]@w[odd]-w[~odd]@w[~odd]
        if test(1)>=0:
            r=1.
        elif test(0)<=0:
            r=0.
        else:
            r=brentq(test,0.,1.,xtol=5.e-15)
        z,w=get(r)
        beta=np.linalg.norm(z[odd])+np.linalg.norm(z[~odd])
        x=z/beta
        return x@Q@x,x,beta*lam,r

    # If the derivative constraint is slack the solution is a scaled
    # inverse-noise vector, possible on a coarse finite grid.
    if np.linalg.cond(Q)<1.e12:
        z=np.linalg.solve(Q,L)
        mu=sqrt((z@Q@z)/delta)
        x=z/mu
        r=np.linalg.norm(x[odd])
        if r+np.linalg.norm(x[~odd])<=1.:
            value=(L@x)**2
            return x,dict(N=N,delta=delta,blank=x@Q@x,value=value,dual=delta*(L@z),
                          r=r,mu=mu,reverse=x@(2*K-Q)@x,one_limit=min(delta,1/pi))
    if trial(0)[0]<=delta:
        lam=0.
    else:
        hi=1.
        while trial(hi)[0]>delta:
            hi*=2.
            assert hi<1.e11
        lam=brentq(lambda v:trial(v)[0]-delta,0.,hi,xtol=1.e-13)
    blank,x,mu,r=trial(lam)
    # A feasible direction and an independent dual residual test.
    h=x*min(1.,sqrt(delta/blank))
    lower=(L@h)**2
    w=L-mu*Q@x
    dual=(mu*sqrt(delta*blank)+max(np.linalg.norm(w[odd]),np.linalg.norm(w[~odd])))**2
    assert abs(dual-lower)<2.e-11,(lower,dual)
    return x,dict(N=N,delta=delta,blank=blank,value=lower,dual=dual,
                  r=r,mu=mu,reverse=x@(2*K-Q)@x,one_limit=min(delta,1/pi))


def wave(t,x):
    # Integrate the Legendre expansion of the derivative with zero value at t=0.
    n=np.arange(1,len(x)+1)
    v=np.sqrt(2*n+1)*x
    c=np.r_[0.,v]
    return (np.polynomial.legendre.legval(2*t-1,c),
            np.polynomial.legendre.legval(2*t-1,np.polynomial.legendre.legint(c,lbnd=-1,scl=.5)))


def integrate(x,n):
    # Split the log integral at the diagonal, then integrate in a triangle.
    t,w=roots_legendre(n)
    t=(1+t)/2
    w=w*3*t**5
    t=t**6
    z=t[:,None]*(1-t[None,:])
    U=x.copy()
    U[1::2]=0.
    V=x-U
    a,b=wave(t,U)
    c,_=wave(t,V)
    f=-F*t*(1-t)*(2*t-1)
    L,VV=wave(z,U)[0],wave(z,V)[0]
    f2=-F*z*(1-z)*(2*z-1)
    weights=-np.log(t[:,None]*t[None,:])*t[:,None]*w[:,None]*w[None,:]/pi
    q=2*np.sum(weights*(a[:,None]*L+c[:,None]*VV))-2*(w@(b*c))
    obj=np.sum(weights*(f[:,None]*L+a[:,None]*f2))+w@(F/2*t**2*(1-t)**2*c)
    return q,obj**2


def build():
    out=[]
    trials=[]
    check=[]
    shapes=[]
    for delta in deltas:
        for N in [4,8,16,24,48,96]:
            x,r=solve(N,delta)
            out.append(r)
            if N==24:
                for i,v in enumerate(x,1):
                    trials.append(dict(delta=delta,n=i,units=round(v*sqrt(2*i+1)*1.e12),
                                       multiplier=round(r["mu"]*1.e12)))
                for n in [24,60,132]:
                    q,J=integrate(x,n)
                    err=max(abs(q-r["blank"]),abs(J-r["value"]))
                    check.append(dict(delta=delta,N=N,n=n,blank=q,value=J,error=err))
                    if n==132:
                        assert err<1.e-7,(delta,q,J,r)
                if delta==.01:
                    t=np.linspace(0,1,301)
                    a=wave(t,x*(np.arange(N)%2==0))[1]
                    b=wave(t,x*(np.arange(N)%2==1))[1]
                    shapes.extend(dict(t=z,a=u,b=v) for z,u,v in zip(t,a,b))
    save("paircost-grid",out)
    save("paircost-trial",trials)
    save("paircost-integral",check)
    save("paircost-shapes",shapes)
    from paircost_cert import enclose
    enclose()



def labels(x):
    Q,L,K,H=matrices(len(x))
    a=x*(np.arange(len(x))%2==0)
    b=x-a
    r=np.linalg.norm(a)
    a/=r
    b/=(1-r)
    # First coordinate is the photon, the others start in vacuum.
    A,B=L@a,L@b
    h=sqrt(a@K@a-A*A)
    y=(b@H@a-A*B)/h
    z=sqrt(b@K@b-B*B-y*y)
    assert abs(np.linalg.norm(b)-1)<1.e-10
    return r,np.array([[A,h,0],[B,y,z]])


def fibers(pair,E,width,sign,n):
    r,K=pair
    u,w=roots_legendre(n)
    x=(1+u)/2
    w=w*15*x**2*(1-x)**2
    y=1-width*x
    q=np.r_[y,-y]
    w=np.r_[w,w]/2
    a,b=np.meshgrid(q,q)
    a,b=a.ravel(),b.ravel()
    s,t=sqrt(r),sqrt(1-r)
    mu=np.outer(w,w).ravel()*(s*np.sign(a)+sign*1j*t*np.sign(b))
    z=sqrt(E)*np.stack([-1j*s*a,t*b],axis=1)@K
    return z,mu,E*(w@(q*q))


def kernel(pair,E,width,sign,n):
    z,mu,cost=fibers(pair,E,width,sign,n)
    G=z.conj()@z.T
    l=G.diagonal().real/2
    R=np.expm1(G-l[:,None]-l[None,:])
    diff=abs(z[:,0,None]-z[None,:,0])**2
    # The constant kernel integrates to zero by the sign symmetry.
    blank=np.vdot(mu,R@mu).real
    p=np.vdot(mu,(R-diff*(1+R))@mu).real
    J=abs(mu@(-z[:,0].conj()*np.exp(-l)))**2
    return dict(E=E,width=width,sign=sign,mean=cost,dark=blank,hit=p,joint=J,
                conditional=J/p if p else "",scaled=J/E if E else "",
                price=cost/J if J else "",blank_ratio=blank/E if E else "")


def fock(pair,E,width,sign,n,cut):
    z,mu,_=fibers(pair,E,width,sign,n)
    B=np.ones((len(z),3,cut),complex)
    for j in range(1,cut):
        B[:,:,j]=z*B[:,:,j-1]/sqrt(j)
    w=mu*np.exp(-np.sum(abs(z)**2,axis=1)/2)
    photon=-B[:,0,:]*z[:,0,None].conj()
    photon[:,1:]+=B[:,0,:-1]*np.sqrt(np.arange(1,cut))
    rest=(B[:,1,:,None]*B[:,2,None,:]).reshape(len(z),-1)
    vac=(w*B[:,0,:].T)@rest
    p=(w*photon.T)@rest
    return np.vdot(vac,vac).real,np.vdot(p,p).real,abs(p[0,0])**2


def finite():
    pair=labels(solve(24,.01)[0])
    data=[]
    check=[]
    for width in [.2,.02,.002]:
        for sign in [1,-1]:
            for E in [0.,1.,.1,.01,.001,.0001,.000001]:
                row=kernel(pair,E,width,sign,12)
                data.append(row)
                if E in (1.,.1,.0001):
                    for n,cut in [(4,5),(6,10),(10,16)]:
                        d,p,J=fock(pair,E,width,sign,n,cut)
                        err=max(abs(d-row["dark"]),abs(p-row["hit"]),abs(J-row["joint"]))
                        if cut==16:
                            assert err<1.e-11
                        check.append(dict(width=width,sign=sign,E=E,nodes=n,cut=cut,
                                          blank=d,p=p,joint=J,error=err))
                if E==0:
                    assert row["joint"]==0 and row["dark"]==0
                if sign==1 and E==.1 and width==.02:
                    primary=row
    save("paircost-data",data)
    save("paircost-fock",check)
    return primary



def test(row):
    # Refute any commuting set of field quadratures by J > d_actual.
    n=30000
    b=.0003
    alpha=.05/3
    x,y,z=.010+b,.004-b,.003-b
    low=int(binom.isf(alpha,n,x))+1
    high=int(binom.ppf(alpha,n,y))-1
    blank=int(binom.ppf(alpha,n,z))-1
    size=binom.sf(low-1,n,x)+binom.cdf(high,n,y)+binom.cdf(blank,n,z)
    j=row["hit"]-.999*row["joint"]
    miss=binom.cdf(low-1,n,row["hit"]-b)+binom.sf(high,n,j+b)+binom.sf(blank,n,row["dark"]+b)
    assert size<=.05
    save("paircost-test",[dict(n_each=n,bias=b,min_hit=low,max_joint_click=high,
           max_blank=blank,size=size,alt_joint_click_max=j,miss=miss)])


def disk():
    x,row=solve(24,.01)
    data=[]
    image=[]
    for n in [256,1024,4096,16384,65536]:
        angle=2*pi*np.arange(n)/n
        t=.5+.5*np.tan(angle/2)
        valid=(t>0)&(t<1)
        u=x*(np.arange(len(x))%2==0)
        v=x-u
        a=np.zeros(n)
        b=a.copy()
        a[valid]=wave(t[valid],u)[1]
        b[valid]=wave(t[valid],v)[1]
        k=np.fft.fftfreq(n,d=1/n)
        for sign in (1,-1,0):
            c=np.fft.fft(a+1j*sign*b)/n
            # Split the Nyquist coefficient symmetrically in signed energy.
            energy=2*pi*(abs(k)@abs(c)**2)
            signed=k.copy()
            signed[n//2]=0
            area=pi*(signed@abs(c)**2)
            defect=energy-2*area
            expected={1:row["blank"],-1:row["reverse"],0:u@matrices(24)[2]@u}[sign]
            data.append(dict(n=n,sign=sign,energy=energy,area=area,defect=defect,
                             reference=expected,error=abs(defect-expected)))
            if n==65536:
                assert abs(defect-expected)<1.e-7
            if n==4096 and sign==1:
                for radius in np.linspace(0,1,33):
                    curve=np.fft.ifft(c*radius**abs(k))*n
                    image.extend(dict(r=radius,j=i,x=curve[i].real,y=curve[i].imag)
                                 for i in range(0,n,16))
    save("paircost-disk",data)
    save("paircost-mesh",image)


if __name__=="__main__":
    build()
    test(finite())
    disk()
