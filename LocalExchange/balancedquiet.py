"""Calorimetric generating function times silence on the opposite port."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import comb
name='balancedquiet'
rng=np.random.default_rng(71022)
s=np.log(2)
dark=.02
mix=(.5-2**(-1.9))/(2**(-.1)-2**(-1.9))
# Fock or Poisson groups: model, number (or mean), color, action, calorimeter efficiency.
def fixed(n,j=1.):
    return [('F',n,1.,j,.9)]
def coherent(n,j=1.):
    return [('P',n,1.,j,.9)]

def law(case,t):
    if case=='variable':
        return [(.5,fixed(2,.1)),(.5,fixed(2,1.9))]
    if case=='intensity':
        return [(.3,coherent(.06)),(.7,coherent(5.5))]
    if case=='colors':
        return [(.35,[('P',.1,.48,1.,.82),('P',4.1,1.8,1.,.62)]),
                (.65,[('F',3,.48,1.,.82),('F',1,1.8,1.,.62)])]
    if case=='hidden_one':
        return [(mix,fixed(1,.1)),(1-mix,fixed(1,1.9))]
    if case=='opposite':
        return [(1.,fixed(1,.1)+fixed(1,1.9))]
    if case=='after':
        return [(1.,fixed(5 if t==.5 else 0))]
    if case=='unequal':
        return [(.26,coherent(.3,1.9)),(.74,coherent(4.6,.1))]
    return [(1.,fixed(2))]

def efficiency(case,omega,eta):
    return .70 if case=='mismatch' else eta*(1-np.exp(-s*omega))

def theory(case,t):
    answer=0.
    for weight,groups in law(case,t):
        z=1-dark
        for mode,n,w,j,eta in groups:
            missing=t*eta*(1-np.exp(-s*w*j))+(1-t)*efficiency(case,w,eta)
            z*=(1-missing)**n if mode=='F' else np.exp(-n*missing)
        answer+=weight*z
    return answer

def sample(case,n):
    split=rng.choice([0.,.5,1.],p=[.25,.5,.25],size=n)
    random_label=rng.random(n)
    energy=np.zeros(n)
    silent=rng.random(n)>=dark
    for t in [0.,.5,1.]:
        left=0.
        for weight,groups in law(case,t):
            mask=(split==t)&(random_label>=left)&(random_label<left+weight)
            left+=weight
            for mode,m,w,j,eta in groups:
                photons=rng.poisson(m,mask.sum()) if mode=='P' else np.full(mask.sum(),m)
                calor=rng.binomial(photons,t)
                delivered=rng.binomial(calor,eta)
                counted=rng.binomial(photons-calor,efficiency(case,w,eta))
                energy[mask]+=delivered*w*j
                silent[mask]&=counted==0
    y=silent*np.exp(-s*energy)
    return np.where(split==.5,-1.,1.)*(y-.5)

def fock(n,j,t):
    # Independent path occupation probabilities from the lossless splitter amplitudes.
    val=0.
    for m in range(n+1):
        amp=np.sqrt(comb(n,m)*t**m*(1-t)**(n-m))
        for k in range(m+1):
            p=comb(m,k)*.9**k*.1**(m-k)
            val+=amp**2*p*np.exp(-s*j*k)*.55**(n-m)
    return val*(1-dark)

check=[]
for n in (0,1,2,5):
    for j in (.1,1.,1.9):
        for t in (0.,.11,.5,.93,1.):
            exact=(1-dark)*(1-.45*(1-t)-.9*t*(1-np.exp(-s*j)))**n
            val=fock(n,j,t)
            assert abs(val-exact)<1e-10
            check.append(dict(n=n,action=j,t=t,direct=val,predicted=exact,err=abs(val-exact)))
save(name+'-fock',check)
data=[]
trials=[]
for case in ['fixed','variable','intensity','colors','mismatch','opposite','hidden_one','after','unequal']:
    lo,mid,hi=[theory(case,t) for t in (0,.5,1)]
    expected=(lo+hi-2*mid)/4
    if case in ('fixed','intensity','colors','hidden_one'):
        assert abs(expected)<1e-12 and abs(lo-hi)<1e-12
    if case=='opposite':
        assert expected<0
    data.append(dict(case=case,left=lo,middle=mid,right=hi,score=expected))
    for n in [24000,240000]:
        x=sample(case,n)
        se=x.std(ddof=1)/np.sqrt(n)
        assert abs(x.mean()-expected)<5*se+1e-10
        risk=np.exp(-2*n*max(abs(expected-.006)-.001,0)**2)
        if n==240000 and case in ('fixed','variable'):
            assert risk<.001 and (case=='fixed' or expected>.006)
        trials.append(dict(case=case,n=n,expected=expected,sample=x.mean(),se=se,
                           risk=risk if case in ('fixed','variable') else None))
save(name+'-data',data)
save(name+'-trials',trials)

fig,(a,b)=figure(name,'The split changes, the source need not be stable',(11,4.5))
t=np.linspace(0,1,121)
for key,col,label in [('fixed',blue,'target, two photons'),('variable',orange,'varying action, two photons'),
                      ('intensity',green,'target, drifting brightness'),('hidden_one',gray,'hidden change, one photon')]:
    a.plot(t,[theory(key,u) for u in t],color=col,label=label)
a.set(xlabel='Fraction sent to the energy meter',ylabel='Mean joint reading',title='Only curvature contributes to the score')
a.legend(fontsize=8,loc='upper left',bbox_to_anchor=(0,.91))
sub=[0,1,2,3,4,5,6,8]
yy=np.arange(len(sub))
b.barh(yy,[data[i]['score'] for i in sub],color=blue,alpha=.68)
b.errorbar([trials[2*i+1]['sample'] for i in sub],yy,xerr=[2*trials[2*i+1]['se'] for i in sub],
           fmt='.',color=orange,capsize=3)
b.axvline(.006,color=gray,ls=':')
b.set(yticks=yy,yticklabels=['fixed','variable','brightness','two colors','bad counter',
                            'opposite shifts','one photon','unequal'],xlabel='Mean signed score',
      title='The switch test and its failure cases')
b.invert_yaxis()
b.tick_params(axis='y',labelsize=8)
finish(fig,name)
