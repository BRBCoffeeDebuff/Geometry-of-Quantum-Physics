"""A fixed local pulse, a remote pause, and an actual two-gate ancilla."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp,quad

name='followturn'
pi=np.pi
N=120000
rng=np.random.default_rng(75001)
Y=np.array([[0,-1j],[1j,0]])
I=np.eye(2)
H1=np.kron(Y,I)/2
H2=np.kron(I,Y)/2
initial=np.array([1.,0.,0.,1.])/np.sqrt(2)
C=np.eye(8)[[0,1,2,3,5,4,7,6]]
pointer=np.kron(initial,[1.,0.])


def drives(t,s):
    return min(pi,t),min(t,s) if t<=pi else min(pi,s+t-pi)


def pulse(s):
    # Integrate piecewise, avoiding differentiation at a switch.
    state=initial.astype(complex)
    steps=0
    for length,H in [(s,H1+H2),(pi-s,H1),(pi-s,H2)]:
        if length<1.e-13:
            continue
        out=solve_ivp(lambda t,a:-1j*(H@a),(0.,length),state,method='DOP853',
                      atol=1.e-13,rtol=1.e-12)
        state=out.y[:,-1]
        steps+=len(out.t)
    assert np.linalg.norm(state-initial)<1.e-10
    return steps


def events(s,n):
    # Unit exponential thresholds for the jump hazards on the two active legs.
    d,e=rng.exponential(size=(2,n))
    a=s+2*np.arccos(np.exp(-d/2))
    a=np.where(a<pi,a,np.inf)
    b=2*pi-s-2*np.arcsin(np.sin((pi-s)/2)*np.exp(-e/2))
    b=np.where(np.isfinite(a),b,np.inf)
    assert np.all(a<=b)
    return a,b


def probe(s,theta):
    b=min(s,theta)
    U=expm(-1j*(H1*theta+H2*b))
    complete=expm(-1j*H2*(pi-b))
    before=U@initial
    w=np.kron(U,I)@C@pointer
    # Bell fidelity immediately before the second gate, against the free state
    midpoint=np.linalg.norm(before.conj()@w.reshape(4,2))**2
    measured=C@w
    end=(np.kron(complete,I)@measured).reshape(4,2)
    fire=np.linalg.norm(end[:,1])**2
    fidelity=np.linalg.norm((complete@before).conj()@end)**2
    return midpoint,fire,fidelity


cases=[0.,.17*pi,pi/2,.73*pi,pi]
data=[]
meters=[]
for s in cases:
    steps=pulse(s)
    x=rng.integers(2,size=N)
    a,b=events(s,N)
    worst=0.
    for t in np.linspace(0,2*pi,33):
        alpha,beta=drives(t,s)
        U=expm(-1j*(H1*alpha+H2*beta))
        v=U@initial
        expected=abs(v)**2
        k=2*(x^(a<=t))+(x^(b<=t))
        mc=np.bincount(k,minlength=4)/N
        err=max(abs(expected-mc))
        worst=max(worst,err)
        assert err<.007 and abs(expected[0]+expected[1]-.5)<1.e-10
        data.append(dict(s=s,t=t,alice=alpha,bob=beta,n=N,
                         mismatch=mc[1]+mc[2],theory=expected[1]+expected[2],
                         local=mc[2]+mc[3],any_local_change=np.mean(a<=t),
                         joint_err=err,ode_nodes=steps))
    for theta in [pi/2,pi-.08,pi]:
        mid,fire,fin=probe(s,theta)
        assert abs(mid-.5)<1.e-11 and abs(fire-np.sin(theta/2)**2)<1.e-11
        assert abs(fin-(1-.5*np.sin(theta)**2))<1.e-11
        meters.append(dict(s=s,turn=theta,actual_change=fire,before_second=mid,
                           after_second=fin,unmeasured_change=np.mean(a<=theta),
                           independent_flag=.5))
save(name+'-data',data)
save(name+'-meter',meters)

# Additional balanced traffic on the wait leg, in units per radian.
# Integrate no-return survival in the diagonal sector. The extra rate to leave
# it is k times the Born weight of the opposite parity.
extra=[]
for s in cases:
    d=pi-s
    for rate in [0.,.5,2.]:
        stay=np.cos(d/2)**2*np.exp(-rate*(d-np.sin(d))/2)
        T=solve_ivp(lambda t,y:[-np.sin(t)/2+rate*(y[1]*np.cos(t/2)**2-y[0]*np.sin(t/2)**2),
                              np.sin(t)/2+rate*(y[0]*np.sin(t/2)**2-y[1]*np.cos(t/2)**2),
                              rate*y[1]*np.cos(t/2)**2],
                    (0.,d),[1.,0.,0.],atol=1.e-12,rtol=1.e-11)
        v=T.y[:,-1]
        assert abs(v[1]-np.sin(d/2)**2)<1.e-9
        extra.append(dict(s=s,extra=rate,any_change=1-stay,net_odd=v[1],
                          expected_returns=v[2],crossings=v[1]+2*v[2]))
save(name+'-extra',extra)

# Tomography of a binned readout. Integrate the actual sine density by
# quadrature, then test against a finer grid where the readout can oscillate.
def row(s,n):
    limits=np.arange(n+1)*pi/n
    a=[quad(lambda t:np.sin(t-s)/2,max(l,s),max(r,s))[0]
       for l,r in zip(limits[:-1],limits[1:])]
    return np.r_[np.cos((pi-s)/2)**2,a]


grid=[]
for n in [2,4,8,16,32]:
    M=np.stack([row(s,n) for s in np.linspace(0,pi,n+1)])
    f=rng.uniform(.05,.95,(n+1,n+1))
    measured=M@f@M.T
    recon=np.linalg.solve(M,np.linalg.solve(M,measured).T).T
    assert np.max(abs(recon-f))<1.e-7
    # A kernel with more pieces than tested settings. Locate a null direction.
    small=np.stack([row(s,2*n) for s in np.linspace(0,pi,n+1)])
    mids=np.stack([row((k+.5)*pi/n,2*n) for k in range(n)])
    basis=np.linalg.svd(small,full_matrices=True)[2][n+1:]
    delta=basis.T@(basis@mids[n//2])
    q=.5+.5*delta/np.max(abs(delta))
    assert max(abs(small@q-.5))<1.e-9
    grid.append(dict(bins=n,rank=np.linalg.matrix_rank(M),condition=np.linalg.cond(M),
                     two_slot_recovery=np.max(abs(recon-f)),
                     invisible=max(abs(small@q-.5)),held_out=max(abs(mids@q-.5))))
save(name+'-grid',grid)

# Two actual choices per pulse, including the difference reader of 74Y.
pairs=[]
for s in cases:
    for t in cases:
        x=rng.integers(2,size=N)
        a,b=events(s,N)
        u,v=events(t,N)
        y,z=np.isfinite(a),np.isfinite(u)
        g=np.where(y==z,rng.integers(2,size=N),y).astype(bool)
        last=x^y^z
        theory=.5+.5*(np.cos(s/2)**2-np.cos(t/2)**2)
        assert abs(g.mean()-theory)<.007
        pairs.append(dict(first=s,second=t,answer=g.mean(),theory=theory,
                          last=last.mean(),joint_yes_last=np.mean(g&last.astype(bool)),
                          both=np.mean(y&z)))
save(name+'-pairs',pairs)
trials=[]
for n in [64,1024]:
    cut=.90-.02-np.sqrt(np.log(1000)/n)
    for lab,p,q in [('honest boundary',.94,.06),('parity gate',.95,.95),
                    ('adverse flat',.51,.49),('independent',.50,.50)]:
        a,b=rng.binomial(n,[p,q],size=(20000,2)).T/n
        trials.append(dict(model=lab,n=n,cut=cut,difference=(a-b).mean(),
                           reject=((a-b)<cut).sum(),repeats=len(a)))
save(name+'-trials',trials)

fig,(a,b)=figure(name,'The same final pair can have opposite hidden change records',(11.3,4.05))
for s,c,label in [(0.,blue,'Wait'),(pi/2,green,'Follow halfway'),(pi,orange,'Follow throughout')]:
    rowdata=[r for r in data if r['s']==s]
    a.plot([r['t']/pi for r in rowdata],[r['theory'] for r in rowdata],color=c,
           lw=2.3,label=label)
    a.scatter([r['t']/pi for r in rowdata[::4]],[r['mismatch'] for r in rowdata[::4]],
              facecolor='white',edgecolor=c,zorder=4,s=22)
a.axvline(1,color=gray,ls=':')
a.set(xlim=(0,2),ylim=(-.04,1.09),xlabel='Local turn, then rest (half-turn units)',
      ylabel='Probability of different arms',title='Joint checks on separate launches')
a.legend(fontsize=8,loc='upper left')
s=np.linspace(0,1,150)
b.plot(s,np.cos(pi*s/2)**2,color=blue,lw=2.5,label='Hidden switch')
b.axhline(1.,color=orange,lw=2.6,label='Two-gate pointer')
b.axhline(.5,color=gray,ls='--',label='Final local arm 1')
for v in meters:
    if v['turn']==pi:
        b.scatter(v['s']/pi,v['unmeasured_change'],color='white',edgecolor=blue,s=32,zorder=3)
b.set(xlim=(-.03,1.03),ylim=(-.05,1.12),xlabel='Fraction of the turn followed by the remote drive',
      ylabel='Probability',title='Which answers could be measured here?')
b.legend(loc='lower left',fontsize=8)
finish(fig,name)
