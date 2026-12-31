"""52S. A bounded common turn with a one-sided test on the return."""
from math import pi,sin,cos
import numpy as np
from scipy.integrate import quad
from scipy.stats import binom
from scipy.special import roots_legendre
from common import save


def score(x):
    # x = total order mismatch divided by the desired half-width
    y=abs(x)
    return (pi/2)**2*(1-y)*np.sinc((1-y)/2)**2/(1+y)


def integrate(x):
    return quad(lambda u:pi/2*sin(pi*u),0,1,weight="cos",wvar=pi*x,
                epsabs=1e-12,epsrel=1e-12)[0]


def main():
    data=[]
    for x in [*np.linspace(-6,6,601),-1.,1.,1+1e-8,13.9,-90,111.4,2000.125]:
        a=score(x)
        b=integrate(x)
        data.append(dict(x=x,ideal=a,quadrature=b,error=abs(a-b),short=score(.9*x),
                         flat=np.sinc(x)))
    assert max(r["error"] for r in data)<1e-9
    save("clockwindow-data",data)
    discrete=[]
    for m in [4,16,64,256]:
        u=np.arange(m+1)/m
        p=np.sin(np.pi*u)
        p/=p.sum()
        for x in [.1,.99,1.,2.,2.5,2*m,4*m]:
            discrete.append(dict(steps=m,x=x,grid=p@np.cos(np.pi*x*u),exact=score(x)))
    save("clockwindow-grid",discrete)
    rng=np.random.default_rng(5219)
    rows=[]
    for name,w,center,width in [("pair",1.,0.,0.),("near",1.,.001,0.),
                                ("edge",1.,1.,0.),("opposite",1.,-2.,0.),
                                ("other_spin",0.,0.,0.),("mixture",.9,0.,0.),
                                ("uniform",1.,0.,2.),("band",1.,1.25,.38)]:
        M=60000
        t=np.sqrt(rng.random(M))
        u=np.arccos(1-2*rng.random(M))/pi
        x=rng.uniform(center-width,center+width,size=M)
        d=np.where(rng.random(M)<w,t,t*(4*t-3))
        p=(1+d*np.cos(pi*x*u))/2
        bits=rng.random(M)<p
        F=quad(lambda s:score(center+width*s),-1,1,epsabs=1e-12)[0]/2
        G=quad(lambda s:pi/2*sin(pi*s)*cos(pi*s*center)*np.sinc(s*width),0,1,epsabs=1e-12)[0]
        assert abs(F-G)<1e-9
        alt=.5+w*F/3
        z=(bits.mean()-alt)/np.sqrt(alt*(1-alt)/M)
        rows.append(dict(case=name,n=M,first=w,center=center,halfwidth=width,
                         predicted=alt,error=abs(F-G),observed=bits.mean(),z=z))
    save("clockwindow-sample",rows)
    q=[]
    for r in [4,8,16,32,64,128]:
        y,f=roots_legendre(r)
        u=(y+1)/2
        for x in [1,2.5,40.5]:
            q.append(dict(nodes=r,x=x,error=abs((pi/4*f*np.sin(pi*u))@np.cos(pi*x*u)-score(x))))
    save("clockwindow-refine",q)
    c=[]
    for f in [0.,.05,.1,.2,.4,.6,1.,1.25,2.,3.]:
        prob=.5+score(f)/3-.003
        cut=int(binom.isf(.025,6000,.803))+1
        c.append(dict(mismatch=f,rate=prob,threshold=cut,power=binom.sf(cut-1,6000,prob)))
    save("clockwindow-power",c)
    print(max(i["error"] for i in data),max(abs(i["z"]) for i in rows),max(i["error"] for i in rows))


if __name__=="__main__":
    main()
