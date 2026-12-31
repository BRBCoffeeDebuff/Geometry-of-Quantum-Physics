"""Compare a fixed attenuator on mixtures with nearly or exactly equal input scans."""
from math import pi,sqrt,exp,ceil,log
import numpy as np
from scipy.special import roots_hermite
from common import save


def curves(z,t,h):
    # Heated physical excitation, randomized waves, and their difference after attenuation.
    v=abs(z)**2
    g=np.exp(-v/(1+t))
    ref=g*(1/(1+t)**2+t*v/(1+t)**3)
    excess=h*(1-t)*g/(1+t)
    return (1-h)*ref+excess,ref


def integrate(z,t,h,n):
    # Excitation either leaves or survives. Average its vacuum effect over input displacements.
    # In the other experiment generate a random wave from a normalized radial law.
    x,w=roots_hermite(n)
    alpha=x[:,None]+1j*x[None,:]
    r=abs(z-sqrt(t)*alpha)**2
    blank=np.exp(-r)
    first=blank*r
    y=w@((1-t)*blank+t*(1-h)*first)@w/pi
    ref=w@(abs(alpha)**2*blank)@w/pi
    return y,ref


def checks():
    data,swaps,mesh=[],[],[]
    for t in [1,.5,.27,.8]:
        for h in [.30,.12,0]:
            a=1-h
            Y,R=curves(0,t,h)
            for s in [1,7,31,127,511,2047]:
                M=a*R+h/(1+s*t)
                data.append(dict(T=t,h=h,variance=s,initial_sup=h/(1+s),heated=Y,
                                 comparison=M,difference=Y-M,known_bound=h/(t*(1+s)),
                                 reference_mean=2*a+h*s))
            for z in [0,1j,.3-.8j,2.]:
                y,r=curves(z,t,h)
                for k in [2,4,8,16,32,64]:
                    yy,rr=integrate(z,t,h,k)
                    mesh.append(dict(T=t,h=h,z_real=z.real,z_imag=z.imag,grid=k,
                                     heated=yy,waves=rr,error=max(abs(yy-y),abs(rr-r))))
                assert max(abs(yy-y),abs(rr-r))<1e-8
                for u in [2,1+1j]:
                    w=z-sqrt(t)*u
                    yy2,rr2=integrate(w,t,h,64)
                    p=(yy+a*rr2)/(1+a)
                    q=(yy2+a*rr)/(1+a)
                    predicted=h*(1-t)/(1+t)/(1+a)*(exp(-abs(z)**2/(1+t))-exp(-abs(w)**2/(1+t)))
                    assert abs(p-q-predicted)<1e-8
                    swaps.append(dict(T=t,h=h,z_real=z.real,z_imag=z.imag,u_real=u.real,
                                      u_imag=u.imag,first=p,second=q,gap=p-q,exact=predicted))
    save("attenuate-data",data)
    save("attenuate-swap",swaps)
    save("attenuate-mesh",mesh)
    c=next(j for j in data if j["T"]==.5 and j["h"]==.30 and j["variance"]==31)
    p,q=c["heated"],c["comparison"]
    m=abs(p-q)/2-.002
    n=ceil(log(100)/(2*m*m))
    save("attenuate-test",[dict(heated=p,comparison=q,midpoint=(p+q)/2,launches=n,
                                 bias=.002,risk=exp(-2*n*m*m))])


def iteration():
    runs=[]
    h=.30
    for k in [0,1,2,4,8,12,16,24,32,48]:
        t=.5**k
        Y,R=curves(0,t,h)
        for s in [31,1023,1048575]:
            M=(1-h)*R+h/(1+s*t)
            # Swapping with fixed input displacement vs compensation of attenuation.
            C=h*(1-t)/(1+t)/(2-h)
            for name,u in [('fixed',2.),('tracked',2/sqrt(t))]:
                y,r=curves(sqrt(t)*u,t,h)
                gap=(Y+(1-h)*r-y-(1-h)*R)/(2-h)
                assert abs(gap-C*(1-exp(-t*u*u/(1+t))))<1e-10
                runs.append(dict(k=k,T=t,variance=s,design=name,power=u*u,
                                 broad_wave=1/(1+s*t),broad_gap=Y-M,exchange_gap=gap))
    save("attenuate-reset",runs)


def filter():
    rows=[]
    # The filter is a vacuum projection on one splitter output. Use a number input with
    # all of its excitations in a shared pulse shape, including an unobserved fraction h.
    for n in [1,3,8]:
        for h in [0,.3]:
            for t in [.1,.5,.9,.99]:
                # Direct binomial path sum into the two ports, quiet on the reflected arm.
                from math import comb
                p=sum(comb(n,j)*t**j*(1-t)**(n-j)*int(j==n) for j in range(n+1))
                visible=p*(1-h)**n
                rows.append(dict(n=n,h=h,T=t,guard_quiet=p,joint_integral=visible,
                                 conditional_area=visible/p))
    save("attenuate-filter",rows)


if __name__=="__main__":
    checks()
    iteration()
    filter()
