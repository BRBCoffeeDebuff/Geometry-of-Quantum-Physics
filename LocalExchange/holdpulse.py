"""66G. One fixed resonant port. Clock starts with the incident envelope."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
rng=np.random.default_rng(66007)
k=np.log(2)/2
cut=np.log(1.5)/(2*k)


def drive(t,case):
    if case=='flat':
        return np.ones_like(t)
    return np.sqrt(2*k)*np.exp(k*t)*np.where((case=='flip')&(t>cut),-1.,1.)


def direct(case,detune=0,gate=False):
    state=np.zeros(3,dtype=complex)
    for l,r in [(0.,cut),(cut,1.),(1.,2.),(2.,18.)]:
        active=not (gate and l==1)
        rate=k*active
        def rhs(t,x):
            v=drive(t,'flat' if case=='flat' else 'rise')*(-1 if case=='flip' and l==cut else 1) if l<1 else 0.
            y=v-np.sqrt(2*rate)*x[0]
            return [np.sqrt(2*rate)*v-(rate+1j*detune)*x[0],abs(v)**2,abs(y)**2]
        sol=solve_ivp(rhs,(l,r),state,rtol=1.e-12,atol=1.e-14,method='DOP853')
        assert sol.success
        state=sol.y[:,-1]
        assert abs(abs(state[0])**2+state[2]-state[1])<1.e-9
        if r==1:
            early=state[2].real
        if r==2:
            waited=state[2].real
    assert abs(state[1]-1)<1.e-9
    return dict(case=case,detuning=detune,closed=int(gate),early=early,wait=waited-early,
                late=state[2].real-waited,residual=abs(state[0])**2)


def bins(n,case,detune,closed,series=False):
    # A local lossless rotation with a fresh bin, split phase step.
    u=drive((np.arange(n)+.5)/n,case)
    u=u/np.linalg.norm(u)
    p=np.exp(-.5j*detune/n)
    a=np.exp(-k/n)
    b=np.sqrt(1-a*a)
    emitted=[]
    x=0j
    trace=[0.]
    for i,v in enumerate(np.pad(u,(0,17*n))):
        x*=p
        if closed and n<=i<2*n:
            y=v
        else:
            x,y=a*x+b*v,-b*x+a*v
        x*=p
        emitted.append(abs(y)**2)
        trace.append(abs(x)**2)
    assert abs(sum(emitted)+trace[-1]-1)<1.e-9
    return sum(emitted[2*n:]),np.array(trace)


rows=[]
errors=[]
for case,detune,gate in [('rise',0,False),('flip',0,False),('flat',0,False),
                         ('rise',4,False),('rise',0,True)]:
    row=direct(case,detune,gate)
    rows.append(row)
    for n in (32,128,512,2048):
        late,_=bins(n,case,detune,gate)
        errors.append(dict(case=case,detuning=detune,closed=int(gate),bins=n,
                           late=late,absolute=abs(late-row['late'])))
    assert errors[-1]['absolute']<.0003
for j,a in [(0,.25),(1,0),(2,(1-np.exp(-k))**2/k),(4,.5)]:
    assert abs(rows[j]['late']-(1-2**(-16))*a)<1.e-9
save('holdpulse-data',rows)
save('holdpulse-steps',errors)
trials=[]
for r in rows[:2]:
    count=rng.binomial(4000,r['late'])
    trials.append(dict(case=r['case'],n=4000,expected=r['late'],count=count,fraction=count/4000))
save('holdpulse-trials',trials)
scan=[]
for d in (0.,.25,1.,2.,4.):
    for rate in np.geomspace(.015,6,75):
        scan.append(dict(wait=d,amplitude_rate=rate,late=(1-np.exp(-2*rate))*np.exp(-2*rate*d)))
save('holdpulse-scan',scan)
fig,(a,b)=figure('holdpulse','The same power can leave a quarter of the pulse inside, or nothing')
for case,col,label in [('rise',blue,'Rising'),('flip',orange,'Same power, phase reversed partway')]:
    _,tr=bins(1024,case,0,False)
    a.plot(np.arange(5121)/1024,tr[:5121],color=col,label=label)
a.axvspan(0,1,alpha=.09,color=gray)
a.axvline(2,color=gray,ls='--',lw=1.2)
a.set(xlabel='Time in pulse lengths',ylabel='Fraction inside',ylim=(-.015,.69))
a.legend(fontsize=8)
for d,col in [(0.,gray),(.25,green),(1.,blue),(2.,orange)]:
    r=[v for v in scan if v['wait']==d]
    b.semilogx([v['amplitude_rate'] for v in r],[v['late'] for v in r],
               label=f'Wait {d:g}',color=col)
b.scatter([k],[.25],color=blue,s=25)
b.set(xlabel='Amplitude decay rate × pulse length',ylabel='Best retained fraction',ylim=(-.02,1.05))
b.legend(fontsize=8)
finish(fig,'holdpulse')
