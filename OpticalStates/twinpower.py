"""41T. Reflect a spectral zero. Compare intensities, modes and pairwise costs."""
from math import sqrt,acos,pi,exp,log,ceil,factorial,gamma
import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import expm
from common import save
from oneangle import exchange,V
from lastterm import hmatrix

CASES=[("double",2+1j,2+1j),("exception",3+1j,6+1j),("opposite",2+1j,2-1j),
       ("real",2+1j,4.),("general",4-.7j,1.3+2.2j)]


def coefficients(u,v):
    high=np.array([u*v,-u-v,1.],complex)
    h=np.array([6-2*(u+v)+u*v,u+v-6,2.],complex)
    n=np.dot(np.arange(1,4),abs(h)**2)
    return high,h,n


def shape(x,u,v):
    return (x-u)*(x-v)*np.exp(-x/2)/sqrt(coefficients(u,v)[2])


def trace_amplitude(t,u,v):
    poly,h,n=coefficients(u,v)
    return sum(z*gamma(j+1.5)/(.5+1j*t)**(j+1.5) for j,z in enumerate(poly))/sqrt(2*pi*n)


def readmode(u,v,dt=0.,first=False):
    poly,h,n=coefficients(u,v)
    ref=[1.] if first else [sqrt(2),-1/sqrt(2)]
    return abs(sum(b*factorial(j+1)/(1+1j*dt)**(j+2)
                   for j,b in enumerate(np.convolve(ref,poly))))**2/n


def properties(u,v):
    p,h,n=coefficients(u,v)
    H=hmatrix(h)
    vals=np.linalg.eigvalsh(H@H.conj().T)
    e2=vals@np.roll(vals,1)
    sig=np.linalg.svd(H,compute_uv=False)/sqrt(n)
    angle=acos(min(1.,sig[0]))
    K,aligned=exchange(sig)
    hit=abs(np.vdot(aligned@V,expm(-1j*angle*K)@V[0]))**2
    expected=abs(2*h[0]-h[1]**2)**2+8*abs(h[1])**2+48.
    err=max(abs(e2-expected)/(n*n),abs(np.prod(vals)-64.)/n**3,abs(hit-1),
            abs(readmode(u,v)-2*abs(h[1])**2/n),abs(sig[0]**2-vals[-1]/n))
    return dict(norm=n,e2=e2,m=sig[0],cost=angle,hit=hit,p2=readmode(u,v),
                p1=readmode(u,v,first=True),error=err)


def check():
    rows=[]
    offsets=[]
    checks=[]
    rng=np.random.default_rng(4125)
    pairs=CASES+[(str(i),rng.uniform(-2,8)+1j*rng.uniform(-3,3),
                  rng.uniform(-2,8)+1j*rng.uniform(-3,3)) for i in range(256)]
    for i,(name,u,v) in enumerate(pairs):
        u,v=complex(u),complex(v)
        a,b=properties(u,v),properties(u,v.conjugate())
        N=a["norm"]
        pred=16*u.imag*v.imag*((u.real-4)*(v.real-4)+2)
        err=max(abs(a["e2"]-b["e2"]-pred)/N**2,abs(a["norm"]-b["norm"])/N,
                abs(a["p2"]-b["p2"]-8*u.imag*v.imag/N),a["error"],b["error"],
                abs(a["cost"]-properties(u.conjugate(),v.conjugate())["cost"]))
        assert err<1.e-9
        if abs(pred)>1.e-8:
            assert (a["cost"]-b["cost"])*pred>0.
        checks.append(dict(case=name,U=u.real,y=u.imag,V=v.real,z=v.imag,N=N,
                       e2_delta=pred,costA=a["cost"],costB=b["cost"],error=err))
        if i<len(CASES):
            for side,z,p in [("A",v,a),("B",v.conjugate(),b)]:
                rows.append(dict(case=name,side=side,**p))
                for dt in (0.,.001,.01,.05,.10,.25,.5,1.):
                    offsets.append(dict(case=name,side=side,offset=dt,
                        p2=readmode(u,z,dt),first=readmode(u,z,dt,True),
                        opposite=readmode(u,z,-dt),ideal=p["p2"]))
    save("twinpower-data",rows)
    save("twinpower-checks",checks)
    save("twinpower-clock",offsets)


def grid():
    rows=[]
    u0,v0=CASES[0][1:]
    for name,u,v in CASES:
        for side,z in [("A",v),("B",complex(v).conjugate())]:
            a=properties(u,z)
            for cut,count in [(10,96),(20,96),(48,12),(48,24),(48,48),(48,96),(48,160),(80,160)]:
                nodes,q=roots_legendre(count)
                x=(1+nodes)*cut/2
                w=q*cut/2
                amps=shape(x,u,z)
                g=np.sqrt(x)*amps
                dt=.37
                xx=x[:,None]+x[None,:]
                K=shape(xx,u,z)*np.exp(1j*(.6+dt*xx))*np.sqrt(w[:,None]*w[None,:])
                sv=np.linalg.svd(K,compute_uv=False)
                wrong=np.linalg.svd(abs(K),compute_uv=False)[0]
                mode=np.sqrt(x/2)*np.exp(-x/2)*(2-x)
                p=abs(np.dot(w,g*mode))**2
                # Divide out the common square root and integrate the
                # remaining analytic factor in y=sqrt(x) on a separate grid.
                y=(1+nodes)*sqrt(cut)/2
                t=.63
                field=np.dot(q,2*y*y*shape(y*y,u,z)*np.exp(-1j*t*y*y))*sqrt(cut)/2/sqrt(2*pi)
                err=max(abs(sv[0]-a["m"]),abs(np.dot(w,abs(g)**2)-1),
                       abs(p-a["p2"]),abs(field-trace_amplitude(t,u,z)))
                if count==160:
                    assert err<1.e-7
                rows.append(dict(case=name,side=side,cut=cut,points=count,main=sv[0],
                           false_main=wrong,p2=p,clock=abs(field)**2,error=err))
    save("twinpower-grid",rows)
    rows=[]
    for x,t in zip(np.linspace(0,14,501),np.linspace(-3,3,501)):
        rows.append(dict(x=x,t=t,specA=x*abs(shape(x,u0,v0))**2,
                    specB=x*abs(shape(x,u0,v0.conjugate()))**2,
                    traceA=abs(trace_amplitude(t,u0,v0))**2,
                    traceB=abs(trace_amplitude(t,u0,v0.conjugate()))**2))
    save("twinpower-curves",rows)


def experiment():
    u,v=CASES[0][1:]
    hi,lo=readmode(u,v),readmode(u,v.conjugate())
    cut=(hi+lo)/2
    gap=cut-lo-.01
    n=ceil(log(100)/(2*gap**2))
    save("twinpower-test",[dict(high=hi,low=lo,midpoint=cut,bias=.01,n=n,
            cut=int(n*cut)+1,risk=exp(-2*n*gap**2),previous=exp(-2*(n-1)*gap**2))])
    rows=[]
    rng=np.random.default_rng(4126)
    for side,z in [("A",v),("B",v.conjugate())]:
        p,h,N=coefficients(u,z)
        prob=np.arange(1,4)*abs(h)**2/N
        flags=rng.choice([1,2,3],100000,p=prob)
        for k in [n,1000,10000,100000]:
            rows.append(dict(side=side,n=k,p2=np.mean(flags[:k]==2),
                       theory=prob[1],se=sqrt(prob[1]*(1-prob[1])/k)))
    save("twinpower-sampling",rows)


if __name__=="__main__":
    check()
    grid()
    experiment()
