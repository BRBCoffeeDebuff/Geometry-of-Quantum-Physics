"""37U. Compare real-space cuts, frequency integrals, exponential memories and a half integral."""
import math
import numpy as np
from scipy.integrate import quad, quad_vec, simpson
from scipy.special import xlogy
from common import save

pi=np.pi
A=4*np.log(2)/pi
jumps=np.array([1.,-2.,1.])


def kernel(u):
    """Integrate the Gaussian overlap and x+y analytically in the original cut."""
    r=np.arange(-1.,2.)
    c=r[None,:]*(1-u)-r[:,None]*u
    even=np.array([1.,-2.,1.])
    odd=np.array([-1.,0.,1.])
    past=(odd-even)/2
    real=-np.abs(c)
    cross=-xlogy(c,np.abs(c))/np.sqrt(pi)
    return np.array([even@real@even,odd@real@odd,2*past@real@past,
                     even@cross@odd,odd@cross@even,even@real@odd])


def band(rlo,rhi,width):
    """Integrate the Fourier answer over Gaussian frequency, with a finite rate band."""
    def value(x):
        if x==0:
            return np.zeros(5)
        lo,hi=rlo*width/x,rhi*width/x
        a,b=np.arctan(hi)-np.arctan(lo),hi/(1+hi**2)-lo/(1+lo**2)
        c=(1/(1+lo**2)-1/(1+hi**2))
        return 4*x*np.exp(-x*x)/pi*np.array([a+b,a-b,a,-x*c,x*x*a])
    return quad_vec(value,0,12,epsabs=1e-12,epsrel=1e-12,points=[rlo*width])[0]


def score(b):
    """Integrate all exponential rates first, for a unit tent. Compare with scalar output."""
    def rate(t):
        x=np.maximum(t-np.arange(3),0)
        s=x[:,None]+x
        m=xlogy(s,s)-xlogy(x,x)[:,None]-xlogy(x,x)
        return np.array([2*jumps@m@jumps,4*(jumps@np.sqrt(x))**2])/pi
    return quad_vec(rate,0,b,epsabs=2e-12,epsrel=2e-12,points=[1,2])[0] if b else np.zeros(2)


def memory(b,duration,steps):
    """Compute each memory directly on a time mesh. Integrate k on a compactified axis."""
    def energy(z):
        if z==1:
            return 2*min(b,2*duration)/pi
        k=z/(1-z)
        y=0.
        cost=0.
        for j,v in enumerate((1.,-1.,0.)):
            h=min(duration,b-j*duration) if j<2 else b-2*duration
            if h<=0:
                break
            t=np.linspace(0,h,steps+1)
            p=y*np.exp(-k*t)+v*(-np.expm1(-k*t)/k if k else t)
            cost+=simpson(p*p,x=t)
            y=p[-1]
        return 2*cost/(pi*(1-z)**2)
    return quad(energy,0,1,epsabs=1e-11,epsrel=1e-11)[0]


def gated(b):
    """Exact time integral of the scalar square using the elementary sqrt product."""
    total=0.
    for i,a in enumerate(jumps):
        for j,c in enumerate(jumps):
            m=abs(j-i)/2
            if b<=max(i,j):
                continue
            x=b-(i+j)/2
            val=x*x if m==0 else x*np.sqrt(x*x-m*m)-m*m*np.arccosh(x/m)
            total+=2*a*c*val/pi
    return total


def main():
    sigma=np.sqrt(pi)/2
    test=quad_vec(kernel,0,1,points=[.5],epsabs=1e-12,epsrel=1e-12)[0]
    assert np.max(abs(test-[1,1,1,-2*sigma/pi,2*sigma/pi,0]))<1e-9
    assert np.array_equal(score(0),[0,0])
    save("cut-real",[dict(even=test[0],odd=test[1],past=test[2],even_odd=test[3],
                          odd_even=test[4],same_input_cross=test[5],target=-sigma,
                          raw_ratio=-test[3]/sigma)])
    rows=[]
    for width in (1.,3.):
        for r in (2,10,100,1000,100000,1e11):
            e,o,p,x,g=band(1/r,r,width)
            rows.append(dict(width=width,k_min=1/r,k_max=r,even=e,odd=o,past=p,
                             mixed=x,target=-sigma,odd_pulse_past=g))
            assert abs((e+o)/2-p)<1e-10
        assert np.max(abs(np.array([e,o,p,x,g])-[1,1,1,-2*sigma/pi,1]))<1e-9
    save("cut-band",rows)
    rows=[]
    for b in np.arange(0,5.001,.025):
        bank,scalar=score(b)
        assert abs(scalar-gated(b))<1e-9 and 0<=bank<=scalar+1e-11 and scalar<=A
        rows.append(dict(time=b,bank=bank,scalar=scalar,full=A,
                         bank_blank=np.exp(-bank/A),scalar_blank=np.exp(-scalar/A)))
    save("cut-data",rows)
    rows=[]
    for duration in (1.,.4):
        for b in (1.,2.,3.):
            ref=score(b)[0]*duration**2
            prev=None
            for steps in (16,64,256,1024):
                v=memory(b*duration,duration,steps)
                rows.append(dict(duration=duration,time=b*duration,panels=steps,
                                 filter_total=v,ref=ref,difference=v-ref,
                                 extrapolation_error="" if prev is None else (16*v-prev)/15-ref))
                prev=v
            assert abs(v-ref)<1e-6
            assert abs(rows[-1]["extrapolation_error"])<1e-9
    save("cut-grid",rows)
    q1,q2=np.exp(-score(2)/A)
    margin=abs(q1-q2)/2-.001
    n=math.ceil(math.log(100)/(2*margin**2)) if margin>0 else "unresolved"
    save("cut-test",[dict(a=A,bank=q1,scalar=q2,difference=q1-q2,
                          midpoint=(q1+q2)/2,bias=.001,risk=.01,launches=n)])


if __name__=="__main__":
    main()
