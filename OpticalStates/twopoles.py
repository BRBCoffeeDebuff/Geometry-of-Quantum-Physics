"""42E. Two separately held modes, a bounded aperture and a signed pulse train."""
import numpy as np
from math import sqrt,pi,exp,atan
from scipy.integrate import solve_ivp
from spread import decision,lower,DARK,gl,profiles,moments,shapes,response,bilinear
from common import save


def guarantee(D,W):
    # A uniform aperture of area 4*T*R. One per arm.
    T,R=6*D,8*W
    b=.5/D
    time=1/9+exp(-2*b*(T-3*D))
    freq=1/16+2/pi*atan(2*b/R)
    return .5*(2*pi/(4*T*R))**2*max(0.,1-2*(time+freq))


def operator(name,D,W,n):
    # Analytic integration over receiver settings in the spectral kernel.
    x,w=gl(n)
    B=shapes(name,2.,x)[0]
    x=2*x
    V=(w*2)[:,None]*B
    b=.5/D
    T=6*D
    R=8*W
    J=np.log(x+R+1j*b)-np.log(x-R+1j*b)
    d=x[None,:]-x[:,None]
    S=(J[None,:]-J[:,None].conj())/(-d-2j*b)
    return V.T@((b/(2*pi*R))*np.sinc(T*d/pi)*S)@V


def scanner(name,D,W,nt,na,n):
    # Direct average of measured effects, separate from the closed kernel.
    K=profiles(name)
    a,w=gl(na)
    t,v=gl(nt)
    O=np.zeros_like(K,dtype=complex)
    q=0.
    for j in range(16):
        x=W*(j-8+(a+1)/2)
        z=response(name,2.,.5/D,t*6*D,x,n)
        Z=z.reshape(-1,len(K))
        O+=Z.conj().T@((v[:,None]*w).reshape(-1,1)*Z)/64
        q+=v@abs(bilinear(z,K,z))**2@w/64
    return O,q


def detector(L,R,joint):
    # L and R are marginal signal clicks before independent dark events.
    d=DARK
    both=d*d+d*(1-d)*(L+R)+(1-d)**2*joint
    a=d+(1-d)*L
    b=d+(1-d)*R
    return 1-a-b+both,a-both,b-both,both


def apertures():
    conv=[]
    cases=[]
    counts=[]
    for name in ["cos","phase","opposite","node"]:
        k=profiles(name)
        d,w=moments(name)
        D,W=max(d,1.),max(w,1.)
        E=operator(name,D,W,384)
        for nt,na,n in [(16,40,160),(64,40,160),(144,10,224),(144,40,224),(180,64,320)]:
            V,q=scanner(name,D,W,nt,na,n)
            err=np.linalg.norm(E-V)
            conv.append(dict(case=name,nt=nt,na=na,n=n,same=q,error=err))
        assert err<1.e-7 and abs(q-conv[-2]["same"])<1.e-7
        mean=np.trace(E@k@k.conj().T).real
        both=.5*np.trace(k.conj().T@E@k@E.T).real
        assert both>=guarantee(D,W) and abs(both-.5*np.trace(k.conj().T@V@k@V.T).real)<1.e-7
        cases.append(dict(case=name,D=D,W=W,marginal=mean,split=both,
                        floor=guarantee(D,W),same_stop_and_pitch=q/2))
        for side in ["A","B"]:
            # A is one excitation with the same normalized marginal. B is
            # vacuum half the time and the input pair the other half.
            u,v=.70,.60
            p20=.125*q if side=="B" else 0.
            sig=.5*both*u*v if side=="B" else 0.
            p=detector(.5*u*mean-u*u*p20,.5*v*mean-v*v*p20,sig)
            assert min(p)>=0. and abs(sum(p)-1)<1.e-12
            score=p[3]-DARK*(p[1]+p[2]+2*p[3])+DARK**2
            assert abs(score-(1-DARK)**2*sig)<1.e-10
            counts.append(dict(case=name,side=side,p00=p[0],p10=p[1],p01=p[2],p11=p[3],score=score))
    save("twopoles-data",cases)
    save("twopoles-grid",conv)
    save("twopoles-clicks",counts)
    rows=[]
    for l in np.geomspace(.5,100.,141):
        rows.append(dict(L=l,one=lower(1,l),two=guarantee(1,l),broad=1-2/36))
    save("twopoles-width",rows)
    # Two direct counters, no further splitter, so score gain is twice 42C.
    p=guarantee(1.,1.)
    row=decision(2*p,.00001)
    row["pair"]=p
    save("twopoles-test",[row])
    rng=np.random.default_rng(4204)
    sims=[]
    for c in counts[:2]:
        repeats=5000
        n=row["n"]
        outcomes=rng.multinomial(n,[c[k] for k in ["p00","p10","p01","p11"]],size=repeats)
        y=outcomes@np.array([DARK**2,-DARK*(1-DARK),-DARK*(1-DARK),(1-DARK)**2])/n
        sims.append(dict(case=c["case"],side=c["side"],n=n,repeats=repeats,mean=np.mean(y),
                      expected=c["score"],sd=np.std(y),high=np.mean(y>=row["mid"])))
    save("twopoles-sampling",sims)


