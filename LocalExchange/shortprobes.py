"""Bounded probes and finite segments against known rotations."""
from common import np,save,figure,finish,blue,orange,green,gray
name='shortprobes'
rng=np.random.default_rng(80009)
pi=np.pi
n=240000
L=pi/3
def switches(angle):
    z=rng.uniform(-1,1,n)
    y=np.sqrt(1-z*z)*np.sin(rng.uniform(0,2*pi,n))
    return ((z>0)!=(z*np.cos(angle)+y*np.sin(angle)>0))
rows=[]
for tag in ['uniform','ramp','reverse','fresh','probe_dependent']:
    # The ramp's physical ceiling is Omega(t)=2 L t, time in [0,1].
    ramp=tag=='ramp'
    part=np.array([.25,.75]) if ramp else np.array([.5,.5])
    if tag=='reverse':
        part[1]*=-1
    main=switches(L*part.sum())
    target=abs(part.sum())/3
    if tag=='fresh':
        main=(rng.random(n)<.5)
        target=.5
    elif tag=='probe_dependent':
        main=switches(pi/2)
        target=.5
    # Independently sample time with the peak-weighted density.
    time=rng.random(n)
    if ramp:
        time=np.sqrt(time)
    omega=2*L*time if ramp else np.full(n,L)
    v=omega*np.sin(2*pi*rng.random(n))
    if tag=='reverse':
        v[time>.5]*=-1
    probe=.5*L*abs(v)/omega
    branch=rng.integers(0,2,n)
    segment=2*switches(L*part[branch])
    for method,cost in [('speed',probe),('segment',segment)]:
        contrast=main.mean()-cost.mean()
        rows.append(dict(case=tag,method=method,n=n,expected_main=target,
                         main=main.mean(),expected_probe=1/3,probe=cost.mean(),
                         difference=contrast))
        assert abs(main.mean()-target)<.006 and abs(cost.mean()-1/3)<.006
# Design errors for independent arms. Use separate concentration terms.
risk=[]
for kind,span in [('speed',L/2),('segment',2)]:
    d=1/12-.02
    risk.append(dict(design=kind,n_main=10000,n_probe=10000,probe_range=span,
                     bound=np.exp(-2*10000*d*d/(1+span**2)),threshold=1/12))
    assert risk[-1]['bound']<.005
# Finite-duration extra half turn hidden in a small part of one segment.
spikes=[]
for width in [1e-2,1e-3,1e-4,1e-5,1e-6]:
    times=rng.random((2000,10000))
    hit=(times<width).any(axis=1)
    spikes.append(dict(width=width,angle=pi/2,peak_multiple_of_nominal=1.5/width,
                       prob_miss=(1-width)**10000,miss_sample=1-hit.mean(),
                       endpoint_disagreement=.5,segment_budget=.5))
# A single maximally mixed qubit measured in pairs. No three-outcome joint law imposed.
dt=pi/4
seq=[]
for kind in ['qubit','uniform_sphere']:
    for steps in (1,2):
        a=dt*steps
        if kind=='qubit':
            # Apply the rotation to the state prepared by the first reading.
            c,s=np.cos(a/2),np.sin(a/2)
            U=np.array([[c,-s],[s,c]])
            first=rng.integers(0,2,n)
            last=(rng.random(n)<abs(U[1,first])**2).astype(int)
            event=first!=last
            value=(1-np.cos(a))/2
            marginal=last.mean()
        else:
            event=switches(a)
            value=a/pi
            marginal=.5
        assert abs(event.mean()-value)<.006
        seq.append(dict(model=kind,steps=steps,angle=a,n=n,flip=event.mean(),
                        expected=value,last_plus=marginal))
for tag,table in [('data',rows),('risk',risk),('spike',spikes),('trials',seq)]:
    save(name+'-'+tag,table)
fig,(a,b)=figure(name,'Two ways to measure the cost of changing answers',(10.8,4.1))
labels=['uniform','ramp','reverse','fresh','probe_dependent']
idx=np.arange(len(labels))
a.bar(idx-.24,[r['main'] for r in rows[::2]],.24,color=blue,label='whole run')
a.bar(idx,[r['probe'] for r in rows[::2]],.24,color=green,label='speed probe')
a.bar(idx+.24,[r['probe'] for r in rows[1::2]],.24,color=orange,label='half runs')
a.set_xticks(idx,['steady','ramp','reversal','fresh\nanswers','changed\ncontrol'])
a.set(ylim=(0,.66),ylabel='Disagreement or its upper bound')
a.legend(ncol=3,fontsize=8,loc='upper left')
x=np.logspace(-6,-2,501)
b.semilogx(x,(1-x)**10000,color=blue)
b.scatter([r['width'] for r in spikes],[r['miss_sample'] for r in spikes],s=28,color=orange)
b.set(xlabel='Fraction of time occupied by a hidden pulse',ylabel='Chance 10,000 probes all miss it',ylim=(-.04,1.06))
finish(fig,name)
