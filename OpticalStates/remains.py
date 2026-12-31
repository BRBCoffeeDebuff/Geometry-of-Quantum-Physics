"""39V. Conditional fields, via the multiplier and independently via Fock amplitudes."""
import numpy as np
from math import sqrt,pi,exp
from fractions import Fraction as F
from scipy.special import ndtri,ndtr,roots_hermitenorm,roots_legendre
from scipy.stats import binom
from common import read,save
from recognize import V,b,w,q
from recognize_cert import U,Z,dot,specs
from remains_cert import verify

j=1-b
a=sqrt(b)
c=sqrt(j)
Hv=48*pi/35
Hu=42/V
Hur=(sqrt(Hv*V)-a*Hu)/c
Hr=(Hv-2*a*sqrt(Hv*V)+b*Hu)/j


def finite(power):
    # Use precisely the 39U feasible effect including its certified thinning.
    r=[v for v in read("recognize-basis") if int(v["power"])==power]
    n=len(r)
    cols=[[int(v[f"c{i}"]) for i in range(n)] for v in r]
    delta=F(max(sum(abs(dot(x,y)-(U**2 if i==h else 0)) for h,y in enumerate(cols))
                for i,x in enumerate(cols)),U**2)
    picked=[x for x,v in zip(cols,r) if int(v["take"])]
    p=specs(n)[0]
    dark=sum(sum(xx**2*pp for xx,pp in zip(x,p)) for x in picked)
    upper=F(dark,Z*U**2)/(1+delta)+F(2*n,Z)
    factor=min(F(1),F(1,10**power)/upper)/(1+delta)
    return np.array(picked,dtype=float).T/U*sqrt(float(factor))


def normal(x):
    return exp(-.5*x*x)/sqrt(2*pi)


def position(h):
    d=2*ndtr(-h)
    m2=d+2*h*normal(h)
    m4=3*m2+2*h**3*normal(h)
    z2=(V*m2+d)/w**2
    i0=V/4*(m2+V*d)/w**2
    i1=j*i0+b*V/4*(V*m4+(V*V-4*V+1)*m2+3*V*d)/w**4
    t=1+V/2
    u=h*w/sqrt(t)
    e0=2*ndtr(-u)/sqrt(t)
    e1=b*V/(4*t**1.5)*(2*ndtr(-u)+2*u*normal(u))
    return np.array([d,z2,i0,i1,e0,e1])


def integrate(R,n):
    # Derivatives and norms by quadrature, no photon expansion.
    z,t=roots_hermitenorm(n)
    t/=sqrt(2*pi)
    g=np.zeros((n,len(R)))
    g[:,0]=sqrt(2*sqrt(w)/(1+w))*np.exp(-(w-1)*z*z/4)
    for k in range(len(R)-1):
        g[:,k+1]=(sqrt(w*q)*z*g[:,k]-(q*sqrt(k)*g[:,k-1] if k else 0))/sqrt(k+1)
    gp=-(w-1)/2*z[:,None]*g
    gp[:,1:]+=g[:,:-1]*np.sqrt(w*q*np.arange(1,len(R)))
    g=g@R
    gp=gp@R
    f=t*(g*g).sum(axis=1)
    df=t*(gp*gp).sum(axis=1)
    return np.array([sum(f),z**2@f,sum(df),(j+b*z**2)@df,
                    sum((t@g)**2),b*sum(((t*z)@g)**2)])


def expected(x,one):
    d,z2,i0,i1,e0,e1=x
    p=j*d+b*z2 if one else d
    inc=i1 if one else i0
    return np.array([p,(e1 if one else e0)/p,
                     one+inc/p,one+b*inc/p,j*inc/p,
                     (Hv*z2*one+Hu*inc)/p])


def position_amplitudes(h,m,n):
    # Exact conditional Fock amplitudes at each position. Integrate Y>h
    # and use reflection for both signs.
    x,t=roots_legendre(n)
    y=h+(x+1)*(14-h)/2
    den=1+V/2
    g=np.zeros((m+1,n))
    g[0]=sqrt(w/(sqrt(2*pi)*den))*np.exp(-w*w*y*y/(4*den))*np.sqrt(t*(14-h))
    for k in range(m):
        g[k+1]=(sqrt(V)*w*y*g[k]-V*sqrt(k)*g[k-1])/(2*den*sqrt(k+1))
    return g


def quantum_amplitudes(R,m):
    # Bivariate generating function gives the field Fock coefficients.
    g=np.zeros((m+1,len(R)))
    g[0,0]=sqrt((1-q)*sqrt(1-q*q))
    for k in range(2,m+1,2):
        g[k,0]=-q*sqrt((k-1)/k)*g[k-2,0]
    for i in range(len(R)-1):
        g[1:,i+1]=np.sqrt(q*(1-q*q)*np.arange(1,m+1))*g[:-1,i]
        if i:
            g[:,i+1]+=q*q*sqrt(i)*g[:,i-1]
        g[:,i+1]/=sqrt(i+1)
    return g@R


