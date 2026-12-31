"""Ring calibration counterexample and a separate, explicitly quantized comparator."""
from math import pi,exp,sqrt,log
import numpy as np
from scipy.linalg import expm
from common import save

cases={"cosine":(1,[(1,.8,0.)]),
       "held":(-1,[(2,.35,.27),(5,.42,-1.2),(11,.08,.8)]),
       "neutral":(0,[(1,.8,0.)]),"uniform":(1,[])}


def profile(x,w,terms):
    return np.zeros_like(x)+w+sum(a*np.cos(2*pi*m*x+theta) for m,a,theta in terms)


def direct():
    rows=[]
    for name,(w,terms) in cases.items():
        for G,q in ((1.,1.),(2.,1.),(1/3,1.),(1.,2.)):
            cap=G
            v=G/cap
            for N in (64,128,512):
                x=np.arange(N)/N
                rho=q*profile(x-.37*v,w,terms)
                V=rho/cap
                I=G*V
                energy=np.mean(rho*V)/2
                exact=q*q/(2*cap)*(w*w+sum(a*a/2 for m,a,t in terms))
                assert abs(energy-exact)<1e-10 and abs(rho.mean()-q*w)<1e-10
                rows.append(dict(wave=name,G=G,cap=cap,q=q,grid=N,period=1/v,charge=rho.mean(),
                      rms_current=np.sqrt(np.mean(I*I)),rms_voltage=np.sqrt(np.mean(V*V)),
                      energy=energy,energy_per_omega=energy/(2*pi*v),formula_error=abs(energy-exact)))
    save("edge-data",rows)
    w,terms=cases["held"]
    save("edge-trace",[dict(x=x,current=profile(x,w,terms),volts1=profile(x,w,terms),
                          volts2=profile(x,w,terms)/2) for x in np.arange(257)/256])


def propagate():
    # Lax-Wendroff in flux form. Only use the exact wave for the final residual.
    rows=[]
    w,terms=cases["held"]
    for G in (1.,2.,1/3):
        cap=G
        for N in (64,128,256,512,1024,2048):
            x=np.arange(N)/N
            r=profile(x,w,terms)
            dt=.5/N
            T=.375
            initial=np.mean(r*r)/(2*cap)
            for _ in range(round(T/dt)):
                right=np.roll(r,-1)
                face=(right+r)/2-(G/cap)*dt*N*(right-r)/2
                flux=G*(face/cap)
                r-=dt*N*(flux-np.roll(flux,1))
            error=np.sqrt(np.mean((r-profile(x-T,w,terms))**2))
            assert abs(r.mean()-w)<1e-10
            rows.append(dict(G=G,N=N,dt=dt,T=T,charge_err=abs(r.mean()-w),rms_err=error,
                        energy_drift=np.mean(r*r)/(2*cap)-initial))
        assert rows[-1]["rms_err"]<.001
    save("edge-propagate",rows)


def quantum():
    # h = 1 in these comparison units. Use the oscillator representation only here.
    rows=[]
    for k in (1,3,5):
        for dim in (12,24,48):
            a=np.diag(np.sqrt(np.arange(1,dim)),1)
            u=a/sqrt(k)
            H=k*u.T@u
            E=np.linalg.eigvalsh(H)
            assert abs(E[1]-E[0]-1)<1e-12
            take=.4*sqrt(k)
            state=expm(take*(a.T-a))[:,0]
            energy=state@H@state
            var=state@H@H@state-energy**2
            amplitude=state@(u.T+u)@state
            if dim>=24:
                assert abs(amplitude-.8)<1e-10 and abs(energy-.16*k)<1e-10
                assert abs(var-energy)<1e-10
            rows.append(dict(level=k,dim=dim,charge_cost=k/2,charge_curvature=k,
                   neutral_gap=E[1]-E[0],amplitude=amplitude,mean_neutral=energy,
                   var_neutral=var,p_vacuum=state[0]**2,p_one=state[1]**2,
                   extra_charging_curvature=k+.7))
    save("edge-state",rows)
    save("edge-scan",[dict(a=a,**{"k"+str(k):k*a*a/4 for k in (1,3,5)})
                     for a in np.linspace(0,2.2,221)])


def precision():
    n=1024
    d=.25-2*.02
    save("edge-test",[dict(trials=n,null_diff=0,alternative=.5,bias_per_arm=.02,
           threshold=.25,false_alarm=2*exp(-n*d*d),miss=exp(-n*d*d),
           n_for_001=int(np.ceil(log(2000)/d**2)))])


if __name__=="__main__":
    direct()
    propagate()
    quantum()
    precision()
