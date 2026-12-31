"""53L. Closed, speed-limited path loops on the time circle."""
from math import pi,log,asin,sqrt,sin
import numpy as np
from scipy.special import digamma,polygamma,jv
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from common import save


def green(lam):
    inv=1/lam
    S=2*(digamma(1+inv)+np.euler_gamma)
    D=2*inv**2*polygamma(1,1+inv)
    return S,D


def finite(p,B):
    # Every lambda gives a bound, so no certification of a maximizer is needed.
    lo=0.
    for lam in np.geomspace(1e-7/(1+B*B),1/(1+B*B),121):
        S,_=green(lam)
        def fun(E):
            u=E/(1-E)
            return u+sin(min(pi/2,sqrt(S*(u+lam*B*B))))**2-p
        if fun(0.)<0:
            lo=max(lo,brentq(fun,0.,.9,xtol=1e-15))
    return lo


def series(p,B):
    a=asin(sqrt(p))
    t=log(B)
    c=log(8/a**2)+np.euler_gamma+1
    return a*a/(4*t+4*log(t)+2*c)


def shape(K,N):
    k=np.arange(1,K+1)
    h=1/(k*(1+8*k/K))
    f=h/h.sum()
    # Real angle equals A times one minus this normalized cosine sum.
    freq=np.zeros(N//2+1)
    freq[k]=f/2
    return 1-np.fft.irfft(freq,n=N,norm="forward"),f


def measure(theta):
    y=np.exp(1j*theta)
    h=abs(np.fft.fft(y,norm="forward"))**2
    k=abs(np.fft.fftfreq(len(y),1/len(y)))
    return np.mean(y.imag**2),h@k,h@(k*k)


def candidate(p,K):
    N=16*K
    f,w=shape(K,N)
    if np.mean(np.sin(pi/2*f)**2)<p:
        return None
    a=brentq(lambda b:np.mean(np.sin(b*f)**2)-p,0.,pi/2,xtol=1e-14)
    k=np.arange(1,K+1)
    B=sqrt(.5*sum((a*k*w)**2))
    scalar=.5*sum(k*(a*w)**2)
    v,E,d=measure(a*f)
    coarse=measure(a*shape(K,8*K)[0])
    lower=finite(p,B)
    assert abs(v-p)<1e-9 and lower<=E+1e-9 and E<=scalar+1e-9
    return dict(p=p,K=K,samples=N,angle=a,B=B,achieved=v,cost=E,scalar=scalar,lower=lower,
                expansion=series(p,B) if B>1.6 else "",leading=asin(sqrt(p))**2/(4*log(B)) if B>1.6 else "",
                grid_error=max(abs(v-coarse[0]),abs(E-coarse[1])),speed_error=abs(d/B**2-1))


def direct(K,a):
    n=32*K
    th=np.arange(n)*2*pi/n
    x,w=shape(K,n)
    k=np.arange(1,K+1)
    # Integrate the controlled real wave, without using a target probability.
    def rhs(t,y):
        rate=a*np.dot(k*w,np.sin(k*t))
        return rate*np.array([-y[1],y[0]])
    sol=solve_ivp(rhs,(0.,2*pi),[1.,0.],method="DOP853",rtol=1e-12,atol=1e-14,
                  t_eval=th,max_step=.04/K)
    assert sol.success
    z=sol.y[0]+1j*sol.y[1]
    # Direct pair integral including the removable diagonal.
    vel=np.sin(th[:,None]*k)@(a*k*w)
    pair=0.
    for i in range(n):
        dif=abs(z-z[i])**2
        den=4*np.sin((th-th[i])/2)**2
        den[i]=1.
        dif[i]=vel[i]**2
        pair+=np.mean(dif/den)/n
    errs=max(abs(pair-measure(a*x)[1]),max(abs(z-np.exp(1j*a*x))))
    assert errs<1e-9
    return dict(K=K,a=a,N=n,cost=pair,match=z.real.mean(),transfer=np.mean(z.imag**2),err=errs)


def main():
    arr=[]
    for p in (.25,.5,.9):
        for K in (64,256,1024,4096,16384,65536):
            row=candidate(p,K)
            if row:
                arr.append(row)
    save("cheaploop-data",arr)
    miss=measure(pi/2*shape(64,1024)[0])[0]
    save("cheaploop-limits",[dict(p=p,B=B,lower=finite(p,B),failed_K64=miss)
          for p,B in [(.50,5.),(.495,5.05),(.49,1.12),(.9,8.2)]])
    save("cheaploop-check",[direct(k,a) for k,a in [(8,.7),(24,1.05),(64,1.35)]])
    rows=[]
    for p in (.25,.5,.9):
        a=asin(sqrt(p))
        for mu in (8,12,20,40,80,160):
            lam=np.exp(-mu)
            S,D=green(lam)
            B=a*sqrt(D)/S
            E=a*a/S-lam*B*B
            s=series(p,B)
            rows.append(dict(p=p,mu=mu,B=B,scalar=E,expansion=s,relative=s/E-1,
                             inverse=a*a/E-4*log(B)-4*log(log(B)),
                             limit=2*(log(8/a**2)+np.euler_gamma+1)))
    save("cheaploop-scalar",rows)
    data=[]
    for k in (1,2,4,8,16):
        theta=2*pi*np.arange(1024)/1024
        v,E,d=measure(np.sin(k*theta))
        assert abs(v-(1-jv(0,2))/2)<1e-9
        data.append(dict(k=k,B=sqrt(d),transfer=v,cost=E))
    save("cheaploop-fast",data)
    fine=[]
    for K in (64,1024,16384):
        z=candidate(.5,K)
        w=shape(K,2*K+2)[1]
        for x in np.geomspace(.000001,pi,161):
            v=z["angle"]*(1-w@np.cos(np.arange(1,K+1)*x))
            fine.append(dict(K=K,theta=x,transfer=sin(v)**2))
    save("cheaploop-time",fine)
    print(len(arr),max(x["grid_error"] for x in arr),max(x["speed_error"] for x in arr))


if __name__=="__main__":
    main()
