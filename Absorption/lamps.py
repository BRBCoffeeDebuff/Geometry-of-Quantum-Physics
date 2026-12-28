"""30L. Local four-outcome dilation, independent cone cuts and trial designs."""
from math import pi,exp,sqrt
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom,beta
from common import save

CALIBRATIONS=((0.,1.),(.05,.45),(.25,.25),(.01,.8),(.1,.9),(.3,.85),(1.,1.),
              (.13,.61),(.92,.44),(.4,.4),(0.,0.))
TOL=1.e-9
SEED=3001201
I=np.eye(2)
VAC=np.array([1.,0.,0.,0.])
BOTH=np.array([0.,0.,0.,1.])


def photon(p=.5,phase=0.):
    # Mode order A,B. First-path amplitude is real.
    return np.array([0.,np.exp(1j*phase)*sqrt(1-p),sqrt(p),0.])


def projector(v):
    return np.outer(v,v.conj())


def local(E):
    # Physical model with a two-state readout flag. The incoming flag is 0.
    eig,V=np.linalg.eigh(E)
    assert min(eig)>-TOL and max(eig)<1+TOL
    S=(V*np.sqrt(np.clip(eig,0.,1.)))@V.conj().T
    C=(V*np.sqrt(np.clip(1-eig,0.,1.)))@V.conj().T
    U=np.block([[C,-S],[S,C]])
    assert np.max(abs(U.conj().T@U-np.eye(len(U))))<TOL
    return U[:,:len(E)]


def run(psi,E,F,aux=None):
    # Form the full signal and resource state, then rearrange to site tensor factors.
    dim=len(E)
    if aux is None:
        X=psi.reshape(2,2)
    else:
        X=np.kron(psi,aux).reshape(2,2,2,2).transpose(0,2,1,3).reshape(dim,dim)
    out=local(E)@X@local(F).T
    counts=(abs(out.reshape(2,dim,2,dim))**2).sum(axis=(1,3))
    assert abs(counts.sum()-1)<TOL
    return counts.ravel()  # 00,01,10,11


def margins(q):
    return q[2]+q[3],q[1]+q[3]


def tilted(d,h,sign=1.):
    c=sign*sqrt(max(0.,min(d*h,(1-d)*(1-h))))
    return np.array([[d,c],[c,h]])


def shared(d,h):
    # A classical switch shared by both detectors.
    complement=d+h>1
    a,b=(1-d,1-h) if complement else (d,h)
    mass=a+b
    P=projector(np.sqrt(np.array([a,b])/mass)) if mass else np.zeros((2,2))
    return [(mass,I-P if complement else P),(1-mass,I if complement else I*0)]


def mixture(psi,d,h):
    return sum(w*run(psi,E,E) for w,E in shared(d,h))


def limits(d,h):
    s=d+h
    c=min(d*h,(1-d)*(1-h))
    t=max(0.,s-1)
    a,b=(1-d,1-h) if t else (d,h)
    return d*h-c,d*h+c,t,t+(2*a*b/(a+b) if a+b else 0.)


def cone(d,h,sign):
    # Optimize C over four PSD matrices without assuming symmetric C or separability.
    # A real objective and diagonal marginals let us average with complex conjugation.
    A,B=np.diag([h,d]),np.diag([d,h])
    offsets=[I*0,A,B,I-A-B]
    orientations=[1,-1,-1,1]
    rows=[]
    rhs=[]
    def add(Q,sg,v):
        i,j=v
        rows.append(-sg*np.array([i*i,j*j,2*i*j]))
        rhs.append(v@Q@v)
    for Q,sg in zip(offsets,orientations):
        for t in np.arange(8)*pi/8:
            add(Q,sg,np.array([np.cos(t),np.sin(t)]))
    obj=sign*np.array([.5,.5,1.])
    for step in range(128):
        ans=linprog(-obj,A_ub=rows,b_ub=rhs,bounds=[(0.,1.),(0.,1.),(-1.,1.)],
                    method="highs",options={"primal_feasibility_tolerance":1.e-10,
                                            "dual_feasibility_tolerance":1.e-10})
        assert ans.success
        x,y,z=ans.x
        C=np.array([[x,z],[z,y]])
        violation=0.
        for Q,sg in zip(offsets,orientations):
            lam,V=np.linalg.eigh(Q+sg*C)
            violation=max(violation,-lam[0])
            if lam[0]<-1.e-10:
                add(Q,sg,V[:,0])
        if violation<2.e-10:
            return -sign*ans.fun,step,violation
    raise ArithmeticError("cut refinement stalled")


def bounds():
    rows=[]
    for i,(d,h) in enumerate(CALIBRATIONS):
        low,high,lower,upper=limits(d,h)
        E=tilted(d,h)
        lo,s0,r0=cone(d,h,-1)
        hi,s1,r1=cone(d,h,1)
        assert max(abs(lower-lo),abs(upper-hi))<1.e-6
        responses=[run(photon(.5,t),E,E)[-1] for t in (pi,0.)]
        responses.extend(mixture(photon(.5,t),d,h)[-1] for t in (pi,0.))
        err=max(abs(np.array(responses)-[low,high,lower,upper]))
        assert err<TOL
        for state,hits in ((VAC,d),(BOTH,h)):
            assert max(abs(np.array(margins(mixture(state,d,h)))-hits))<TOL
        rows.append(dict(d=d,h=h,held=int(7<=i<=9),ind_min=low,ind_max=high,shared_min=lower,
                         shared_max=upper,cut_min=lo,cut_max=hi,steps=max(s0,s1),
                         negative_eigenvalue=max(r0,r1),dilation_error=err))
    save("lamps-data",rows)


