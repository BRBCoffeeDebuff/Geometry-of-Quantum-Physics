"""Compensation cost in photon units. Primary T=1, energy=1, action scale=1."""
import numpy as np
from scipy.special import xlogy
from scipy.integrate import quad
from source import h, design, system, voltage_run, grid, save

Y=.4
eig,z,_,area=design(Y,1.,None)
slope=area**2/np.pi


def f(lag):
    return z@h(Y,lag)


def time_kernel(n,S):
    # For a bipolar pulse the positive photon integral equals MINUS the log kernel.
    # Split the first square about its diagonal, then integrate t=x*(1-u^4).
    u,w=grid(n)
    x=u**4
    weighted=4*u**3*w*f(x)
    v=u**4
    t=x[:,None]*(1-v)
    integrand=(4*u**3*w)[None,:]*f(t.ravel()).reshape(t.shape)*np.log(x[:,None]*v)
    first=2*(weighted*x)@integrand.sum(axis=1)
    a=x/S
    cross=weighted@(np.log(S)-1+(1+a)*np.log1p(a)-xlogy(a,a))
    last=area**2*(np.log(S)-1.5)
    return (-first+2*area*cross-last)/(np.pi*(1+area**2/S))


def spectrum(w):
    """Integrate the two damped sinusoidal terms at arbitrary angular frequency."""
    A,B=system(Y)
    ev,V=np.linalg.eig(A)
    c=(z@V)*np.linalg.solve(V,B)
    return sum(a*np.expm1(p-1j*w)/(p-1j*w) for a,p in zip(c,ev))


def panels(start,stop,max_width,n):
    x,w=grid(n)
    segments=max(1,int(np.ceil((stop-start)/max_width)))
    width=(stop-start)/segments
    return start+width*(np.arange(segments)[:,None]+x).ravel(),np.tile(w*width,segments)


def positive_freq(S,stop=10000.,sw=24000.,n=12):
    # Low and middle frequencies integrate both phases. Above w*S=sw
    # also resolve the first pulse, but drop the rapidly oscillating cross term.
    mid=min(stop,sw/S)
    w,q=panels(0.,mid,np.pi/max(1.,S),n)
    G=spectrum(w)-area*np.expm1(1j*w*S)/(1j*w*S)
    value=q@(abs(G)**2/w)
    if mid<stop:
        # Dyadic subdivision near the small lower endpoint.
        while mid<stop:
            end=min(stop,2*mid)
            w,q=panels(mid,end,np.pi,n)
            a=area/(w*S)
            value+=q@((abs(spectrum(w)-1j*a)**2+a*a)/w)
            mid=end
    return value/(np.pi*(1+area**2/S))


def low_band(S,edge):
    # Partial photon integral from 0 to edge. Small when edge*S is small.
    x,w=panels(0.,edge,np.pi/max(1.,S),12)
    G=spectrum(x)-area*np.expm1(1j*x*S)/(1j*x*S)
    return w@(abs(G)**2/x)/(np.pi*(1+area**2/S))


def lower(delta):
    # Analytic lower bound using Re F >= area - w^2/(2 sqrt(5)) and the spectral gap.
    d2=2*delta*eig[1]/(eig[1]-eig[0])
    eta=d2/slope
    edge=np.sqrt(area*np.sqrt(5))
    return max(0.,slope*(np.log1p(edge/eta)-.5)-d2/eta)


def run():
    data,refine,cutoffs=[],[],[]
    before=None
    for j in range(1,7):
        delta=10.**(-j)
        S=area**2*(1-delta)/delta
        norm=np.sqrt(1+area**2/S)
        cost=time_kernel(96,S)
        for n in (12,24,48,96):
            val=time_kernel(n,S)
            refine.append(dict(delta=delta,method="log",order=n,upper="",switch="",value=val,error=abs(val-cost)))
            if n==48:
                assert abs(val-cost)<1e-6
        for end,sw,n in ((250.,800.,8),(2500.,800.,8),(2500.,6000.,8),
                         (10000.,24000.,8),(10000.,24000.,12)):
            val=positive_freq(S,end,sw,n)
            refine.append(dict(delta=delta,method="waves",order=n,upper=end,switch=sw,
                               value=val,error=abs(val-cost)))
        assert abs(val-cost)<1e-6 and cost>=lower(delta)
        # The constant correction begins *after* the state has been read.
        first=voltage_run(Y,1.,z/norm,0.,None)
        assert abs(first["stored"]-eig[-1]*(1-delta))<1e-10
        assert abs(first["total"]+area**2/(S*norm**2)-1)<1e-10
        data.append(dict(delta=delta,correction_time=S,stored=first["stored"],
                         incident_by_T=first["total"],late_energy=area**2/(S*norm**2),
                         lower=lower(delta),mean_number=cost,spectral=val,
                         unbounded_part=slope*np.log(1/delta),
                         observed_slope=(cost-before)/np.log(10) if before else "",target_slope=slope))
        before=cost
        for edge in [1e-4,.001,.01,.1]:
            missing=low_band(S,edge)
            cutoffs.append(dict(delta=delta,low_edge=edge,full=cost,below=missing,recorded=cost-missing))
    assert abs(data[-1]["observed_slope"]-slope)<.001
    save("source-cost",data)
    save("source-refine",refine)
    save("source-infrared",cutoffs)
    print("max final frequency vs time",max(abs(r["mean_number"]-r["spectral"]) for r in data))
    vacuum=[]
    for k in range(1,8):
        def energy(t,p):
            w=np.exp(t)
            return Y/np.pi*w**p/((1-w*w)**2+4*Y*Y*w*w)
        hi=k*np.log(10.)
        e=[quad(energy,-40.,hi,args=(p,),points=[0.],epsabs=1e-12,epsrel=1e-12)[0] for p in (2,4)]
        vacuum.append(dict(cutoff=10.**k,inductor=e[0],capacitor=e[1],
                           growth=e[1]-vacuum[-1]["capacitor"] if vacuum else "",
                           predicted_per_decade=Y*np.log(10.)/np.pi))
    assert abs(vacuum[-1]["growth"]-vacuum[-1]["predicted_per_decade"])<1e-9
    save("source-vacuum",vacuum)


if __name__=="__main__":
    run()
