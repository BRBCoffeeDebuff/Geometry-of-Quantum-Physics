"""Private transverse probes, hidden quantum baths and identical bit channels."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from scipy.stats import binom
from scipy.linalg import expm
rng=np.random.default_rng(621238)
P=np.exp(1j*np.arange(4)*np.pi/2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.]);B=(np.eye(2)-Z)/2
TC=4*np.pi/17
def margin(t):
    shift=np.pi-np.sqrt(np.pi**2-4*t*t)
    return np.cos(t)**2*np.sin(max(0.,t/2-shift))
def shots(M):
    if M<=.003:return 0,0
    n=int(np.ceil(2*np.log(1000)/(M-.003)**2))
    l,h=-1,n//2
    while h-l>1:
        k=(l+h)//2
        if binom.cdf(k,2*k+1,(1+M-.003)/2)<=.001:h=k
        else:l=k
    return n,2*h+1
def unitary(omega,t,p,v,phase,k=0):
    # Actual laboratory drive. Each trial samples a fixed phase from four values.
    def H(s):
        h=v*phase*np.exp(-1j*(omega+2*p*v)*s)
        return omega*B+h.real*X+h.imag*Y
    if k:
        U=np.eye(2,dtype=complex)
        for j in range(k):U=expm(-1j*t/k*H(t*(j+.5)/k))@U
        return U
    sol=solve_ivp(lambda s,y:(-1j*H(s)@y.reshape(2,2)).ravel(),[0,t],
                  np.eye(2,dtype=complex).ravel(),atol=1.e-14,rtol=1.e-12,method='DOP853')
    assert sol.success
    return sol.y[:,-1].reshape(2,2)
def twirled(omega,t,p,v,k=0):
    us=[unitary(omega,t,p,v,f,k) for f in P]
    start=np.eye(2).ravel()/np.sqrt(2)
    bell=[np.kron(u,np.eye(2))@start for u in us]
    choi=sum(np.outer(x,x.conj()) for x in bell)/4
    S=sum(np.kron(u,u.conj()) for u in us)/4
    return choi,S
def seen(U):
    top,bottom=np.split(U,2)
    w=[]
    for f in P:
        y=np.array([1.,f])/np.sqrt(2)
        w.append(2*np.vdot(top@y,bottom@y))
    return np.mean(np.conj(P)*np.array(w))
def herm(n):
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    A=A+A.conj().T
    return A/np.linalg.norm(A,2)
def term(n):
    V=np.kron(X,herm(n))+np.kron(Y,herm(n))
    return V/np.linalg.norm(V,2)
tests=[];series=[];checks=[];pairs=[]
for j in range(32):
    n=2+j%4
    omega=.25+(j%2)
    F=herm(n)
    U0=np.kron(np.eye(2),np.eye(n)[:,0,None]).astype(complex)
    A,V=term(n),term(n)
    def H(s):
        a=.5+.5*np.sin(s*12.)
        return np.kron(np.eye(2),F*6)+omega*np.kron(B,np.eye(n))+a*A+(1-a)*V
    sol=solve_ivp(lambda s,w:(-1j*H(s)@w.reshape(2*n,2)).ravel(),[0,np.pi/4],U0.ravel(),
                  dense_output=True,atol=1.e-14,rtol=1.e-12,method='DOP853')
    assert sol.success
    for t in np.r_[np.linspace(.01,np.pi/4,51),.5,TC]:
        U=sol.sol(t).reshape(2*n,2)
        u,v=U[:n,0],U[n:,1]
        dU=-1j*H(t)@U
        c=np.vdot(u,v)
        dc=np.vdot(dU[:n,0],v)+np.vdot(u,dU[n:,1])+1j*omega*c
        avg=seen(U)
        rot=np.exp(.75j*t)*avg
        sign=rot.imag*(1 if omega<.75 else -1)
        a=abs(c)
        speed=4*a*(1-a)-abs(dc)**2
        assert min(speed,a-np.cos(t)**2,sign-margin(t) if t<TC else 1)>-1.e-8
        assert abs(avg-c)<1.e-8
        tests.append(dict(case=j,omega=omega,t=t,abs_c=a,score=sign,speed_slack=speed,
                          preparation_error=abs(avg-c)))
for t in [.125,.3,2*np.pi/17,.5,TC,np.pi/4]:
    # Run paired drives along the two limiting rays, slowing down once they overlap.
    beta=min(t/4,np.pi/2-np.sqrt((np.pi/2)**2-t**2))
    L=np.sqrt(beta*(np.pi-beta))
    v=L/t
    p=(np.pi/2-beta)/L
    assert v<=1.+1.e-10
    C1,S1=twirled(.25,t,-p,v)
    C2,S2=twirled(1.25,t,p,v)
    distance=np.linalg.norm(C1-C2,ord='nuc')/2
    delta=np.linalg.norm(S1-S2)
    witness=(p*p/(1+p*p))*np.sin(t/2-2*beta)
    assert abs(distance-abs(witness))<1.e-8
    assert (delta<1.e-8)==(t>=TC-1.e-12)
    # Disclosing the phase lets the one-input adversary adapt, separately per probe.
    responses=[]
    for s,freq in [(-1,.25),(1,1.25)]:
        rate=min(1.,np.sqrt((t/2)*(np.pi-t/2))/(2*t))
        kappa=(np.pi/2-t/2)/(2*rate*t)
        seen_by_choice=[]
        responses.append(seen_by_choice)
        for f in P:
            W=unitary(freq,t,s*kappa,rate,1j*f)
            psi=W@np.array([1,f])/np.sqrt(2)
            seen_by_choice.append(np.outer(psi,psi.conj()))
    leaked=max(np.linalg.norm(a-b) for a,b in zip(*responses))
    if t>=2*np.pi/17:assert leaked<1.e-8
    pairs.append(dict(time=t,p=p,strength=v,choi=distance,superoperator=delta,
                      guaranteed=margin(t),leaked=leaked,hoeffding=shots(margin(t))[0],odd=shots(margin(t))[1]))
    if abs(t-TC)<1.e-10:
        for k in [32,128,512,2048,8192,16384]:
            z=unitary(1.25,t,p,v,1.,k)
            err=np.linalg.norm(z-unitary(1.25,t,p,v,1.))
            checks.append(dict(k=k,error=err))
        assert err<1.e-8
for t in np.linspace(0.,np.pi/4,321):
    known=max(0.,np.cos(min(np.pi/2,np.hypot(2*t,np.pi/2-t/2))))
    series.append(dict(time=t,known=known,private=margin(t)))
save('private-data',pairs)
save('private-tests',tests)
save('private-steps',checks)
save('private-series',series)
fig,(a,b)=figure('private','Can the same device imitate every input direction?',size=(10.6,3.95))
t=[r['time'] for r in series]
for key,col,label in [('known',orange,'One public direction, exact'),('private',blue,'Four private directions, lower bound')]:
    a.plot(t,[r[key] for r in series],label=label,color=col)
a.set(title='Extra preparations extend the useful interval',xlabel='Wait',ylabel='Guaranteed signed signal',ylim=(-.004,.135))
a.legend(fontsize=8)
u=np.linspace(0,TC,160)
for s,col,label in [(-1,blue,'Lower frequency'),(1,orange,'Higher frequency')]:
    p=s*pairs[4]['p']; m=np.hypot(1.,p)
    c=np.exp(-2j*p*u)*(np.cos(m*u)+1j*p/m*np.sin(m*u))**2
    c*=np.exp(-1j*s*u/2)
    b.plot(c.real,c.imag,label=label,color=col)
b.plot(c.real[-1],c.imag[-1],'o',color=green,label='Equal channels')
b.set(title='A pair of allowed drives at first contact',xlabel='Real part of response',ylabel='Imaginary part',ylim=(-.21,.135))
b.legend(fontsize=8,loc='lower left')
finish(fig,'private')
print(pairs[3],pairs[4])
