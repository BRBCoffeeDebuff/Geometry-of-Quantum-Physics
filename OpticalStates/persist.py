"""40K. Uniform free waits, sharp continuous limit and a pulse gate control."""
from math import pi,sqrt
import numpy as np
from scipy.special import roots_legendre
from scipy.stats import binom
from tower import shift,score
from common import save

target=score(shift(.5,42),2)
L=10.
omega=1.


def quad(m):
    x,w=roots_legendre(m)
    return x/2,w/2


def uniform_average(gap,S):
    # Center the time interval. The discarded phase is a unitary conjugation
    # times an overall phase, invisible to all the cycle contrasts.
    return np.sinc(S*gap/(2*pi))


def band(S,width,m):
    x,w=quad(m)
    y=np.sqrt(w)
    R=np.outer(y,y)*uniform_average(width*np.subtract.outer(x,x),S)
    return score(R,2),np.linalg.eigvalsh(R)[-1]


def gram(S,width,m):
    # Synthesize time-shifted functions and compute the four-cycle from
    # their Gram matrix. Time nodes, no frequency nodes in this method.
    t,w=quad(m)
    H=np.subtract.outer(t,t)
    J=np.sin(H*width*S/2)
    a=H*width*S/2
    G=np.outer(np.sqrt(w),np.sqrt(w))*np.divide(J,a,out=np.ones_like(J),where=a!=0)
    return np.sum(np.linalg.eigvalsh(G)**4)


def pulses():
    rows=[]
    grid=[]
    for S in [10.,25.,50.,75.,100.,150.,200.,400.,800.]:
        b=2*pi/L
        ref,op=band(S,b,300)
        for m in [8,24,64,128,240]:
            f,v=band(S,b,m)
            # An independent quadrature order for the dual interval.
            t=gram(S,b,m+4)
            if m==240:
                assert max(abs(t-ref),abs(f-ref))<1.e-8
            grid.append(dict(S=S,m=m,freq=f,time=t,reference=ref,error=max(abs(t-ref),abs(f-ref))))
        cap=min(1,L/S)**3
        assert ref<=cap+1.e-13
        narrow=band(S,.002,40)[0]
        mix=.4
        drift=uniform_average(.02,S)**4
        rows.append(dict(S=S,bound=cap,peak=op,F=ref,scaled=ref*(S/L)**3,
                         band=target*ref,narrow=target*narrow,matched=target,
                         drift=target*drift,mixed=target*(mix**4+(1-mix)**4*ref),
                         shared=target))
    save("persist-grid",grid)
    save("persist-data",rows)


def comb(m,S,k):
    # Code vectors have different phases in the m disjoint frequency bands.
    # Each is flat in energy density. Relative roots of unity ensure trace zero.
    x,p=quad(k)
    width=2*pi/(L*m)
    E=(np.arange(m)[:,None]*omega+width*x[None,:]).ravel()
    f=np.tile(np.sqrt(p/m),m)
    g=np.repeat(np.exp(2j*pi*np.arange(m)/m),k)*f
    assert abs(np.vdot(f,g))<1.e-13
    A=np.outer(g,f)
    B=A*uniform_average(np.subtract.outer(E,E)-omega,S)
    return score(B,2)


def sharp():
    rows=[]
    for m in [3,5,9,16]:
        for q in [1,4,12,30]:
            S=q*L*m
            a=comb(m,S,28)
            b=comb(m,S,56)
            c=comb(m,S,76)
            cap=(L/S)**3
            assert c<=cap+1.e-12
            assert abs(c-b)<1.e-8
            diag=(m-2)/m**4*band(S,2*pi/(L*m),128)[0]
            rows.append(dict(bands=m,q=q,S=S,bound=cap,coarse=a,fine=b,W=c,
                             refine=abs(c-b),resonant=diag,ratio=c/cap,limit=1-2/m))
    save("persist-comb",rows)


