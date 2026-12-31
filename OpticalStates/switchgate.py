"""53N. Verify the exact bound, then run controls independent of the proof."""
from math import pi,log,ceil
import numpy as np
from common import read,save
from onehump_search import wave
from switchgate_exact import check,S
from cheaploop import measure


def run():
    bounds=check()
    save("switchgate-data",bounds)
    rows=[]
    z=np.array([2*int(r["integer"])/S for r in read("onehump-trial") if r["variable"]=="angle"])
    for N in (16384,32768,65536):
        theta=2*pi*np.arange(N)/N
        g=np.sin(theta/2)**2
        for name,f,speed in [("trial",wave(z,N),None),("constant",np.full(N,pi/4),0.),
                              ("slower",np.arctan(np.sqrt(3)*np.sin(theta/2)),3/16),
                              ("sharp",np.arcsin(np.sin(theta/2)),.25)]:
            # Rotate from f(0), with successive exact angle changes.
            u=np.exp(1j*f[0])*np.cumprod(np.exp(1j*np.diff(f,prepend=f[0])))
            p,e,d=measure(f)
            q=u.imag**2
            v=np.fft.fft(np.sin(f),norm="forward")
            direct=np.mean(q*g)
            fourier=.5*(p-np.vdot(v,np.roll(v,1)).real)
            diff=max(abs(direct-fourier),abs(np.mean((1-g)*q)-(p-fourier)),np.max(abs(u-np.exp(1j*f))))
            assert diff<1e-9
            if speed is None:
                speed=.5*np.sum((z*np.arange(1,len(z)+1))**2)
                assert bounds[0]["trial_lower"]<=direct<=bounds[0]["trial_upper"]
                assert e<=.079830572 and p>=.5 and speed<.25
            else:
                assert abs(p-.5)<1e-9 and not bounds[0]["lower"]<=direct<=bounds[0]["upper"]
            rows.append(dict(control=name,N=N,pin_error=abs(u[0]-1),total=p,middle=direct,ends=p-direct,
                             speed2=speed,fft_speed2=d,cost=e,cost_margin=.079830572-e,
                             propagation_error=diff))
    save("switchgate-controls",rows)
    # One prechosen bounded reading per independent pulse, no trigger cuts.
    size=[]
    for r in (.01,.005,.002,.001):
        n=ceil(log(40)/(2*r*r))
        size.append(dict(radius=r,n=n,systematic=.002,lower=bounds[0]["lower"]-.002-r,
                         upper=bounds[0]["upper"]+.002+r))
    save("switchgate-noise",size)
    print(bounds[:2],rows[-3:],size[2])


if __name__=="__main__":
    run()
