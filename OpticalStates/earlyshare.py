"""40S. Arrival and energy accounting for two possible outgoing histories."""
from math import atan,pi,hypot,exp,gamma,factorial,log,ceil,sqrt
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad
from common import save


def cdf(t,j):
    p=.5+atan(2*t)/pi
    return (p,.5+t/(2*hypot(t,.5)),p+2*t/(pi*(1+4*t*t)))[j]


def integrate(t,j):
    c=gamma(1+j/2)**2/(2*pi*factorial(j))
    return quad(lambda u:c/(.25+u*u)**(1+j/2),-np.inf,t,epsabs=2.e-13,
                epsrel=2.e-13)[0]


def mesh(n,a,b):
    u,w=roots_legendre(n)
    return a+(b-a)*(u+1)/2,(b-a)*w/2


def reconstruct(a,b,m=32,B=64,n=96):
    # Change variable to sqrt(frequency) to resolve the lower edge.
    z,w=mesh(m,0,1)
    N=int(sqrt(B))
    assert N*N==B
    z=(z[None,:]+np.arange(N)[:,None]).ravel()
    freq=z*z
    v=np.tile(w,N)*2*z
    t,y=mesh(n,a,b)
    pulses=np.exp(-freq/2)[:,None]*np.column_stack([np.ones_like(z),z,freq/sqrt(2)])
    phase=np.exp(-1j*np.outer(t,freq))
    fields=phase@(v[:,None]*pulses)/sqrt(2*pi)
    measured=y@(abs(fields)**2)
    norm=v@pulses**2
    # Direct two-frequency propagation at fixed spectator. A=f(x+y)/sqrt(x+y).
    E=freq[:,None]+freq[None,:]
    pair=np.sqrt(E)*np.exp(-E/2)/np.sqrt(E)
    time=phase@(v[:,None]*pair)/sqrt(2*pi)
    energy=phase@((v*z)[:,None]*pair)/sqrt(2*pi)
    return measured,norm,y@(abs(time)**2@v),y@(abs(energy)**2@v)


def verify():
    rows=[]
    for s in [-.5,-3.,-10.,0.,1.]:
        for delay in [0.,1.]:
            P=[cdf(s,i) for i in range(3)]
            Q=[cdf(s-delay,i) for i in range(3)]
            check=max(abs(integrate(t,j)-cdf(t,j)) for j in range(3) for t in [s,s-delay])
            assert check<1.e-10
            rows.append(dict(cut=s,delay=delay,arrival_in=P[1],arrival_pair=Q[0],
                  arrival_difference=Q[0]-P[1],energy_in=P[2],energy_pair=Q[1],
                  energy_difference=Q[1]-P[2],energy_first=Q[1]/2,
                  whole_first=Q[1],whole_difference=Q[1]-P[1],
                  whole_energy=Q[2],empty_first=0,wrong_flux=Q[0]-P[1],error=check))
    save("earlyshare-data",rows)
    grid=[]
    for B,m,n in [(64,8,96),(64,16,96),(64,32,96),(64,64,96),
                  (9,64,96),(16,64,96),(36,64,96),(64,64,4),
                  (64,64,12),(64,64,32),(64,80,144)]:
        a,b=-10.,-.5
        v,norm,one,flux=reconstruct(a,b,m,B,n)
        pred=np.array([cdf(b,j)-cdf(a,j) for j in range(3)])
        grid.append(dict(cutoff=B,frequency=m,time=n,arrival_in=v[1],arrival_pair=one,
                   flux_in=v[2],flux_pair=flux,norm_error=max(abs(norm-1)),
                   shape_error=max(abs(pred-v)),joint_error=max(abs(one-pred[0]),abs(flux-pred[1]))))
    assert max(grid[-1][k] for k in ['norm_error','shape_error','joint_error'])<1.e-6
    save("earlyshare-grid",grid)


def windows():
    rows=[]
    for start in [-1.,-2.,-4.,-10.,-20.,-100.]:
        for delay in [0.,1.]:
            end=-.5
            a=cdf(end,1)-cdf(start,1)
            b=cdf(end-delay,0)-cdf(start-delay,0)
            s=cdf(end,2)-cdf(start,2)
            e=cdf(end-delay,1)-cdf(start-delay,1)
            rows.append(dict(start=start,delay=delay,reference=a,converted=b,
                 raw=b-a,unknown_past_upper=cdf(start,1),witness=b-a-cdf(start,1),
                 energy_in=s,energy_out=e,energy_witness=e-s-cdf(start,2)))
    save("earlyshare-window",rows)
    rows=[]
    for s in np.linspace(-4,2,601):
        rows.append(dict(t=s,input=cdf(s,1),output=cdf(s,0),later=cdf(s-1,0),
              input_energy=cdf(s,2),output_energy=cdf(s,1),later_energy=cdf(s-1,1)))
    save("earlyshare-curve",rows)
    rows=[]
    for s in [1,2,4,8,16,32,64,128,256]:
        p=cdf(-s,1)
        q=cdf(-s-1,0)
        rows.append(dict(lead=s,delayed=q,reference=p,ratio=q/p,scaled=q/p/s,
                         expected=4/pi))
    save("earlyshare-delay",rows)


def design():
    past=ceil(cdf(-10,1)*1.e6)/1.e6
    raw=cdf(-.5,0)-cdf(-10,0)-cdf(-.5,1)+cdf(-10,1)
    target=int(raw*1.e6)/1.e6
    bias=.01
    threshold=(target+past)/2
    slack=(target-past)/2-bias
    assert slack>0
    n=ceil(log(100)/slack**2)
    save("earlyshare-test",[dict(past=past,target=target,bias=bias,threshold=threshold,
         n=n,cut=int(n*threshold)+1,each=exp(-n*slack**2),previous=exp(-(n-1)*slack**2))])


if __name__=="__main__":
    verify()
    windows()
    design()
