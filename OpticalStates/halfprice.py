"""51D. Rational enclosure of the least mean angular order for perfect signs."""
from fractions import Fraction as F
from math import isqrt,comb,pi
import numpy as np
from scipy.special import roots_legendre
from common import save


def pi_interval():
    # Alternating arctan series in Machin's formula. Round outward.
    def pair(d):
        v=sum(F((-1)**i,(2*i+1)*d**(2*i+1)) for i in range(110))
        return v,v+F(1,221*d**221)
    a,b=pair(5)
    c,d=pair(239)
    q=10**125
    return F(int((16*a-4*d)*q),q),F(1+int((16*b-4*c)*q),q)


def trial(n):
    # Floating point chooses the trial vector only. The proof starts anew with integers.
    x,w=roots_legendre(200)
    t=pi*(1+x)/2
    i=np.arange(1,n+1,2)
    M=np.sin(i[:,None]*t)
    W=(M*(w*2*np.sin(t)/(1+np.cos(t)**2)))@M.T
    _,v=np.linalg.eigh(W/np.sqrt(np.outer(i,i)))
    b=v[:,-1]/np.sqrt(i)
    return [int(round(z*10**14)) for z in b/b[0]]


def polyadd(a,b):
    z=[0]*max(len(a),len(b))
    for t in [a,b]:
        for i,x in enumerate(t):
            z[i]+=x
    return z


def conv(a,b):
    z=[0]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for i,y in enumerate(b):
            z[i+j]+=x*y
    return z


def proof(b,cut):
    # f(t) = sin(t) P(cos(t)), with P an even integer polynomial.
    assert cut>=2*len(b)-1 and cut%2
    U=[[1],[0,2]]
    while len(U)<cut:
        U.append(polyadd([0]+[2*x for x in U[-1]],[-x for x in U[-2]]))
    P=[]
    for j,x in enumerate(b):
        P=polyadd(P,[x*k for k in U[2*j]])
    N=sum((2*j+1)*x*x for j,x in enumerate(b))
    def linear_y(p):
        # integral x^(2j)/(1+x^2) on [-1,1]
        m=[p/2]
        for j in range(1,cut+4):
            m.append(F(2,2*j-1)-m[-1])
        out=[]
        for i in range(0,cut,2):
            c=conv(conv(P,U[i]),[1,0,-1])
            out.append(4*sum(x*y for x,y in zip(c[::2],m))/p)
        return out
    def norm2(r):
        # r = 1/sqrt(2). Integrate cos^(2j)/(1+cos^2)^2 with normalized dt.
        c=conv(conv(P,P),[1,0,-2,0,1])
        a=[r]
        z=[3*r/4]
        for j in range(1,len(c[::2])):
            z.append(a[-1]-z[-1])
            a.append(F(comb(2*j-2,j-1),4**(j-1))-a[-1])
        return 8*sum(x*y for x,y in zip(c[::2],z))
    q=10**125
    s=isqrt(q*q//2)
    W2=max(norm2(F(x,q)) for x in [s,s+1])
    Y=[linear_y(p) for p in pi_interval()]
    mu=[sum(x*y for x,y in zip(b,z))/N for z in Y]
    lo,hi=min(mu),max(mu)
    small=[]
    large=[]
    for a,d in zip(*Y):
        small.append(0 if a*d<=0 else min(a*a,d*d))
        large.append(max(a*a,d*d))
    tail=W2-sum(small)
    assert lo>1 and tail>=0
    residual=(sum(x/(2*j+1) for j,x in enumerate(large))+tail/(cut+1))/N-lo**2
    assert residual>=0
    L=1/(hi+residual/(lo-1))
    H=1/lo
    # All assertions use exact fractions, including conversion to decimal endpoints.
    scale=10**12
    l=int(L*scale)
    h=int(H*scale)+1
    assert F(l,scale)<=L<=H<=F(h,scale)
    return dict(order=2*len(b)-1,cut=cut,low=l/scale,high=h/scale,gap=(h-l)/scale,
                residual2=float(residual),tail_norm2=float(tail/N),cost=float(H))


def wave(theta,b):
    z=np.zeros_like(theta)
    mask=abs(theta)<pi/2
    t=np.arccos(np.tan(theta[mask]/2))
    for i,v in enumerate(b):
        z[mask]+=v/b[0]*np.sin((2*i+1)*t)
    return z


def main():
    audit=[]
    vectors=[]
    for n in [1,3,7,15,31]:
        b=trial(n)
        audit.append(proof(b,2*n+1))
        vectors.extend(dict(order=n,frequency=2*i+1,integer=x) for i,x in enumerate(b))
    assert audit[-1]["gap"]<1.e-4
    save("halfprice-data",audit)
    save("halfprice-trial",vectors)
    grids=[]
    for level in [9,11,13,15,17,19]:
        L=2**level
        t=2*pi*np.arange(L)/L-pi
        f=wave(t,b)
        norm=np.mean(f*f)
        p=abs(np.fft.fft(f)/L)**2/norm
        cost=abs(np.fft.fftfreq(L)*L)@p
        grids.append(dict(grid=L,energy=cost,reference=audit[-1]["cost"],
                          difference=abs(cost-audit[-1]["cost"]),blank=np.mean(f[abs(t)>pi/2]**2)))
    assert grids[-1]["difference"]<1.e-4 and abs(p.sum()-1)<1.e-10
    save("halfprice-grid",grids)
    t=np.linspace(-pi,pi,601)
    f=wave(t,b)/np.sqrt(norm)
    save("halfprice-shape",[dict(angle=x/pi,trial=y,control=2*max(np.cos(x),0.)) for x,y in zip(t,f)])
    print(audit[-1],grids[-1])


if __name__=="__main__":
    main()
