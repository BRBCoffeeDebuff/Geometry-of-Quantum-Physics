"""Initial-direction coupling from outgoing spectral moments and retained amplitude."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,eigh_tridiagonal,block_diag
from scipy.special import jv
from scipy.integrate import quad
rng=np.random.default_rng(620610)
def limit(c,mu,nu):
    if c<1.e-11:
        assert abs(mu)<1.e-9
        return np.sqrt(nu)
    return np.sqrt(nu/(1+c)**2+mu**2*(1+3*c)/(4*c**2*(1+c)**3))
def experiment(B,g,t):
    H=np.block([[B,g[:,None]],[g.conj()[None,:],np.zeros((1,1))]])
    s=expm(-1j*t*H)[:,-1]
    z=s[:-1]
    c=abs(s[-1])
    e,V=np.linalg.eigh(B)
    prob=abs(V.conj().T@z)**2
    mu=prob@e
    nu=prob@(e**2)
    assert abs(mu-np.vdot(z,B@z))<1.e-9 and abs(nu-np.linalg.norm(B@z)**2)<1.e-9
    assert abs(c**2+sum(prob)-1)<1.e-9
    needed=limit(c,mu,nu)
    assert needed<=np.linalg.norm(g)+1.e-9
    return dict(return_prob=c*c,first=mu,second=nu,lower=needed,actual=np.linalg.norm(g)),s
def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
data,tests,random,refine=[],[],[],[]
for n in [2,3,5,11,23]:
    for positive in [True,False]:
        margins=[]
        for i in range(160):
            V=unitary(n)
            e=rng.uniform(0 if positive else -2,2,n)
            B=(V*e)@V.conj().T
            strength=rng.uniform(.05,1.7)
            g=unitary(n)[:,0]*strength
            d,s=experiment(B,g,rng.uniform(.01,10.))
            margins.append(strength-d['lower'])
            if positive:
                upper=sum(abs(V.conj().T@s[:-1])[e>=1]**2)
                assert limit(abs(s[-1]),upper,upper)<=d['lower']+1.e-9
        random.append(dict(modes=n,nonnegative=positive,cases=len(margins),slack=min(margins)))
for c in [0.,.1,.5,.85]:
    k=np.sqrt((1-c)/(1+c))
    d,s=experiment(np.diag([-1.,1.]),np.full(2,k/np.sqrt(2)),np.pi/np.sqrt(1+k*k))
    assert abs(d['lower']-k)<1.e-9 and abs(abs(s[-1])-c)<1.e-9
    tests.append(dict(case='signed pair',**d,incorrect=''))
for n in [1,2,7,10]:
    V=unitary(2*n)
    B=V@np.diag(np.repeat([0.,1.],n))@V.conj().T
    g=V@np.r_[np.ones(n)*np.sqrt(7/(108*n)),np.ones(n)*np.sqrt(5/(27*n))]
    d,s=experiment(B,g,2*np.pi)
    assert abs(d['lower']-.5)<1.e-9
    tests.append(dict(case='degenerate '+str(n),**d,incorrect=''))
k=.1
d,s=experiment(np.ones((2,2)),k*np.array([1.,-1.])/np.sqrt(2),np.pi/(4*k))
wrong=limit(abs(s[-1]),.5,.5)
assert abs(wrong-.5)<1.e-9 and d['lower']<1.e-9
tests.append(dict(case='read only diagonal',**d,incorrect=wrong))

# Chain on sites 0,1,... . Exact image solution and energy quadrature on sites 1,2,...
def psi(t,n):
    return (-1j)**n*(jv(n,2*t)+jv(n+2,2*t))
def chain(t):
    z=psi(t,np.arange(3))
    nu=1-abs(z[1])**2-abs(z[0])**2-2*(z[0].conj()*z[2]).real
    return abs(z[0]),max(0.,nu)
for t in np.linspace(0.,10.,201):
    c,nu=chain(t)
    data.append(dict(time=t,return_prob=c*c,first=0.,second=nu,lower=limit(c,0,nu),actual=1.))
for t in [1.,5.,10.]:
    c,nu=chain(t)
    for n in [8,16,32,64]:
        eig,V=eigh_tridiagonal(np.zeros(n+1),np.ones(n))
        y=V@(V[0,:]*np.exp(-1j*t*eig))
        e,W=eigh_tridiagonal(np.zeros(n),np.ones(n-1))
        numeric=abs(W.T@y[1:])**2@(e**2)
        # Independently integrate a finite sine series against the continuum density
        wave=psi(t,np.arange(1,n+1))
        def integrand(theta):
            val=np.sin(theta*np.arange(1,n+1))@wave
            return 2/np.pi*abs(val)**2*(2*np.cos(theta))**2
        Q,qe=quad(integrand,0,np.pi,epsabs=1.e-12,epsrel=1.e-12,limit=250)
        refine.append(dict(time=t,size=n,return_amplitude_error=abs(c-abs(y[0])),
                           finite_chain_error=abs(numeric-nu),series_error=abs(Q-nu),quad_estimate=qe))
    assert abs(numeric-nu)<1.e-9 and abs(Q-nu)<1.e-9
for d,b in [(.80,.16),(.785,.145)]:
    print(d,b,limit(np.sqrt(1-d),b,b))
save('spectrum-data',data)
save('spectrum-tests',tests)
save('spectrum-random',random)
save('spectrum-steps',refine)
fig,(a,b)=figure('spectrum','What leaves one site on an infinite chain?',size=(10.,3.7))
x=[d['time'] for d in data]
a.plot(x,[d['return_prob'] for d in data],color=blue,label="Probability still at source")
a.plot(x,[d['second'] for d in data],color=orange,label="Outgoing second moment")
a.plot(x,[d['first'] for d in data],color=green,ls='--',label="Outgoing first moment")
a.set(title='Waves above and below the source energy',xlabel='Time in inverse hopping units',ylabel='Probability or scaled moment')
a.legend(fontsize=8,loc='center right')
b.plot(x,[d['lower'] for d in data],color=blue,label="Lower limit from moments")
b.axhline(1.,color=orange,ls='--',label='Actual coupling')
b.set(xlabel="Time in inverse hopping units",title="The signed mean alone gives zero",ylabel="Coupling in hopping units",ylim=(-.01,1.05))
b.legend(fontsize=8,loc='center right')
finish(fig,'spectrum')
