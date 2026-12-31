"""Causal quadrature controls. Integrate the physical oscillator before calibration."""
from math import factorial, pi
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import beta, betainc, spherical_jn
from regions import grid, save, ROOT


def envelope(x,m):
    # x = 1 + laboratory time, in [0,2]
    y=x*(2-x)
    return y**m, 2*m*(1-x)*y**(m-1)


def mass(m):
    return beta(.5,2*m+1)


def control(x,m,c,d):
    h,hp=envelope(x,m)
    D=d+(1-d)*betainc(2*m+1,2*m+1,x/2)
    a=np.sqrt((1-d)/(mass(m)*D))
    g=a*h
    gp=a*hp-g**3/2
    return g,gp,c*c+g**4/4,g**3*gp


def rot(phi):
    return np.array([[np.cos(phi),-np.sin(phi)],[np.sin(phi),np.cos(phi)]])


def drive(t):
    return np.cos(2*t+.2)+np.sin(5*t)*.6


def direct(m,c,d,step,broken):
    def rhs(t,y):
        g,gp,spring,ds=control(1+t,m,c,d)
        if broken:
            spring,ds=c*c,0.
        j=drive(t)
        q,p=y[:3],y[3:6]
        force=np.array([0.,0.,np.sqrt(2)*g*j])
        a=force-g*g*p-(spring+g*gp)*q
        b=g*p[-1]+gp*q[-1]
        flux=.5*((j-np.sqrt(2)*b)**2-j*j)
        power=.5*ds*q[-1]**2-gp*q[-1]*(np.sqrt(2)*j-b)
        return np.r_[p,a,flux,power]
    y0=[1/np.sqrt(c),0.,0.,0.,np.sqrt(c),0.,0.,0.]
    sol=solve_ivp(rhs,(-1,1),y0,method="DOP853",max_step=step,rtol=2e-8,atol=2e-10)
    assert sol.success
    y=sol.y[:,-1]
    response=rot(c-pi/2)@np.diag([np.sqrt(c),1/np.sqrt(c)])@y[:6].reshape(2,3)
    u,w=grid(100)
    t=2*u-1
    target=np.sqrt(2*(1-d)/(mass(m)*c))*np.array([np.cos(c*t),np.sin(c*t)])@(
        2*w*drive(t)*envelope(2*u,m)[0])
    seed=np.sqrt(d)*rot(-c-pi/2)
    energy=.5*(y[5]**2+c*c*y[2]**2)
    return dict(m=m,c=c,delta=d,step=step,broken=broken,steps=len(sol.t)-1,
                seed_err=np.max(abs(response[:,:2]-seed)),pair_err=np.max(abs(response[:,-1]-target)),
                det=np.linalg.det(response[:,:2]),wave_X=response[0,2],wave_Y=response[1,2],
                osc=energy,net_flux=y[6],work=y[7],balance_err=abs(energy+y[6]-y[7]))


def check_filters():
    a=np.genfromtxt(ROOT/"sensitivity-carriers.csv",delimiter=",",names=True,dtype=None,encoding="utf8")
    out=[]
    for profile in ["single4","mix0"]:
        r=a[a["label"]==profile]
        c,w=r["carrier"],r["weight"]
        s=4*pi*np.arange(8192)/8192
        z=np.exp(1j*np.outer(s,c))
        y=z@w
        area=np.real(np.conj(y)*(z@(w*c)))
        bound=sum(abs(w))*sum(abs(w)*c*c)+sum(abs(w)*c)**2
        out.append(dict(label=profile,n=len(s),min_area=min(area),deriv_bound=bound,
                        lower=min(area)-bound*2*pi/len(s),max_area=max(area),
                        real0=y[0].real,imag_pi=y[2048].imag))
    save("receiver-filters",out)


def covariance(m,c,d):
    u,w=grid(128)
    t,w=2*u-1,2*w
    h,hp=envelope(2*u,m)
    C=np.cos(c*t)
    S=np.sin(c*t)
    A=np.sqrt(2/(c*mass(m)))
    k=A*np.array([h*C,h*S])
    kp=A*np.array([hp*C-c*h*S,hp*S+c*h*C])
    def var(f,fp):
        dif=np.subtract.outer(f,f)
        dist=np.subtract.outer(t,t)
        np.fill_diagonal(dist,1.)
        r=dif/dist
        np.fill_diagonal(r,fp)
        return (.5*w@(r*r)@w+2*w@(f*f/(1-t*t)))/(2*pi)
    V=np.array([var(f,fp) for f,fp in zip(k,kp)])
    amp=k@(2*w/(np.sqrt(2*pi)*(1+1j*t)**2))
    # Independent frequency integrals using spherical Bessel functions
    u,w=grid(32)
    nu=(2*np.arange(192)[:,None]+2*u).ravel()
    wt=np.tile(2*w,192)
    def H(y):
        z=abs(y)
        return 2**(m+1)*factorial(m)*spherical_jn(m,z)/z**m
    lo,hi=H(nu-c),H(nu+c)
    khat=A*np.array([(lo+hi)/2,(hi-lo)/(2j)])
    Vf=abs(khat)**2@(wt*nu/(2*pi))
    ampf=khat.conj()@(wt*2*nu*np.exp(-nu)/np.sqrt(2*pi))
    err=max(np.max(abs(Vf-V)),np.max(abs(amp-ampf)))
    assert err<1e-8 and np.prod(V)>=.25-1e-9
    final=d*.5+(1-d)*V
    excess=2*(1-d)*abs(amp)**2
    return dict(m=m,c=c,delta=d,mode_X=V[0],mode_Y=V[1],vac_X=final[0],vac_Y=final[1],
                photon_X=final[0]+excess[0],photon_Y=final[1]+excess[1],
                osc_energy=c*(sum(final)-1)/2,extra_quanta=sum(excess)/2,fourier_err=err)


if __name__=="__main__":
    check_filters()
    rows=[]
    cases=[(3,3,.01),(3,1,.01),(3,6,.01),(4,3,.01),(3,3,.5),(3,3,.0001),(3,3,1.)]
    for m,c,d in cases:
        for step in (1/12,1/32,1/80):
            for broken in (0,1):
                r=direct(m,c,d,step,broken)
                rows.append(r)
                if step==1/80 and not broken:
                    assert max(r["seed_err"],r["pair_err"],r["balance_err"])<1e-7
    save("receiver-ode",rows)
    assert max(rows[5]["seed_err"],rows[5]["pair_err"])>1e-3
    save("receiver-noise",[covariance(*x) for x in cases])
