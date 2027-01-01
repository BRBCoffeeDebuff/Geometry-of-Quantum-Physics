"""Three meter settings, explicit output paths and a virtual subset calculation."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
rng=np.random.default_rng(71023)
name='subsets'
s=np.log(2)
dark=.02
p=(.5-2**(-1.9))/(2**(-.1)-2**(-1.9))
cases={
    'target':[(1.,[1.,1.],[1.,1.])],
    'opposite':[(1.,[1.,1.],[.10,1.90])],
    'single':[(p,[1.],[.10]),(1-p,[1.],[1.90])],
    'saturated':[(1.,[1.,1.],[1.,1.])],
    'varying':[(.11,[],[]),(.28,[.5],[.5]),(.61,[1.,.46,1.6],[1.,.46,1.6])],
    'three':[(1.,[.7,1.,2.],[.3,1.5,1.9])],
    'low_capture':[(1.,[1.,1.],[.10,1.90])],
    'switch':[(1.,[1.,1.],[.10,1.90])]}
def retention(case):
    return .08 if case=='low_capture' else .5

def meter(case,amount):
    return np.minimum(amount,1.) if case=='saturated' else amount

def subset(case,c):
    val=0.
    for w,f,e in cases[case]:
        for bit in product((0,1),repeat=len(e)):
            mass=w*c**sum(bit)*(1-c)**(len(e)-sum(bit))
            delta=np.exp(-s*meter(case,np.dot(e,bit)))-np.exp(-s*np.dot(f,bit))
            val+=mass*delta**2
    return (1-dark)*val/4

def destinations(case,c,q):
    total=0.
    for weight,f,e in cases[case]:
        y=np.exp(-s*q*np.array(f))
        probs=np.array([np.full(len(f),1-c),c*y,c*(1-y)])
        for route in product((0,1,2),repeat=len(f)):
            mass=weight*np.prod([probs[r,i] for i,r in enumerate(route)])
            if 2 not in route:
                pay=f if case=='switch' and q==0 else e
                x=meter(case,sum(pay[i] for i,r in enumerate(route) if r==1))
                total+=mass*np.exp(-s*(2-q)*x)
    return (1-dark)*total

def sample(case,c,n):
    # Route into actual detector arms before modelling efficiency and missed absorptions.
    eta_e,eta_b=(.17,.13) if case=='low_capture' else (.80,.75)
    q=rng.choice([0,1,2],p=[.25,.5,.25],size=n)
    labels=rng.random(n)
    silent=rng.random(n)>=dark
    energy=np.zeros(n)
    left=0.
    for w,f,e in cases[case]:
        mask=(labels>=left)&(labels<left+w)
        left+=w
        for freq,pay in zip(f,e):
            transmission=np.exp(-q*s*freq)
            ce=c*transmission/eta_e
            cv=c*(1-transmission)/eta_b
            assert np.max(ce+cv)<=1
            u,det=rng.random((2,n))
            delivered=mask&(u<ce)&(det<eta_e)
            veto=mask&(u>=ce)&(u<ce+cv)&(det<eta_b)
            silent[veto]=False
            energy[delivered]+=np.where(q[delivered]==0,freq,pay) if case=='switch' else pay
    score=silent*np.exp(-s*(2-q)*meter(case,energy))
    return (score-.5)*np.where(q==1,-1,1)

data=[]
trials=[]
for case in cases:
    c=retention(case)
    y=[destinations(case,c,q) for q in [0,1,2]]
    predicted=(y[0]+y[2]-2*y[1])/4
    ideal=subset(case,c)
    if case!='switch':
        assert abs(predicted-ideal)<1e-10
    else:
        assert predicted<0 and ideal>.01
    data.append(dict(case=case,c=c,first=y[0],cross=y[1],last=y[2],actual=predicted,
                     subset=ideal,no_thinning=subset(case,1.)))
    for n in [20000,200000]:
        x=sample(case,c,n)
        se=x.std(ddof=1)/np.sqrt(n)
        assert abs(x.mean()-predicted)<5*se+1e-10
        risk=np.exp(-2*n*(abs(predicted-.0075)-.0015)**2) if case in ('target','opposite') else None
        if n==200000 and risk is not None:
            assert risk<.001
        trials.append(dict(case=case,n=n,target=predicted,simulation=x.mean(),se=se,risk=risk))
save(name+'-data',data)
save(name+'-trials',trials)
curve=[]
for c in np.linspace(0,1,101):
    curve.append(dict(c=c,opposite=subset('opposite',c),single=subset('single',c),
                      saturated=subset('saturated',c),three=subset('three',c)))
save(name+'-curve',curve)
fig,(a,b)=figure(name,'Checking the parts can reveal a false total',(11.5,4.4))
for key,col,lab in [('opposite',blue,'0.1 and 1.9'),('saturated',orange,'meter caps at 1'),
                    ('single',green,'one varying arrival')]:
    a.plot([z['c'] for z in curve],[z[key] for z in curve],color=col,label=lab)
a.axvline(.5,ls=':',color=gray)
a.set(xlabel='Independent probability of retaining each arrival',ylabel='Mean score',
      title='The two wrong amounts still add to two')
a.legend(fontsize=8,loc='upper left')
y=np.arange(len(data))
b.barh(y,[r['actual'] for r in data],color=blue,alpha=.7)
b.errorbar([r['simulation'] for r in trials[1::2]],y,xerr=[2*r['se'] for r in trials[1::2]],
           fmt='.',color=orange,capsize=3)
b.axvline(.0075,color=gray,ls=':')
b.set(yticks=y,yticklabels=['correct','opposite','single','saturated','varying input',
                            'three colors','low capture','device adapts'],title='Simulated scores and two standard errors',
      xlabel='Mean signed score')
b.invert_yaxis()
b.tick_params(axis='y',labelsize=8)
finish(fig,name)
