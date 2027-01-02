"""Pass through a common arm once or twice. Two distinct readout models."""
from common import np,save,figure,finish,blue,orange,green,gray
rng=np.random.default_rng(64007)
tau=np.pi/2.2
L,H=.18,.85
N=20000
def band(d):
    return (1-np.cos(1.1*d)*np.sinc(.1*d/np.pi))/2
def optical(n):
    w=1+.2*(np.arange(n)+.5)/n
    z=np.exp(-1j*tau*w)
    return np.array([np.mean(abs((1-t)/2)**2) for t in [z,z*z]])
steps=[]
for n in (4,16,64,256,1024,4096,16384):
    v=optical(n)
    err=max(abs(v-[band(tau),band(2*tau)]))
    steps.append(dict(n=n,short=v[0],long=v[1],err=err))
assert err<1.e-8
save("doublepass-steps",steps)

def thresholds(g,eff,dark):
    rows=[]
    for d in (tau,2*tau):
        p=band(d)*eff
        q=eff-p
        plus=(1-dark)*g(1-q)
        minus=(1-dark)*g(1-p)
        zero=(1-dark)**2*g(1-p-q)
        rows.append(np.array([zero,minus-zero,plus-zero,1-plus-minus+zero]))
    return rows
def simulated(mu,eff,dark,arm,kind):
    n=rng.poisson(mu,N) if mu>0 else rng.choice([0,1,2],N,p=[.02,.95,.03])
    if kind=='photo':
        freq=rng.uniform(1,1.2,n.sum())
        a=np.exp(-1j*arm*tau*freq)
        minus=abs((1-a)/2)**2
        events=np.repeat(np.arange(N),n)
        into=rng.random(n.sum())<minus
        detected=rng.random(n.sum())<eff
        energy=np.array([np.bincount(events,weights=freq*detected*h,minlength=N) for h in (~into,into)])
        energy*=np.exp(rng.uniform(-.02,.02,energy.shape))
        flags=energy>(L if arm==1 else H)
    else:
        assert mu>0
        p=optical(8192)[arm-1]
        flags=rng.poisson(mu*eff*np.array([1-p,p])[:,None],size=(2,N))>0
    flags|=rng.random(flags.shape)<dark
    return np.bincount(flags[0].astype(int)+2*flags[1],minlength=4)/N
def diff(x,y):return y[2]+y[3]-x[3]
data=[]
for mu in [1.,.25,2.,6.,0.]:
    g=(lambda x:np.exp(mu*(x-1))) if mu else (lambda x:.02+.95*x+.03*x*x)
    for eff,dark in [(1.,0.),(.85,.001)]:
        th=thresholds(g,eff,dark)
        for method in (['photo','poisson'] if mu else ['photo']):
            obs=[simulated(mu,eff,dark,a,method) for a in (1,2)]
            for a,(x,y) in enumerate(zip(th,obs),1):
                row=dict(source=mu if mu else 'mixed',eff=eff,dark=dark,method=method,passes=a,N=N,
                         diff=diff(*th),sample_diff=diff(*obs))
                for k,u,t in zip(['none','plus_only','minus_only','both'],x,y):
                    row[k]=u;row['obs_'+k]=t
                data.append(row)
save("doublepass-data",data)
controls=[]
def waves(name,f,U,V):
    def norm(x):return np.sum(abs(x)**2,axis=1)
    p=norm((f+U)/2);q=norm((f-U)/2);r=norm((f-V)/2)
    # Worst allowed log calibration errors for the wave implication.
    both=np.minimum(p,q)*np.exp(-.02)>L
    high=r*np.exp(.02)>H
    if name!='unmatched':
        assert not np.any(high&~both)
        assert np.all(r<=4*np.minimum(p,q)+1.e-10*norm(f))
    controls.append(dict(case=name,trials=len(p),short_both=both.mean(),long_minus=high.mean(),
                         forbidden=np.mean(high&~both),max_excess=np.max(r-4*np.minimum(p,q))))
f=(rng.normal(size=(N,12))+1j*rng.normal(size=(N,12)))*rng.lognormal(-1,1.5,(N,1))
z=np.exp(-1j*rng.uniform(0,200,(N,12)))
waves('random',f,f*z,f*z*z)
def U(f):return np.roll(f,1,axis=1)*z*np.linspace(.2,1,12)
waves('passive',f,U(f),U(U(f)))
waves('unmatched',f,f,-f)
save("doublepass-control",controls)
curve=[]
for mu in np.linspace(.001,8,301):
    for eff,dark in [(1.,0.),(.85,.001)]:
        x,y=thresholds(lambda t:np.exp(mu*(t-1)),eff,dark)
        curve.append(dict(mu=mu,eff=eff,short_both=x[3],long_minus=sum(y[2:]),difference=diff(x,y)))
save('doublepass-series',curve)
fig,(a,b)=figure('doublepass','A test with two settings and no cap on the incident energy',size=(10.6,3.9))
xx=np.linspace(.001,8,301)
v=[r for r in curve if r['eff']==1.]
for key,lab,col in [('long_minus','Twice through, minus port',blue),('short_both','Once through, both ports',orange)]:
    a.plot(xx,[r[key] for r in v],color=col,label=lab)
a.set(xlabel='Mean count before losses',ylabel='Threshold event probability',ylim=(-.03,1.08))
a.legend(fontsize=8,loc='lower right')
for eff,lab,col in [(1.,'Ideal counting',blue),(.85,'With losses and false hits',green)]:
    v=[r for r in curve if r['eff']==eff]
    b.plot(xx,[r['difference'] for r in v],color=col,label=lab)
b.axhspan(-.095,0,color=gray,alpha=.12,label='Faithful wave energy allowed here')
b.set(xlabel='Mean count before losses',ylabel='Long minus event less short coincidence',ylim=(-.095,.66))
b.legend(fontsize=8,loc='upper right')
finish(fig,'doublepass')
print(controls)
