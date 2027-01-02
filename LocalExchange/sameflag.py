"""A steady write into either of two local energy distributions, initially empty."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.linalg import expm

name='sameflag'
rng=np.random.default_rng(75020)
pi=np.pi
N=24
E=16.
p=np.ones(N)/N
w=p.copy()
for _ in range(3):
    w=np.convolve(w,p)
K=len(w)
energies=(np.arange(K)-(K-1)/2)*2*pi/N
assert E>max(abs(energies))
# A real reflection makes the first coordinate have the chosen spectral weights.
e=np.eye(K)[0]
u=e-np.sqrt(w)
Q=np.eye(K)-2*np.outer(u,u)/(u@u)
V=(Q*energies)@Q.T
D=1+3*(K-1)
bare=E*np.eye(D)
start=np.eye(D)[:,0]
charges=np.array([.25,.50,.75])
local=np.r_[0.,np.repeat(charges,K-1)]
sink=np.r_[0.,np.repeat(1-charges,K-1)]
source=start
assert np.max(abs(source+sink+local-1))<1.e-12


def device(law):
    J=np.zeros((D,K))
    J[0,0]=1.
    J[1:,1:]=np.kron(np.sqrt(law)[:,None],np.eye(K-1))
    H=bare+J@V@J.T
    assert np.max(abs(J.T@J-np.eye(K)))<1.e-12
    def advance(state,t):
        z=J.T@state
        return np.exp(-1j*E*t)*(state+J@(Q@(np.exp(-1j*energies*t)*(Q.T@z))-z))
    return H,advance


def remaining(t,m=4):
    # Normalized Dirichlet kernel to power 2m, including its removable singularities.
    x=(t+N/2)%N-N/2
    return (np.sinc(x)/np.sinc(x/N))**(2*m)


models={'fixed':np.array([0.,1.,0.]),'split':np.array([.5,0.,.5])}
history=[]
checks=[]
interventions=[]
records=[]
for label,law in models.items():
    H,forward=device(law)
    spectrum=np.linalg.eigvalsh(H)
    expected=np.sort(np.r_[energies,np.zeros(D-K)])+E
    assert max(abs(spectrum-expected))<1.e-9
    for t in [0.,.37,1.,1.43,4.25,12.123,22.7,23.,24.]:
        z=expm(-1j*t*H)@start
        probs=abs(z)**2
        power=probs[1:].reshape(3,K-1).sum(axis=1)
        error=max(np.linalg.norm(z-forward(start,t)),abs(probs.sum()-1),
                  abs(probs[0]-remaining(t)),max(abs(power-(1-probs[0])*law)),
                  abs(np.vdot(z,H@z)-E))
        assert error<1.e-8
        checks.append(dict(law=label,t=t,blank=probs[0],left_store=probs@local,
                           hidden=probs@sink,quarter=power[0],half=power[1],
                           three_quarters=power[2],error=error))
    # Arbitrary coherent incoming relative phase, with a fixed common arm mixer.
    arm=np.array([np.sqrt(.7),1j*np.sqrt(.3)])
    mix=np.array([[1.,-1j],[1.,1j]])/np.sqrt(2)
    arm=mix@arm
    assert abs(arm@arm.conj()-1)<1.e-12
    for times in [[1.,1.43,3.3],[.45,.71,1.44],[.91,1.,23.],[1.,24.]]:
        paths=[('',start,0.)]
        for t in times:
            new=[]
            for word,z,last in paths:
                out=forward(z,t-last)
                new.extend([(word+'0',out*source,t),(word+'1',out*(1-source),t)])
            paths=new
        for word,z,_ in paths:
            prob=np.linalg.norm(z)**2
            records.append(dict(law=label,schedule='/'.join(map(str,times)),word=word,
                         first_arm=prob*abs(arm[0])**2,second_arm=prob*abs(arm[1])**2,
                         probability=prob))
        assert abs(sum(np.linalg.norm(z)**2 for _,z,_ in paths)-1)<1.e-9
    # A phase kick on the local energy lies outside the accessible measurements.
    for theta in [0.,pi,2*pi,4*pi]:
        z=forward(start,1.)*np.exp(1j*theta*local)
        back=forward(z,23.)
        rec=abs(back[0])**2
        target=abs(law@np.exp(1j*theta*charges))**2
        assert abs(rec-target)<1.e-9
        interventions.append(dict(law=label,angle=theta,blank_return=rec,characteristic=target))
half=len(records)//2
assert max(abs(x['probability']-y['probability']) for x,y in zip(records[:half],records[half:]))<1.e-9
save(name+'-data',checks)
save(name+'-records',records)
save(name+'-kick',interventions)
for mesh in [20,100,500]:
    t=np.linspace(1,23,22*mesh+1)
    for m in [1,2,4]:
        a=remaining(t,m)
        history.append(dict(mesh=mesh,convolutions=m,maximum_sample=a.max(),
                       time_of_max=t[np.argmax(a)],upper=(N*np.sin(pi/N))**(-2*m)))
save(name+'-mesh',history)
assert (N*np.sin(pi/N))**(-8)<.0002
n=128
cut=.01+np.sqrt(np.log(1000)/(2*n))
trials=[]
for label,p in [('fixed adverse',.01),('split adverse',.99),
                ('fixed uncontrolled',.25),('miss all split',0.)]:
    rate=rng.binomial(n,p,20000)/n
    trials.append(dict(law=label,n=n,cut=cut,mean=rate.mean(),reject=sum(rate>cut),repeats=len(rate)))
save(name+'-trials',trials)
fig,(l,r)=figure(name,'The same lasting mark can conceal different deposits',(11.7,4.15))
x=np.linspace(0,24,2401)
l.axvspan(1,23,color=green,alpha=.09)
l.plot(x,1-remaining(x,1),ls='--',color=gray,label='Narrower spread')
l.plot(x,1-remaining(x),lw=2.1,color=blue,label='Both receivers')
l.set(xlim=(-.25,24.25),ylim=(-.035,1.09),title='One drive, no switch',xlabel='Time in units of the write duration',
      ylabel='Probability of the recorded arm')
l.text(12,.8,'One reread between 1 and 23',color=green,ha='center')
l.text(12,.71,'Return to blank at 24',color=gray,ha='center')
l.legend(loc='lower center',fontsize=9)
j=np.arange(3)
for shift,(lab,law),color in zip([-.17,.17],models.items(),[blue,orange]):
    r.bar(j+shift,law,width=.34,label=lab.capitalize(),color=color)
r.set_xticks(j,['¼','½','¾'])
r.set(xlabel='Fraction deposited in the local store',ylabel='Probability at the write time',
      title='Same mean, different individual amounts',ylim=(0,1.19))
r.legend(ncol=2,loc='upper center')
finish(fig,name)
