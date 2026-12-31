"""48F. A phase message versus one coherently retained residue."""
from math import sqrt,cos,pi,sin
import numpy as np
from common import save


def packet(j):
    m=np.arange(-j,j+1)
    return m,np.cos(m*pi/(2*j+2))/sqrt(j+1)


def report(G,a,b,n):
    nu=1/(sqrt(1+n/2)+sqrt(n/2))**2
    h=np.exp(-nu/2*np.array([[0,a*a,b*b],[a*a,0,a*a+b*b],[b*b,a*a+b*b,0]]))
    return float((G*h).real.sum()/9)


def direct(p,q,j,w,n,delta,grid=96,control="correct"):
    # Explicit position array, q coherent labels. Grid covers each compact tooth plus guards.
    a=sqrt(2*pi*p/q)
    b=a+delta/a
    m,c=packet(j)
    z=np.linspace(-1,1,grid+1)
    f=np.zeros((len(m)+2,grid+1,q),complex)
    f[np.arange(len(m))+1,:,m%q]=c[:,None]*np.cos(pi*z[None,:]/2)
    f/=np.linalg.norm(f)
    x=np.arange(-j-1,j+2)[:,None]+w*z[None,:]
    phase=np.exp(1j*a*b*x)
    Z=np.exp(-2j*pi*p*np.arange(q)/q)
    g=np.roll(f,1,axis=0)
    if control!="idle":
        g=np.roll(g,(-1 if control=="reverse" else 1),axis=-1)
    v=f*phase[:,:,None]*(1 if control=="idle" else Z)
    states=np.array([l.ravel() for l in (f,g,v)])
    G=states.conj()@states.T
    if control=="dephase" and q>1:
        # A record of the original residue destroys the shifted cross terms only.
        G[0,1]=G[1,0]=G[2,1]=G[1,2]=0.
    assert abs(np.diag(G)-1).max()<1.e-12
    return report(G,a,b,n)


def overlap(p,q,j,w,n,delta):
    a=sqrt(2*pi*p/q)
    b=a+delta/a
    m,c=packet(j)
    c1=np.r_[0.,c[:-1]]
    u=c@c1
    y=(a*b*w)/pi
    shape=np.sinc(y)+.5*(np.sinc(y+1)+np.sinc(y-1))
    v=shape*(c*c)@np.cos(m*delta)
    z=shape*(c*c1)@np.cos(m*delta)
    return report(np.array([[1,u,v],[u,1,z],[v,z,1]]),a,b,n)


def certified(j,w,n,err):
    # Hold a fixed. Bound the excursion of each phase over a whole tooth.
    a=sqrt(pi)
    b=a+err/a
    h=cos(j*err+(pi+err)*w)
    u=cos(pi/(2*j+2))
    assert h>0
    return report(np.array([[1,u,h],[u,1,u*h],[h,u*h,1]]),a,b,n)


def witness(r,d):
    sep=min(2*abs(sin(pi*r*k)) for k in range(1,d+1))
    m=(d+1)**2
    welch=sqrt((m-d*d)/(d*d*(m-1)))
    return (welch*sep/(3*(4*d*sep+2)))**2


if __name__=="__main__":
    rows=[]
    for p,q in [(1,2),(1,3),(2,5),(1,1)]:
        for j,w,n in ([(j,.04,20) for j in (2,4,8,16,32,64,128)]
                     +[(8,w,20) for w in (.2,.1,.05,.025)]
                     +[(32,.01,n) for n in (0,5,50,500,5000)]):
            for delta in (0.,.01,-.01,pi*sqrt(2)/100):
                exact=overlap(p,q,j,w,n,delta)
                ans=direct(p,q,j,w,n,delta)
                assert abs(exact-ans)<1.e-6
                rows.append(dict(p=p,q=q,j=j,width=w,n=n,delta=delta,return_prob=ans,integral=exact))
    save("turnmemory-data",rows)
    control=[]
    for p,q in [(1,2),(1,3),(2,5),(1,1)]:
        for method in ("correct","dephase","reverse","idle"):
            probs=[direct(p,q,8,.04,20,0,g,method) for g in (32,64,128,256)]
            assert abs(probs[-1]-probs[-2])<1.e-6
            control.append(dict(p=p,q=q,method=method,r32=probs[0],r64=probs[1],
                                r128=probs[2],r256=probs[3]))
    save("turnmemory-control",control)
    gaps=[]
    for label,r in [('half',.5),('third',1/3),('two_fifths',.4),('detuned',.5+sqrt(2)/200)]:
        for d in range(1,8):
            bound=witness(r,d)
            gaps.append(dict(area=label,d=d,miss_floor=(0 if bound<1.e-25 else bound)))
    save("turnmemory-gap",gaps)
    lower=certified(8,.04,20,.01)
    assert lower>.9
    step=sqrt(pi)
    m,c=packet(8)
    Q2=pi*(c*c)@(m*m)+pi*.04**2*(1/3-2/pi**2)
    P2=(pi/(2*.04*step))**2
    save("turnmemory-test",[dict(lower=lower,ideal=overlap(1,2,8,.04,20,0.),
                                 excitation=(Q2+P2-1)/2,starts=72,cut=58)])
