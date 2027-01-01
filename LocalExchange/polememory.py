"""Direct conditional caps, independent angle integration and forward controls."""
from common import np,save,figure,finish,blue,orange,green,gray

name='polememory'
rng=np.random.default_rng(79025)
n=160000
settings=[.5,.25,.1,.04,.01,.003,.001,.0001,.00001,.000001,.0000001,.00000001]
cases=[('inside',.25,.6,1.),('tangent',.25,.5,.5),('outside',.25,.4,0.),
       ('balanced',.5,0.,.5)]

def sphere(p,count):
    v=p*rng.random(count)
    a=2*np.pi*rng.random(count)
    b=2*np.sqrt(v*(1-v))
    return np.array([b*np.cos(a),b*np.sin(a),1-2*v])

def integrate(q,h,p,res):
    v=p*(np.arange(res)+.5)/res
    c=((1-2*q-h)+2*h*v)/(2*np.sqrt((1-h*h)*v*(1-v)))
    return np.mean(np.arccos(c.clip(-1,1)))/np.pi

rows=[]
words=[]
control=[]
for p in settings:
    x,y,z=sphere(p,n)
    for mode,q,h,limit in cases:
        expected=integrate(q,h,p,131072)
        coarse=integrate(q,h,p,16384)
        estimate=np.mean(np.sqrt(1-h*h)*x+h*z>=1-2*q)
        assert abs(expected-coarse)<.0001 and abs(estimate-expected)<.009
        rows.append(dict(mode=mode,q=q,h=h,p=p,limit=limit,integral=expected,
                         coarse=coarse,conditional=estimate,draws=n,
                         joint=p*expected,ideal_joint=p*q))
    for tag,axes in [('cycle2',[x,y]),('cycle3',[z,x,y]),
                     ('sectors',[x,.5*x+np.sqrt(.75)*y,-.5*x+np.sqrt(.75)*y])]:
        index=np.zeros(n,dtype=int)
        for axis in axes:
            index=2*index+(axis>0)
        m=2**len(axes)
        counts=np.bincount(index,minlength=m)
        theory={'cycle2':np.ones(4)/4,'cycle3':np.r_[np.zeros(4),np.ones(4)/4],
                'sectors':np.array([1,1,0,1,1,0,1,1])/6}[tag]
        assert abs(counts/n-theory).max()<.009
        for i,(k,f) in enumerate(zip(counts,theory)):
            words.append(dict(control=tag,p=p,word='b'+format(i,'0%db'%len(axes)),
                              count=k,draws=n,frequency=k/n,exact=f,ideal=1/m,
                              tv_sample=.5*abs(counts/n-1/m).sum(),
                              tv_exact=.5*abs(theory-1/m).sum()))

# Direct forward launches, no filtering. Cyclic rotation (x,y,z) -> (z,x,y).
n2=400000
x,y,z=sphere(1,n2)
r,f=rng.random((2,n2))
init=r.copy(),f.copy()
aa=np.zeros(n2,dtype=int)
bb=aa.copy()
probability=np.ones(n2)
splits=[.25,.7,.5,.17]
for q in splits:
    aa=2*aa+(z>=1-2*q)
    x,y,z=z,x,y
    t=1-q
    high=r>=t
    bb=2*bb+high
    probability*=np.where(high,q,t)
    r,f=np.where(high,(r-t)/q,r/t),np.where(high,t+q*f,t*f)
for q in reversed(splits):
    t=1-q
    high=f>=t
    r,f=np.where(high,t+q*r,t*r),np.where(high,(f-t)/q,f/t)
err=max(abs(r-init[0]).max(),abs(f-init[1]).max())
assert err<1e-12
for i in range(16):
    bits=[(i>>j)&1 for j in [3,2,1,0]]
    prob=np.prod([q if b else 1-q for q,b in zip(splits,bits)])
    both=(min(splits[0],splits[3]) if bits[0] else max(splits[3]-splits[0],0.))
    if not bits[3]:
        both=(splits[0] if bits[0] else 1-splits[0])-both
    wrong=both*(splits[1] if bits[1] else 1-splits[1])*.5
    # Integrate the Y threshold at fixed Z. X has independent sign only.
    lo=max([0.]+[1-splits[j] for j in (0,3) if bits[j]])
    hi=min([1.]+[1-splits[j] for j in (0,3) if not bits[j]])
    def band(m):
        if lo>=hi:
            return 0.
        v=lo+(hi-lo)*(np.arange(m)+.5)/m
        cutoff=(1-2*splits[1])/(2*np.sqrt(v*(1-v)))
        plus=np.arccos(cutoff.clip(-1,1)).mean()/np.pi
        return .5*(hi-lo)*(plus if bits[1] else 1-plus)
    cyclic=band(131072)
    assert abs(band(16384)-cyclic)<.0001
    a,b=np.mean(aa==i),np.mean(bb==i)
    assert abs(b-prob)<.009 and abs(a-cyclic)<.009
    assert np.max(abs(probability[bb==i]-prob))<1e-14
    control.append(dict(word='b'+format(i,'04b'),draws=n2,cycle=a,cycle_integral=cyclic,wrong_product=wrong,
                        baker=b,independent=prob,round_trip_error=err))
save(name+'-data',rows)
save(name+'-trials',words)
save(name+'-control',control)
fig,(a,b)=figure(name,'What the rare second output remembers',(10.3,4.1))
for (mode,q,h,limit),col in zip(cases[:3],[blue,green,orange]):
    pts=[r for r in rows if r['mode']==mode]
    a.semilogx(settings,[r['integral'] for r in pts],color=col,label=mode)
    a.scatter(settings,[r['conditional'] for r in pts],color=col,s=10)
a.axhline(.25,ls='--',color=gray,label='independent')
a.set(xlabel='Second A probability  p  (rarer to the right)',ylabel='First A fraction among second A',ylim=(-.04,1.05))
a.invert_xaxis()
a.legend(ncol=2,fontsize=8,loc='upper center',bbox_to_anchor=(.55,.91))
v=[r for r in words if r['control']=='sectors' and r['p']==.01]
b.bar([r['word'][1:] for r in v],[r['frequency'] for r in v],color=blue,width=.64)
b.axhline(.125,ls='--',color=gray,label='independent')
b.set(xlabel='Three earlier balanced labels  (1 = A)',ylabel='Fraction among final A,  p = .01',ylim=(0,.21))
b.legend(loc='upper right',fontsize=9)
finish(fig,name)
print(max(abs(r['integral']-r['coarse']) for r in rows),max(abs(r['integral']-r['conditional']) for r in rows),max(abs(r['frequency']-r['exact']) for r in words))
