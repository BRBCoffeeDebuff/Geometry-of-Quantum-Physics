"""Aggregate blanks and a bounded action statistic versus resolved output laws."""
from math import ceil, exp, expm1, log, sqrt
import numpy as np
from scipy.stats import poisson
from common import save


def marks(p,case):
    # Half-units on the two recipient meters. Rates per unit input.
    if case=='shared':
        return [(2,0,p-.1),(0,2,.9-p),(1,1,.2)]
    if case=='second twice':
        return [(2,0,p),(0,4,1-p)]
    if case=='conditional twice':
        return [(2,0,p),(0,2 if abs(p-.7)<1e-10 else 4,1-p)]
    return [(2,0,p),(0,2,1-p)]


def actual(r,t,n):
    # Independent streams, summed by shifting a joint mass array.
    a=np.ones((1,1))
    for i,j,w in r:
        x,y=a.shape
        b=np.zeros((x+i*n,y+j*n))
        for k,mass in enumerate(poisson.pmf(np.arange(n+1),w*t)):
            b[i*k:i*k+x,j*k:j*k+y]+=mass*a
        a=b
    return a


def stats(a):
    i,j=np.indices(a.shape)/2
    u=np.exp2(-(i+j))
    return dict(blank=a[0,0],b1=a[0].sum(),b2=a[:,0].sum(),
                both=a[1:,1:].sum(),one_total=a[i+j==1].sum(),
                first_unit=a[2,0],second_unit=a[0,2],split_unit=a[1,1],
                above_unit=a[i+j>1].sum(),mean1=(a*i).sum(),mean2=(a*j).sum(),
                F1=(a*u).sum(),F2=(a*u*u).sum())


def exact(r,t):
    def av(f):
        return exp(t*sum(w*(f(i/2,j/2)-1) for i,j,w in r))
    b1=av(lambda i,j:i==0)
    b2=av(lambda i,j:j==0)
    return dict(blank=exp(-t),b1=b1,b2=b2,both=1-b1-b2+exp(-t),
                F1=av(lambda i,j:2**(-i-j)),F2=av(lambda i,j:4**(-i-j)))


def finite(t,p,M,f,tol=.2,err=0.):
    # Use intervals on observed blanks and transforms, including near misses.
    def root(k,sgn):
        return exp(log(min(1.,f[k]+sgn*err))/M)
    a=1-root('blank',1)
    au=1-root('blank',-1)
    A=sum(1-root(k,-1) for k in ('b1','b2'))
    H=max(0,M*(A-a))
    D=max(0,M*(root('F2',1)-root('F1',-1)+au/4))
    # General marginal bound plus a sharper binary-only match.
    b=exp(-t/M)
    h=(1-b-b*t/M)*M
    L=h+M*max(0,b-root('blank',-1))
    direct=L
    for prop,k,other in [(p,'b1','b2'),(1-p,'b2','b1')]:
        r=b*t*prop/M
        L+=M*max(0,r-(1-root(k,1)))
        direct+=M*max(0,r-root(other,-1)+root('blank',1))
    L+=2*H
    c=(1-2**(-tol))/2
    size=min(sqrt(M*au*D)/c,(1+(M-1)*au)*D/c**2)
    return dict(interval=err,M=M,excess=H,spread=D,general_miss=L,
                binary_miss=direct,amount_miss=size,
                certificate=min(1.,min(L,direct)+size))


def binary():
    rows,grid,ref,bounds=[],[],[],[]
    for p in [.7,.5]:
        for t in [.25,1.,3.]:
            for case in ['ideal','shared','second twice','conditional twice']:
                r=marks(p,case)
                f=exact(r,t)
                for n in [4,8,16,24,40]:
                    a=actual(r,t,n)
                    s=stats(a)
                    err=max(abs(s[k]-v) for k,v in f.items())
                    ref.append(dict(p=p,t=t,case=case,cut=n,error=err,
                                    omitted=abs(1-a.sum())))
                assert err<1e-9
                H=log(f['blank']/f['b1']/f['b2'])
                D=log(f['F2']/f['F1'])+t/4
                assert abs(H-sum(t*w for i,j,w in r if i*j>0))<1e-9
                assert abs(D-t*sum(w*(2**(-(i+j)/2)-.5)**2 for i,j,w in r))<1e-9
                rows.append(dict(p=p,t=t,case=case,**s,excess=H,spread=D))
                for M in [1,4,16,64,256,1024,4096]:
                    bound=finite(t,p,M,f)
                    grid.append(dict(p=p,t=t,case=case,**bound))
                    # Check the root formulas against the resolved cell vector.
                    cell=stats(actual(r,t/M,40))
                    square=M*(cell["F2"]-cell["F1"]+(1-cell["blank"])/4)
                    assert abs(bound["spread"]-square)<1e-9
                    assert abs(bound["excess"]-M*cell["both"])<1e-9
                    if t==1 and p==.7 and case=='ideal':
                        for eps in [0.,1e-7,1e-6,1e-5,1e-4,.001,.002]:
                            bounds.append(finite(t,p,M,f,err=eps))
    save('joint-data',rows)
    save('joint-grid',grid)
    save('joint-refine',ref)
    save('joint-bias',bounds)
    x,y=exp(-.3),exp(-.4)
    save('joint-test',[dict(ideal=x,shared=y,cut=(x+y)/2,bias=.002,risk=.01,
                            launches=ceil(log(100)/(2*((x-y)/2-.002)**2)))])


def shapes():
    k=np.arange(1,7)
    a=k*.6**(2*(k-1))
    rows=[]
    for name,q in [('disk',a/a.sum()),('flat',np.ones(6)/6),
                   ('missing',np.array([.2]*5+[0]))]:
        for t in [.5,.625,.75,.875,1.,1.25,1.5,2.]:
            for n in [1,6,24,192,1536]:
                theta=np.arange(n)*2*np.pi/n
                w=q[-1]
                # Jump probabilities for a doubled step on meter 6.
                for mode,v in [('correct',theta*0),
                               ('sixth twice',theta*0+1),
                               ('phase',np.sin(6*theta)**2),
                               ('dyadic',theta*0+np.sin(np.pi*np.log2(t))**2)]:
                    x=w*v
                    F1=np.exp(-t*(.5+.25*x))
                    F2=np.exp(-t*(.75+.1875*x))
                    W=np.mean(F2-exp(-t/4)*F1)
                    D=t*w*np.mean(v)/16
                    assert abs(np.mean(np.log(F2/F1))+t/4-D)<1e-9
                    rows.append(dict(profile=name,share6=w,t=t,origins=n,
                                     defect=mode,score=float(W),spread=D))
    save('joint-shape',rows)


if __name__=='__main__':
    binary()
    shapes()