def records():
    rows=[]
    E=projector(photon())
    d,h=.05,.45
    T=tilted(d,h)
    H=np.diag([d,h])
    def add(name,p,phi,probe,q):
        a,b=margins(q)
        rows.append(dict(apparatus=name,p=p,phase_pi=phi,probe=probe,neither=q[0],
                         B_only=q[1],A_only=q[2],both=q[3],A=a,B=b))
    for p in (.5,.23,1.,0.):
        for phi in np.arange(33)/16:
            psi=photon(p,pi*phi)
            for name,q in (("diagonal",run(psi,H,H)),("independent",run(psi,T,T)),
                           ("switch",mixture(psi,d,h)),
                           ("auxiliary",run(psi,E,E,photon())),
                           ("dephased",sum(run(psi,E,E,photon(r)) for r in (0.,1.))/2)):
                expected=[.25,.25] if name in ("auxiliary","dephased") else [
                    d+(h-d)*p,h+(d-h)*p]
                assert max(abs(np.array(margins(q))-expected))<TOL
                if name=="auxiliary":
                    assert abs(q[-1]-(1+2*sqrt(p*(1-p))*np.cos(pi*phi))/8)<TOL
                if name=="dephased":
                    assert abs(q[-1]-.125)<TOL
                add(name,p,phi,"signal",q)
    for tag,state in (("vacuum",VAC),("two",BOTH)):
        add("auxiliary","",0.,tag,run(state,E,E,photon()))
        add("switch","",0.,tag,mixture(state,d,h))
    # Deliberately broken remote setting changes A's response.
    for remote in (0,1):
        add("communication",.5,remote,"broken",run(photon(.5,pi*remote),remote*I,H))
    assert abs(rows[-1]["A"]-rows[-2]["A"])>.99
    save("lamps-records",rows)

def counters():
    # Classical loss and dark flags applied to a split Fock mixture. Each detector
    # has a single gate and is independently recovered on each launch.
    rows=[]
    for source in ((0.,1.,0.),(.03,.96,.01)):
        for width in (2.,10.,30.):
            for live in (1.,.97):
                p=.7
                d=1-exp(-1.e-6*width)
                eta=.8*(1-exp(-width/3))
                q=np.zeros(4)
                for n,mass in enumerate(source):
                    for occupied in range(n+1):
                        r=binom.pmf(occupied,n,p)
                        a,b=[live*(1-(1-d)*(1-eta)**i) for i in (occupied,n-occupied)]
                        q+=mass*r*np.kron([1-a,a],[1-b,b])
                def G(z):
                    return sum(c*z**i for i,c in enumerate(source))
                absentA=(1-d)*G(1-p*eta)
                absentB=(1-d)*G(1-(1-p)*eta)
                neither=(1-d)**2*G(1-eta)
                hits=live**2*(1-absentA-absentB+neither)
                assert abs(hits-q[-1])<TOL and abs(q.sum()-1)<TOL
                rows.append(dict(p=p,P0=source[0],P1=source[1],P2=source[2],
                                 width_ns=width,live=live,dark=d,efficiency=eta,
                                 neither=q[0],B_only=q[1],A_only=q[2],both=q[3],
                                 error=abs(hits-q[3])))
    save("lamps-counter",rows)


def calibration(value,cap):
    N=65536
    lo,hi=0,N
    while hi-lo>1:
        k=(lo+hi)//2
        if beta.ppf(.9995,k+1,N-k)+.001<cap:
            lo=k
        else:
            hi=k
    return lo,binom.sf(lo,N,value+.001)


def tests():
    v,mv=calibration(.05,.06)
    f,mf=calibration(.45,.47)
    N,k=8192,600
    p,q=2*.06*.47+.003,.09-.003
    size=.002+binom.sf(k-1,N,p)
    power=binom.sf(k-1,N,q)-2*(mv+mf)
    assert size<.005 and power>.95
    rng=np.random.default_rng(SEED)
    rows=[]
    for name,mean in (("null",p),("shared",q)):
        hit=np.mean(rng.binomial(N,mean,50000)>=k)
        rows.append(dict(test="independent",case=name,N=N,cutoff=k,adverse=mean,
                         calibration_N=65536,max_vac=v,max_one=f,size=size,power=power,
                         replications=50000,illustrative_test_hit=hit))
    N,k=16384,512
    p,q=.003,.25/4-.003
    size=exp(-(k-N*p)**2/(2*N))
    power=1-exp(-(N*q-k+1)**2/(2*N))
    assert size<.005 and power>.95
    for name,mean in (("null",p),("auxiliary",q)):
        hit=np.mean(2*rng.binomial(N,(1+mean)/2,50000)-N>=k)
        rows.append(dict(test="separable",case=name,N=N,cutoff=k,adverse=mean,
                         calibration_N="",max_vac="",max_one="",size=size,power=power,
                         replications=50000,illustrative_test_hit=hit))
    save("lamps-cost",rows)


if __name__=="__main__":
    bounds()
    records()
    counters()
    tests()