def fock(g,one):
    m=len(g)-1
    k=np.arange(m)[:,None]
    # x has the spectator mode empty, y has it occupied once.
    x=g[:-1].copy()
    y=np.zeros_like(x)
    if one:
        x=a*(np.sqrt(k+1)*g[1:]+np.sqrt(k)*np.roll(g[:-1],1,axis=0))
        y=c*g[:-1]
    p=np.sum(x*x+y*y)
    uu=np.sum(k*(x*x+y*y))
    rr=np.sum(y*y)
    cross=np.sum(np.sqrt(k[1:])*x[1:]*y[:-1])
    nv=b*uu+j*rr+2*a*c*cross
    ns=j*uu+b*rr-2*a*c*cross
    en=Hu*uu+Hr*rr+2*Hur*cross
    no_v=np.sum((c**k*x-a*np.sqrt(k)*c**(k-1)*np.roll(y,1,axis=0))**2)/p
    return np.array([p,np.sum(x[0]**2)/p,(uu+rr)/p,nv/p,ns/p,en/p]),no_v,(Hu*uu+Hr*rr)/p


def totals():
    # Closed-form unconditioned vacuum probabilities from momentum kicks.
    return np.array([1,1,V/4,V/4,1/sqrt(1+V/2),b*V/4/(1+V/2)**1.5])


def launch():
    data=[]
    tests=[]
    checks=[]
    for power in [2,4,6]:
        d=10.**-power
        h=-ndtri(d/2)
        R=finite(power)
        for method in ["position","finite"]:
            pos=method=="position"
            x=position(h) if pos else integrate(R,256)
            assert abs(x[0]/d-1)<1e-7
            for one in [0,1]:
                y=expected(x,one)
                for m in [24,48,96,192,320]:
                    g=position_amplitudes(h,m,128) if pos else quantum_amplitudes(R,m)
                    z,p0,wrong=fock(g,one)
                    checks.append(dict(power=power,method=method,input=one,levels=m,
                         error=max(abs(y-z)),empty_mode=p0,energy=z[5],no_cross=wrong))
                assert max(abs(y-z))<1e-6,(power,method,one,y,z)
                if one:
                    assert z[1]<=p0<=b*x[0]/z[0]+1e-10
                for group,v in [("yes",x),("no",totals()-x),("all",totals())]:
                    p,blank,num,nv,ns,en=expected(v,one)
                    data.append(dict(power=power,method=method,input=one,group=group,
                         probability=p,vacuum=blank,empty_incoming=p0 if group=="yes" else "",
                         photons=num,original=nv,orthogonal=ns,energy=en,
                         count_as_energy=num*Hv))
            if power==4:
                for n in [16,32,64,96,192]:
                    zz=fock(position_amplitudes(h,320,n),1)[0] if pos else expected(integrate(R,n),1)
                    tests.append(dict(method=method,nodes=n,error=max(abs(zz-y)),
                                      power=zz[0],vacuum=zz[1],energy=zz[5]))
    save("remains-data",data)
    save("remains-grid",checks)
    save("remains-integration",tests)


def off(g,one,eff):
    # No click in a monitor of the incident mode after detector inefficiency.
    k=np.arange(len(g)-1)[:,None]
    u=1-eff*b
    if not one:
        return np.sum(g[:-1]**2*u**k)
    z=-eff*a*c
    y=c*np.roll(g[:-1],1,axis=0)
    y[0]=0
    x=a*(np.sqrt(k)*y/c+np.sqrt(k+1)*g[1:])
    return np.sum(x*x*u**k+y*y*((1-eff*j)*u**(k-1)+(k-1)*z*z*u**(k-2))
                  +2*np.sqrt(k)*z*u**(k-1)*x*y)


def counter():
    cap=.0001
    noise=.001
    eff=.8
    rows=[]
    for method in ["position","finite"]:
        if method=="position":
            x=position(-ndtri(cap/2))
            g=position_amplitudes(-ndtri(cap/2),320,128)
        else:
            R=finite(4)
            x=integrate(R,256)
            g=quantum_amplitudes(R,320)
        for one in (0,1):
            hit=expected(x,one)[0]
            assert abs(off(g,one,0)-hit)<1e-12
            assert abs(off(g,one,1)/hit-fock(g,one)[1])<1e-10
            k=b*V/4
            f=1+2*eff*k
            blank=(1-noise)/sqrt(f)
            if one:
                blank*=1-eff+eff**2*k/f
            yes_blank=(1-noise)*off(g,one,eff)
            joint=hit-yes_blank
            no_blank=blank-yes_blank
            no_click=1-hit-no_blank
            assert min(no_blank,yes_blank,no_click,joint)>0
            if one:
                assert joint>=eff*(hit-b*x[0])>.00085
            rows.append(dict(method=method,photon=one,efficiency=eff,dark=noise,
                        neither=no_blank,pointer_only=yes_blank,
                        monitor_only=no_click,both=joint,if_empty=hit*noise))
    save("remains-counter",rows)
    n=25000
    save("remains-test",[dict(n=n,first_reject_empty=7,empty_max=.000052,
               model_min=.0008,alpha=binom.sf(6,n,.000052),miss=binom.cdf(6,n,.0008))])


if __name__=="__main__":
    launch()
    counter()
    verify()
