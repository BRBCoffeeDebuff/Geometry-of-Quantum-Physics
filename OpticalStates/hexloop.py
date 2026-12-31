"""51J. A winding and a speed cost on the disjoint three-record pairs."""
from math import pi
import numpy as np
from scipy.integrate import quad
from common import save


def motion(t,w,ripple):
    u=w*(t+.5*ripple*np.sin(2*t))*3/pi
    j=np.floor(u).astype(int)
    a=(u-j)*pi/2
    first=((j+1)//2)%3
    destinations=(first+1)%3
    x=np.eye(3)[first]
    y=np.eye(3)[destinations]
    move=(j%2==0)
    v=np.where(move,a,0.)
    r=x*np.cos(v[:,None])+y*np.sin(v[:,None])
    dr=(-x*np.sin(v[:,None])+y*np.cos(v[:,None]))*(move*1.5*w*(1+ripple*np.cos(2*t)))[:,None]
    return r,dr


def metrics(N,w,dark=0.,ripple=0.):
    step=2*pi/N
    t=(np.arange(N)+.5)*step
    x,dx=motion(t,w,ripple)
    p=(1-dark)*x**2+dark/3
    r=np.sqrt(p)
    opp=np.roll(p,N//2,axis=0)
    dr=(1-dark)*x*dx/np.where(r>0,r,1.)
    error=np.minimum(p,opp).sum(axis=1).mean()/2
    energy=(dr**2).sum(axis=1).mean()
    delta=p-opp
    z=delta@np.exp(2j*pi*np.arange(3)/3)
    degree=np.angle(np.roll(z,-1)*z.conj()).sum()/(2*pi) if abs(z).min()>1.e-10 else ""
    dist=np.linalg.norm(np.roll(r,-1,axis=0)-r,axis=1)
    numerical=np.mean((2*np.arcsin(dist/2)/step)**2)
    if w%2 and dark<1:
        assert abs(degree-w)<1.e-8 and abs(error-dark/2)<1.e-8
    if w%2 and not dark and not ripple:
        assert abs(energy-9*w*w/8)<1.e-8
    if w%2==0:
        assert abs(error-.5)<1.e-8
    return dict(N=N,w=w,dark=dark,ripple=ripple,winding=degree,error=error,energy=energy,
                chord_energy=numerical,length=np.linalg.norm(dr,axis=1).sum()*step)


def main():
    tests=[metrics(n,w,d,r) for n in [360,3600,36000]
           for w,d,r in [(1,0.,0.),(-1,0.,0.),(3,0.,0.),(2,0.,0.),(1,0.,.6),(1,.1,0.),(1,1.,0.)]]
    save("hexloop-data",tests)
    noise=[]
    for a in np.linspace(0.,1.,101):
        row=metrics(3600,1,a)
        def rate(x):
            c,s=np.cos(x)**2,np.sin(x)**2
            return (1-a)**2*c*s*(1/((1-a)*c+a/3)+1/((1-a)*s+a/3))
        exact=9/8*2/pi*quad(rate,0,pi/2,epsabs=1.e-12)[0]
        assert abs(row["energy"]-exact)<1.e-8
        noise.append(dict(**row,quadrature=exact))
    save("hexloop-noise",noise)
    t=np.linspace(0,2*pi,721)
    x,_=motion(t,1,0)
    y,_=motion(t+pi,1,0)
    p=x**2
    z=(p-y**2)@np.exp(2j*pi*np.arange(3)/3)
    save("hexloop-path",[dict(turn=a/(2*pi),X=b.real,Y=b.imag,p0=c[0],p1=c[1],p2=c[2])
                          for a,b,c in zip(t,z,p)])
    print(noise[10],tests[-3])


if __name__=="__main__":
    main()
