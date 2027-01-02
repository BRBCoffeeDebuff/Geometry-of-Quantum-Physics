"""Relative calibration of one Fourier mixer with switchable masks, Note 67Q."""
from math import sqrt, log,exp,ceil
from common import np,save,figure,finish,blue,green,orange,gray

rng=np.random.default_rng(67017)
d,m=31,31
x=np.arange(d)
base=(x[:,None]*x[None,:]**2)%d
masks=np.exp(2j*np.pi*base/d)
F=np.exp(2j*np.pi*np.outer(x,x)/d)/sqrt(d)
M,budget,cut,bias=65536,.210,.010,.003
def bound(excess):
    g=1-1/d
    return np.minimum(1,1/d+np.sqrt(g*(g/m+excess*(1-1/m))))

def calibrate(label,V,mask=None):
    test=[]
    diff=0.
    for a in range(m):
        assert abs(V[a]@V[a].conj().T-np.eye(d)).max()<1e-9
        if not a:
            continue
        direct=abs(V[a]@V[:a].conj().transpose(0,2,1))**2
        if mask is not None:
            fft=abs(np.fft.ifft(mask[a]*mask[:a].conj(),axis=1))**2
            diff=max(diff,abs(direct-fft[:,(x[:,None]-x[None,:])%d]).max())
        test.extend(direct.max(axis=(1,2))-1/d)
    delta=np.mean(test)
    coeff=bound(delta)
    assert diff<1e-9
    best=0.
    for rank in [1,3]:
        for _ in range(16):
            A=rng.normal(size=(d,rank))+1j*rng.normal(size=(d,rank))
            A/=np.linalg.norm(A)
            w=(abs(V@A)**2).sum(axis=2)
            best=max(best,w.max(axis=1).mean())
    aim=V[0,0].conj()
    focus=(abs(V@aim)**2).max(axis=1).mean()
    assert max(best,focus)<=coeff+1e-9
    cases.append(dict(case=label,one_input_error=abs(abs(V)**2-1/d).max(),
        pair_mean=delta,worst=max(test),fourier_difference=diff,
        coefficient=coeff,passes=int(delta<=.001),sampled_max=best,focus=focus))
    return delta

cases=[]
def modulated(label,mask):
    V=F[None]*mask[:,None,:]
    calibrate(label,V,mask)
    return V
correct=modulated("ideal",masks)
shared=modulated("shared phase",masks*np.exp(1j*rng.uniform(-np.pi,np.pi,d)))
z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
rot=np.linalg.qr(z)[0]
assert calibrate("common rotation",correct@rot)<1e-9
dead=modulated("frozen",np.ones_like(masks))
dup=masks.copy()
dup[1]=dup[0]
modulated("one duplicate",dup)
assert abs(cases[-1]['pair_mean']-2*(1-1/d)/(m*(m-1)))<1e-9
assert cases[3]['focus']>1-1e-9
direction=rng.uniform(-1.,1.,size=(m,d))
rows=[]
for a in [.001,.002,.004,.007,.01,.02,.03,.05,.1]:
    V=modulated(str(a)+" rad",masks*np.exp(1j*a*direction))
    rows.append(dict(radius=a,pair_mean=cases[-1]['pair_mean'],
       worst=cases[-1]['worst'],coefficient=cases[-1]['coefficient']))
    if a==.007:
        perturbed=V
save("phasemixer-data",rows)
save("phasemixer-optics",cases)

def photons(label,V,a):
    fraction=abs(V@a)**2
    assert abs(fraction.sum(axis=1)-1).max()<1e-9
    same=(fraction**2).sum(axis=1).mean()
    ideal=(.998*.5+.002*.5*.5)*.48+.001*.25*(same*.50+(1-same)*(.50-.04/3))-budget
    setting=rng.integers(m,size=M)
    source=rng.choice([0,1,2],size=M,p=[.001,.998,.001])
    received=rng.binomial(source,.50)
    exit_energy=source-received
    h=np.zeros((M,d))
    for j in range(m):
        idx=np.flatnonzero((setting==j)&(received>0))
        route=rng.choice(d,size=(len(idx),2),p=fraction[j])
        h[idx,route[:,0]]+=1
        more=received[idx]==2
        h[idx[more],route[more,1]]+=1
    assert np.array_equal(h.sum(axis=1),received)
    y=h+.02*(2*rng.random(h.shape)-1)
    w=np.clip(y.max(axis=1)-.52,0,.5)
    z=w-budget*(h.sum(axis=1)+exit_energy)
    se=z.std(ddof=1)/sqrt(M)
    assert abs(z.mean()-ideal)<5*se
    trials.append(dict(case=label,same=same,mean=z.mean(),se=se,predicted=ideal,
        vacuum=int((source==0).sum()),escaped=int(exit_energy.sum()),
        quiet=int((received==0).sum()),both=int((received==2).sum())))
trials=[]
photons("coordinate",correct,np.eye(d)[0])
photons("complex",correct,rot[:,3])
photons("perturbed",perturbed,rot[:,3])
photons("frozen",dead,rot[:,3])
save("phasemixer-trials",trials)
risk=exp(-2*M*((cut-bias)/.5)**2)
floor=.998*.50*.46-budget
miss=exp(-2*M*((floor-cut-bias)/(.5+2*budget))**2)
assert bound(.001)<=budget and miss<.05 and risk<.001
pairs=m*(m-1)//2
samples=ceil(log(pairs*d/.001)/(2*.00025**2))
save('phasemixer-check',[dict(ideal=bound(0),allowed=bound(.001),
    pairs=pairs,entries=pairs*d,trials_per_pair=samples,
    total_calibration_shots=pairs*samples,false_upper=risk,miss_upper=miss,
    floor=floor,absorption_needed=(budget+cut+bias)/(.998*.46),
    trusted_one_input_credit=1/d,unmixed_hidden_mode_excess=.5-budget)])
fig,(left,right)=figure('phasemixer','The relative phases are what matter')
v=np.array([s['radius'] for s in rows])
left.loglog(v,[s['pair_mean'] for s in rows],'o-',color=blue,label='Mean of pair maxima')
left.loglog(v,[s['worst'] for s in rows],'o-',color=green,label='Worst pair')
left.axhline(.001,color=orange,ls='--',label='Limit for mean')
left.set(xlabel='Mask error radius (radians)',ylabel='Squared overlap above 1/31',title='One pattern of phase errors')
left.legend(fontsize=8.5)
names=['Ideal','Shared\nphase','Shared\nrotation','Frozen']
right.bar(np.arange(4)-.19,[s['one_input_error'] for s in cases[:4]],.38,
          color=green,label='Single input calibration')
right.bar(np.arange(4)+.19,[s['pair_mean'] for s in cases[:4]],.38,
          color=blue,label='Relative overlap calibration')
right.set(xticks=range(4),xticklabels=names,title='A frozen mask passes the easier check',
          ylabel='Deviation from 1/31')
right.legend(fontsize=8.5)
finish(fig,'phasemixer')