def signs(n):
    return np.array([1-2*((k & (k>>1)).bit_count()%2) for k in range(n)])


def impulse(t):
    return np.sinc(2*t-.5)+np.sinc(2*t+.5)


def line(s,y,p,c,n):
    m=len(s)
    x,w=gl(n)
    x=2*pi*x
    k=np.arange(m)
    v=(np.exp(1j*x[:,None]*k)@s)*np.cos(x/4)/sqrt(2*pi)
    A=np.exp(-1j*y[:,None]*x)*(2*pi*w*v)
    return 1j*sqrt(c/(pi*m))*A@(1/(x[:,None]-p[None,:]+1j*c))


def direct(s,t,a,c,tol):
    m=len(s)
    k=np.arange(m)
    def rhs(y,B):
        return -(c+1j*a)*B+sqrt(2*c/m)*(s@impulse(y-k))
    return solve_ivp(rhs,(-25/c,t),[0j],method="DOP853",rtol=tol,atol=tol*.02).y[0,-1]


def trains():
    rows=[]
    conv=[]
    for n in (4,8,16,32,64,128):
        for label,s in [("same",np.ones(n)),("signed",signs(n))]:
            c=2/n
            # Check the moments directly on the compact frequency band.
            x,w=gl(max(128,5*n))
            x=2*pi*x
            j=np.arange(n)-(n-1)/2
            freq=np.exp(1j*x[:,None]*j)
            H=np.cos(x/4)/sqrt(2*pi)
            v=H*(freq@s)
            dv=H*(freq@(s*1j*j))-.25*np.sin(x/4)/sqrt(2*pi)*(freq@s)
            norm=(2*pi/n)*(w@abs(v)**2)
            width=sqrt(2*pi/n**3*(w@abs(dv)**2))
            analytic=sqrt(((n*n-1)/12+1/16)/n**2)
            assert max(abs(norm-1),abs(width-analytic))<1.e-8
            # Real-time integration here avoids a very narrow spectral pole.
            center=abs(direct(s,n-1,0.,c,1.e-10))**2
            for k in (1,2):
                y=np.linspace(-1,n+1,k*(n+2)+1)
                p=np.linspace(-2*pi,2*pi,48*k+1)
                best=-1.
                for b in (.25,.5,1.,2.):
                    r=line(s,y,p,b,max(384,5*n))
                    i,l=np.unravel_index(abs(r).argmax(),r.shape)
                    if abs(r[i,l])**2>best:
                        best=abs(r[i,l])**2
                        t0,a0,b0=y[i],p[l],b
                rows.append(dict(n=n,case=label,grid=k,unit=norm,rms_time=width,
                       rms_frequency=sqrt(2*pi*n*(w@(x*x*abs(v)**2))),cap=2*pi*n,
                       narrow=center,best=best,scaled=best*n,split=.5*best**2,y=t0,pitch=a0,decay=b0))
            ode=direct(s,t0,a0,b0,1.e-10)
            for N in (64,max(384,5*n),max(768,10*n)):
                z=line(s,np.array([t0]),np.array([a0]),b0,N)[0,0]
                conv.append(dict(n=n,case=label,nodes=N,error=abs(z-ode)))
            assert abs(z-ode)<1.e-7
    save("twopoles-signs",rows)
    save("twopoles-ode",conv)


if __name__=="__main__":
    apertures()
    trains()
