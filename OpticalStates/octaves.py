"""40U. Neutral current excitation loss in a discretely scale-covariant device."""
from math import log,pi,ceil,exp,isqrt
import numpy as np
from scipy.special import roots_legendre
from common import save


def mask(u,v,theta,K,wrong=False):
    # Positive particle momentum u and positive hole momentum v.
    # The common normalization phases cancel in the neutral product.
    a=np.exp(1j*theta)
    z=np.ones(np.broadcast(u,v).shape,complex)
    for j in range(-K,K+1):
        b=2.**j*a
        t=(u-b)*(v+(b if wrong else b.conjugate()))
        z*=t/t.conj()
    return z


def quadrature(n):
    z,w=roots_legendre(n)
    return (1+z)/2,w/2


def partitions(n,J):
    z,w=quadrature(n)
    d=2.**(-np.arange(2,J+1))
    r=(d[:,None]*(1+z)).ravel()
    weights=(d[:,None]*w).ravel()
    return np.r_[r,1-r],np.r_[weights,weights]


def probability(E,theta=pi/12,K=62,n=16,J=32,wrong=False):
    r,w=partitions(n,J)
    u=E[:,None]*r
    v=E[:,None]*(1-r)
    return abs(mask(u,v,theta,K,wrong)@w)**2


def average(b,s=.001,theta=pi/12,K=62,n=16,J=32,h=8,wrong=False):
    x,w=quadrature(h)
    return float(w@probability(b*(1+s*(2*x-1)),theta,K,n,J,wrong))


def independent(E,theta=pi/12,K=60,step=.08,extent=25):
    # Log odds trapezoidal integration. Sum arguments for each charge
    # independently using atan2 instead of the rational product.
    z=np.arange(-ceil(extent/step),ceil(extent/step)+1)*step
    r=1/(1+np.exp(-z))
    v=1/(1+np.exp(z))
    u=E*r
    q=E*v
    phase=0.*u
    for j in range(-K,K+1):
        c=2.**j*np.cos(theta)
        d=2.**j*np.sin(theta)
        phase+=2*(np.arctan2(-d,u-c)+np.arctan2(-d,q+c))
    return abs(step*np.sum(r*v*np.exp(1j*phase)))**2


def check():
    rows=[]
    grid=[]
    for b,theta in [(1.,pi/12),(2.,pi/12),(sqrt2,pi/12),(1.,pi/2)]:
        ref=average(b,theta=theta)
        E,w=quadrature(12)
        alt=sum(v*independent(b*(1+.001*(2*x-1)),theta) for x,v in zip(E,w))
        assert abs(ref-alt)<1.e-6
        rows.append(dict(center=b,theta=theta,elastic=ref,multiple=1-ref,
             independent=alt,error=abs(alt-ref),identity=1,translation=1,
             wrong_hole=average(b,theta=theta,wrong=True)))
        for K,n,J,h in [(2,16,32,8),(6,16,32,8),(16,16,32,8),(40,16,32,8),
                   (62,3,32,8),(62,8,32,8),(62,16,5,8),(62,16,15,8),
                   (62,16,32,1),(62,16,32,2),(62,16,32,8),(72,24,40,12)]:
            p=average(b,theta=theta,K=K,n=n,J=J,h=h)
            grid.append(dict(center=b,theta=theta,K=K,order=n,endpoint=J,total=h,
                             elastic=p,error=abs(alt-p)))
            if K==72:
                assert abs(alt-p)<1.e-6
    assert abs(rows[0]["elastic"]-rows[1]["elastic"])<1.e-7
    save("octaves-data",rows)
    save("octaves-grid",grid)
    rows=[dict(center=b,spread=s,multiple=1-average(b,s=s,h=16))
          for b in [1.,sqrt2,2.] for s in [0.,.001,.01,.1]]
    save("octaves-bands",rows)
    rows=[]
    E=2.**np.linspace(-1,2,181)
    for b,f,g,j in zip(E,probability(E),probability(E,K=2),probability(E,pi/2)):
        rows.append(dict(E=b,multiple=1-f,finite=1-g,held=1-j))
    save("octaves-curve",rows)
    r=np.linspace(.002,.998,800)
    z=mask(r,1-r,pi/12,62)
    save("octaves-phase",[dict(share=t,real=v.real,imag=v.imag) for t,v in zip(r,z)])


def certificate(E):
    # All integers on dyadic nodes at a rational band center. Divide only at the very end
    # of each product. Both components then rounded down in fixed units.
    assert E==10**9 or E**2<2*10**18<(E+1)**2
    N=128
    K=26
    A=965925826
    B=258819045
    D=10**9
    Q=10**10
    def sqrt_bounds(a,xsign):
        t=4*a*a-2*D*D
        assert t*xsign>0 and (t*t-3*D**4)*xsign<0
        t=4*(a+1)**2-2*D*D
        assert t*xsign>0 and (t*t-3*D**4)*xsign>0
    sqrt_bounds(A,1)
    sqrt_bounds(B,-1)
    rx=ry=0
    for j in range(2,11):
        d=2**j*2*N
        for i in range(N):
            r=2*N+2*i+1
            for p in (r,d-r):
                x,y=1,0
                for k in range(-K,K+1):
                    base=E*2**max(0,-k)
                    m=d*2**max(k,0)
                    u=p*base-A*m
                    v=(d-p)*base+A*m
                    b=B*m
                    # (u-i b)(v-i b)
                    h,l=u*v-b*b,-b*(u+v)
                    x,y=x*h-y*l,x*l+y*h
                den=x*x+y*y
                mul=2**(10-j)
                rx+=mul*((Q*(x*x-y*y))//den)
                ry+=mul*((Q*2*x*y)//den)
    scale=Q*2**10*N
    base=isqrt((rx*rx+ry*ry)*10**12//scale**2)
    # Outward budgets in millionths, explained in octaves-proof.md.
    err=1954+130+3+2300+27000
    lo=max(0,base-err)
    hi=base+1+err
    assert 0<lo<hi<10**6
    return dict(center=E/D,n=N,K=K,x=rx,y=ry,scale=scale,midfloor=base,
          allowance=err,low=lo/1.e6,high=hi/1.e6,multiple_min=1-(hi/1.e6)**2,
          multiple_max=1-(lo/1.e6)**2)


def decision():
    a=certificate(10**9)
    b=certificate(1414213562)
    assert a["multiple_max"]<b["multiple_min"]
    save("octaves-bound",[a,b])
    hi=a["midfloor"]+1+a["allowance"]
    floor=(10**12-hi**2)//10**6/1.e6
    cut=floor/2
    bias=.01
    assert cut>bias
    n=ceil(log(100)/(2*(cut-bias)**2))
    save("octaves-test",[dict(target=floor,bias=bias,threshold=cut,n=n,count=int(n*cut)+1,
         each=exp(-2*n*(cut-bias)**2),previous=exp(-2*(n-1)*(cut-bias)**2))])


sqrt2=2**.5
if __name__=="__main__":
    decision()
    check()
