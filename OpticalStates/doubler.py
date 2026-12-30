"""42V. Discrete phase generation and log-periodic Gaussian control."""
import numpy as np
from math import pi,log,sqrt,exp,cos,sin,ceil
import mpmath as mp
from scipy.integrate import quad
from common import save


def phase():
    mp.mp.dps=75
    rows=[]
    for order,weights,num,den in [(3,[-1,2],-2,1),(5,[1,-10,16],-32,9)]:
        for k in range(1,11):
            c=2**k
            w=np.linspace(0,1,2001)
            M=int(mp.nint(mp.mpf(num)*c**order/den))
            def scaled(n):
                return sum(mp.mpf(u)*mp.power(2,-n*j) for j,u in enumerate(weights))
            def coeff(n):
                return -2*(-1)**((n-1)//2)*scaled(n)*M/n/c**n
            naive=sum(-2*u*np.arctan(w/(c*2**j)) for j,u in enumerate(weights))*M
            high=-2*M*sum(u*mp.atan(mp.mpf(1)/(c*2**j)) for j,u in enumerate(weights))
            series=sum(float(coeff(n))*(w**n) for n in range(order,order+56,2))
            B=abs(coeff(order)-1)+abs(coeff(order+2))
            assert abs(series[-1]-float(high))<1.e-13 and abs(high-1)<=B
            rows.append(dict(degree=order,k=k,rate=c,base_power=M,total_factors=sum(map(abs,weights))*abs(M),
                      bound=float(B),endpoint_mp=float(high-1),endpoint_float=naive[-1]-1,
                      max_float_error=np.max(abs(naive-w**order)),max_series_error=np.max(abs(series-w**order)),
                      float_discrepancy=np.max(abs(naive-series))))
    save("doubler-data",rows)


def spectra():
    L=log(2)
    def weight(x):
        return 1+.3*cos(2*pi*x/L)
    rows=[]
    for d in (.01,.05,.1,L/2,L):
        for c in [1,sqrt(2.),2.,3.,4.]:
            x=log(c)
            v=1+.3*cos(2*pi*x/L)*np.sinc(2*d/L)
            vq=quad(lambda w:weight(log(w))/w,exp(x-d),exp(x+d),epsabs=1e-13)[0]/(2*d)
            assert abs(v-vq)<1.e-7
            rows.append(dict(halfwidth=d,frequency=c,variance=v,quadrature=vq,score=exp(-v/2),
                             flat=exp(-.5),difference=exp(-v/2)-exp(-.5)))
    save("doubler-windows",rows)
    results=[]
    for d in (.01,.05,.1,L/2,L):
        r=[o for o in rows if o["halfwidth"]==d]
        diff=r[1]["score"]-r[0]["score"]
        margin=diff/2-.01
        n=ceil(8*log(100)/margin**2) if margin>0 else "unresolved"
        results.append(dict(halfwidth=d,contrast=diff,octave=r[2]["score"]-r[0]["score"],
                       triple=r[3]["score"]-r[0]["score"],threshold=diff/2,margin=margin,per_setting=n))
    save("doubler-contrast",results)


if __name__=="__main__":
    phase()
    spectra()