def independent():
    # Direct preparation, exponentiation of diagonal phase factors, then
    # a cycle, without a spectral filter formula. Nonidentical input shapes.
    rows=[]
    S=100.
    for m in [3,6]:
        k=32
        x,w=quad(k)
        width=2*pi/(L*m)
        E=(omega*np.arange(m)[:,None]+width*x[None,:]).ravel()
        f=np.tile(np.sqrt(w/m),m)
        for beta in [0.,.8]:
            g=f*np.sqrt(np.tile(1+2*beta*x,m))*np.repeat(np.exp(2j*pi*np.arange(m)/m),k)
            assert abs(np.vdot(f,g))<1.e-12 and abs(np.vdot(g,g)-1)<1.e-12
            A=np.outer(g,f)
            expected=score(A*uniform_average(np.subtract.outer(E,E)-omega,S),2)
            for j in [24,96,256,512]:
                y,p=quad(j)
                u=S*(y+.5)
                free=np.exp(-1j*E[:,None]*u[None,:])
                left=free*g[:,None]*np.exp(1j*u)*p
                right=free*f[:,None]
                B=left@right.conj().T
                real=score(B,2)
                cap=(L/S)**3*(1+beta)**1.5
                rows.append(dict(m=m,beta=beta,nodes=j,expected=expected,direct=real,
                                 error=abs(expected-real),bound=cap))
                if j==512:
                    assert abs(expected-real)<1.e-8 and real<=cap
    save("persist-direct",rows)


def gates():
    # A discrete translation model on separated unit time bins.
    # Input isometry lifts the 40I output to a common time envelope.
    rows=[]
    S=100
    L0=10
    M=S+L0+100
    for e in [0.,.0002,.002,.02,.10,.3,.9]:
        v=np.zeros(M)
        v[:L0]=sqrt((1-e)/L0)
        v[L0:L0+100]=sqrt(e/100)
        C=np.array([np.roll(v,j) for j in range(S)])
        R=C.T@C/S
        peak=np.linalg.eigvalsh(R)[-1]
        cap=(sqrt(.1*(1-e))+sqrt(.9*e))**2
        assert peak<=cap+1.e-13
        rows.append(dict(leak=e,S=S,peak=peak,cap=cap,W=target*score(R,2),
                         ceiling=cap**3))
    save("persist-gate",rows)


def recurrence():
    # A finite discretization retains a nonzero pedestal even at long times.
    rows=[]
    for m in [8,16,32]:
        E=2*pi*np.arange(m)/(L*m)
        for cycles in [.25,.5,1,2,8]:
            S=L*m*cycles
            R=uniform_average(np.subtract.outer(E,E),S)/m
            F=score(R,2)
            v=np.exp(-1j*E*S).mean()
            ref=band(S,2*pi/L,540)[0]
            if cycles>=1:
                assert abs(F-1/m**3)<1.e-14 and abs(abs(v)-1)<1.e-12
            rows.append(dict(m=m,cycles=cycles,S=S,return_prob=abs(v)**2,
                             discrete=F,continuous=ref))
    save("persist-recurrence",rows)


def decision():
    n=600000
    bias=.0005
    alt=.5+.0107606543308/2-bias
    rows=[]
    for label,cap in [("density",.1),("gate",(sqrt(.1*.998)+sqrt(.9*.002))**2),
                      ("tail",(sqrt(.1*.98)+sqrt(.9*.02))**2)]:
        p=.5+cap**3/2+bias
        cut=int(binom.isf(.01,n,p))+1
        rows.append(dict(label=label,n=n,bias=bias,cap=cap,contrast=cap**3,
                         cut=cut,size=binom.sf(cut-1,n,p),miss=binom.cdf(cut-1,n,alt)))
    save("persist-test",rows)
    n=20000
    p=.002-.0002
    cut=int(binom.ppf(.01,n,p))-1
    save("persist-cal",[dict(n=n,bias=.0002,cut=cut,size=binom.cdf(cut,n,p),
                            miss=binom.sf(cut,n,.0004))])


if __name__=="__main__":
    pulses()
    sharp()
    independent()
    gates()
    recurrence()
    decision()
