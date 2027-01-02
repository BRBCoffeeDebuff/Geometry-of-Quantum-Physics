"""Whole-pulse shutters vs coherent loss. Every launch has a recorded cell."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import poisson
name='shutterpair'
rng=np.random.default_rng(8402)
N=5000
cut=.01+3*np.sqrt(np.log(100)/(2*N))
p=.25
# Direct columns first, then bright and dark phase settings.
def arms(mode,q):
    if mode=='open': return [(1.,1.,1.)]
    if mode in ('fixed','chop'): return [(1.,q,q)]
    joint=q if mode=='together' else q*q
    return [(joint,1.,1.),(q-joint,1.,0.),(q-joint,0.,1.),(1-2*q+joint,0.,0.)]

def counts(source,t1,t2,eta,d,v,series):
    def f(t):
        if series:
            n=np.arange(60)
            pm=poisson.pmf(n,4) if source=='laser' else (n==int(source))
            return pm@((1-t)**n)
        return np.exp(-4*t) if source=='laser' else (1-t)**int(source)
    plus=lambda s: eta*(t1+t2+s*2*v*np.sqrt(t1*t2))/4
    h=1-d
    both_blank=h*h*f(eta*(t1+t2)/2)
    first_blank=h*f(eta*t1/2)
    second_blank=h*f(eta*t2/2)
    a=h*f(plus(1))
    b=h*f(plus(-1))
    return np.array([both_blank,second_blank-both_blank,first_blank-both_blank,
                     1-first_blank-second_blank+both_blank,1-a,1-b])
def stats(source,mode,q,eta,d,v,series=False):
    p0=counts(source,1.,1.,eta,d,v,series)
    r=sum(w*counts(source,t1,t2,eta,d,v,series) for w,t1,t2 in arms(mode,q))
    g=(r[4]-r[5])*p0[3]-r[3]
    return np.r_[r,p0[3],g]

def simulate(source,mode,q,eta,d,v,setting):
    n=rng.poisson(4.,N) if source=='laser' else np.full(N,int(source))
    rr=np.repeat(np.arange(N),n)
    tm=arms('open' if setting=='ref' else mode,q)
    choices=rng.choice(len(tm),size=N,p=[w for w,_,_ in tm])
    t1,t2=np.array([(s,t) for _,s,t in tm])[choices].T
    if mode=='chop' and setting!='ref':
        # One common gate, open during fraction q. Photon times in a uniform
        # temporal mode are iid. Both paths use the same gate at a given time.
        t1=t2=(rng.random(len(rr))<q).astype(float)
    else:
        t1,t2=t1[rr],t2[rr]
    r=rng.random(len(rr))
    if setting in ('ref','direct'):
        hit1=r<eta*t1/2
        hit2=(~hit1)&(r<eta*(t1+t2)/2)
        b=np.bincount(rr[hit2],minlength=N)>0
        b|=rng.random(N)<d
    else:
        phase=1 if setting=='bright' else -1
        amp=np.sqrt(t1)+phase*v*np.sqrt(t2)
        hit1=r<eta*(amp**2+(1-v*v)*t2)/4
    a=np.bincount(rr[hit1],minlength=N)>0
    a|=rng.random(N)<d
    return a&b if setting in ('ref','direct') else a

def table(source,mode,q,eta,d,v):
    y=stats(source,mode,q,eta,d,v)
    assert max(abs(y-stats(source,mode,q,eta,d,v,True)))<1e-10
    return dict(source=source,model=mode,p=q,eta=eta,dark=d,visibility=v,
                neither=y[0],left=y[1],right=y[2],both=y[3],bright=y[4],flipped=y[5],
                open_both=y[6],gap=y[7])
rows=[]
trials=[]
for source in ('laser','1','2'):
    for mode in ('fixed','independent','together','chop'):
        for eta,d,v in [(.75,.001,.98),(1.,0.,1.),(.75,.001,0.)]:
            args=(source,mode,p,eta,d,v)
            row=table(*args)
            rows.append(row)
            if mode in ('together','independent'): assert row['gap']<1e-12
            if eta==.75 and v==.98:
                b,f,o,c=[simulate(*args,setting=j).astype(float) for j in ('bright','flipped','ref','direct')]
                Y=(b-f)*o-c
                u,w,r,s=[row[k] for k in ('bright','flipped','open_both','both')]
                se=np.sqrt(((u+w-2*u*w)*r-((u-w)*r)**2+s*(1-s))/N)
                assert abs(Y.mean()-row['gap'])<6*se
                nerr=max(abs(j.mean()-t)/np.sqrt(t*(1-t)/N) for j,t in zip((b,f,o,c),(u,w,r,s)))
                assert nerr<6
                power=1-np.exp(-2*N*max(row['gap']-.01-cut,0)**2/9)
                trials.append(dict(source=source,mode=mode,groups=N,bright=int(sum(b)),
                    flipped=int(sum(f)),open_both=int(sum(o)),test_both=int(sum(c)),
                    expected=row['gap'],observed=Y.mean(),se=se,threshold=cut,
                    reject=int(Y.mean()>cut),power_floor=power))
save(name+'-data',rows)
save(name+'-trials',trials)
# Pulse type is an equally likely one or four photons. In the broken device
# both paths open for singles only. Reference is still unconditionally open.
controls=[]
for follow in (0,1):
    ref=np.mean([counts(j,1.,1.,1.,0.,1.,False) for j in ('1','4')],axis=0)
    z=np.mean([counts('1',1.,1.,1.,0.,1.,False),counts('4',0.,0.,1.,0.,1.,False)],axis=0) if follow else (
        ref+counts('1',0.,0.,1.,0.,1.,False))/2
    controls.append(dict(follow=follow,open_both=ref[3],both=z[3],difference=z[4]-z[5],
                         gap=(z[4]-z[5])*ref[3]-z[3]))
save(name+'-follow',controls)
sweep=[]
fig,(a,b)=figure(name,'One test for two shutters that can coordinate',(10.6,4.15))
for mode,color,label in [('fixed',blue,'Coherent loss'),('together',orange,'Shutters together'),('independent',green,'Independent shutters')]:
    rr=[table('laser',mode,q,.75,.001,.98) for q in np.linspace(0,1,101)]
    sweep+=rr
    x=[r['p'] for r in rr]
    a.plot(x,[r['bright']-r['flipped'] for r in rr],color=color,lw=2,label=label)
    b.plot(x,[r['gap'] for r in rr],color=color,lw=2)
save(name+'-sweep',sweep)
a.set(title='Phase contrast at one counter',xlabel='Mean transmission per path',ylabel='Click probability difference')
a.legend(loc='upper left',fontsize=9)
b.axhline(0,ls='--',lw=1.3,color=gray)
b.axvline(p,ls=':',color=gray)
b.set(title='Include direct coincidences',xlabel='Mean transmission per path',ylabel='Score above shutter bound')
finish(fig,name)
print(rows[0],trials[0],controls)
