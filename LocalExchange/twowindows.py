"""Geometric calibration, independent sphere slices and unconditional counts."""
from common import np,save,figure,finish,blue,orange,green,gray

name='twowindows'
rng=np.random.default_rng(79026)
R=.08
radii=[R,R/4]
m=360000

def disk(t):
    t=np.clip(t,-1.,1.)
    return .5+(np.arcsin(t)+t*np.sqrt(1-t*t))/np.pi

def slice_prob(r,h,K,n):
    # Uniform sphere has normalized area dx dtheta / (4 pi).
    z0=1-2*r*r
    xmax=np.sqrt(1-z0*z0)
    x=(2*(np.arange(n)+.5)/n-1)*xmax
    rad=np.sqrt(1-x*x)
    a=np.arccos((z0/rad).clip(-1,1))
    b=np.arccos(((.5-np.sqrt(1-h*h)*x)/(h*rad)).clip(-1,1))
    shift=(K*x+np.pi)%(2*np.pi)-np.pi
    total=np.zeros_like(x)
    for j in (-1,0,1):
        center=2*j*np.pi-shift
        total+=np.maximum(0,np.minimum(a,center+b)-np.maximum(-a,center-b))
    return total.mean()*2*xmax/(4*np.pi*r*r)

def cap(r):
    u=r*r*rng.random(m)
    f=2*np.pi*rng.random(m)
    v=2*np.sqrt(u*(1-u))
    return v*np.cos(f),v*np.sin(f),1-2*u

rows=[]
tests=[]
for r in radii:
    x,y,z=cap(r)
    for h,K in [(h,0) for h in np.linspace(.43,.55,25)]+[(np.sqrt(.5),10000)]:
        oldz=np.sqrt(1-h*h)*x+h*(z*np.cos(K*x)-y*np.sin(K*x))
        freq=np.mean(oldz>=.5)
        a=2**(18 if K else 14)
        coarse,mid,val=[slice_prob(r,h,K,a*j) for j in (1,2,4)]
        assert max(abs(mid-coarse),abs(val-mid))<.001 and abs(freq-val)<.006
        if not K:
            d=(h-.5)/(2*np.sqrt(1-h*h))
            k=h/np.sqrt(1-h*h)+R/(1+np.sqrt(1-R*R))
            lo,hi=disk(d/r-k*r),disk(d/r+k*r)
            assert k*R<=.07 and lo-1e-6<=val<=hi+1e-6
        else:
            d=k=lo=hi=''
        rows.append(dict(radius=r,p=r*r,height=h,twist=K,samples=m,sampled=freq,
                         n=4*a,coarse=coarse,mid=mid,fine=val,d=d,k=k,lower=lo,upper=hi,
                         joint=val*r*r,score_mean=(val-.25)*r*r))

pairs=list(zip(rows[:26],rows[26:]))
assert all(o['fine']>=.34 or i['fine']<=.16 for o,i in pairs[:-1])
assert disk(-.245)>.34 and disk(-.6825)<.16
for j,(o,i) in enumerate(pairs):
    assert o['height']==i['height']
    tests.append(dict(height=o['height'],twist=o['twist'],outer=o['fine'],inner=i['fine'],
                      outer_margin=o['fine']-.34,inner_margin=.16-i['fine'],
                      satisfies_either=int(o['fine']>=.34 or i['fine']<=.16)))
print('worst refinement',max(abs(row['fine']-row['mid']) for row in rows),
      'worst sampling',max(abs(row['fine']-row['sampled']) for row in rows))
print('corners',disk(-.245),disk(-.6825),'twist',tests[-1])
trials=[]
reps=20000
scenarios=[('fresh',.25,.25),('fresh_adverse',.255,.245),
           ('outer_limit_adverse',.335,.25),('inner_limit_adverse',.25,.165),
           ('twist',tests[-1]['outer'],tests[-1]['inner'])]
for tag,outer,inner in scenarios:
    passes=[]
    for r,c in zip(radii,[outer,inner]):
        p=r*r
        n=int(np.ceil(8000/p))
        joint,other,first_only,neither=rng.multinomial(
            n,[p*c,p*(1-c),.25-p*c,.75-p*(1-c)],size=reps).T
        assert np.all(joint+other+first_only+neither==n)
        statistic=(.75*joint-.25*other)/(n*p)
        passes.append(statistic<.045 if r==R else statistic>-.045)
        trials.append(dict(case=tag,radius=r,p=p,n=n,replicates=reps,first_in_last=c,
                           expected_scaled=c-.25,mean_scaled=statistic.mean(),
                           sd_scaled=statistic.std(),one_condition=passes[-1].mean()))
    for row in trials[-2:]:
        row['both_conditions']=(passes[0]&passes[1]).mean()
save(name+'-data',rows)
save(name+'-control',tests)
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Two windows test the same unknown reset',(10.3,4.1))
v=np.linspace(-.48,.22,501)
a.plot(v,disk(v-.07),color=blue,label='large window, lower bound')
a.plot(v,disk(4*v+.0175),color=orange,label='small window, upper bound')
a.axvline(-.175,ls=':',color=gray)
a.axhline(.25,ls='--',color=green,label='independent')
a.set(xlabel='Signed offset divided by large radius',ylabel='Earlier A fraction',ylim=(-.03,1.05))
a.legend(loc='upper left',fontsize=8)
b.fill_between([0,.34],[.16,.16],[1,1],color='#f8e0d4',label='excluded with calibration')
b.plot([t['outer'] for t in tests[:-1]],[t['inner'] for t in tests[:-1]],
       'o-',ms=4,color=blue,label='rotations')
b.scatter([.25],[.25],marker='o',s=130,facecolor='none',edgecolor=green,label='independent')
b.scatter([outer],[inner],marker='+',s=70,color=orange,label='strong twist')
b.set(xlim=(0,.76),ylim=(-.03,1.05),xlabel='Large window fraction',ylabel='Small window fraction')
b.legend(loc='upper left',fontsize=8)
finish(fig,name)
