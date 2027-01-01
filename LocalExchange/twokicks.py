"""Thermal oscillator analogue of two unitary excitations. No wedge is simulated."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import binom
from functools import lru_cache
name='twokicks'
rng=np.random.default_rng(71019)
beta=2.
s=.45
C=1/np.tanh(beta/2)
cases={'fixed':[(1.,1.)],'shared':[(.5,.5),(1.5,.5)],'zero':[(0.,.5),(2.,.5)],
       'compensated':[(.5,.5),(1.5,.5)],'unequal':[(.4,.25),(1.2,.75)]}

@lru_cache(None)
def oscillator(n,v,drive,correct):
    levels=np.arange(n)
    probs=np.exp(-beta*levels)
    probs/=probs.sum()
    a=np.diag(np.sqrt(levels[1:]),1)
    x=np.sqrt(v)*(a+a.T)
    gate=s*x if drive=='linear' else s*(x@x)/(2*np.sqrt(C))
    if correct and drive=='quadratic':
        gate/=np.sqrt(v)
    u=expm(1j*gate)
    rho=(u*probs)@u.conj().T
    dn=np.real(np.dot(np.diag(rho)-probs,levels))
    # U maps the reference eigenbasis to that of the excited state.
    weights=abs(u)**2*probs
    logp=np.log(probs)
    entropy=np.sum(weights*(logp[None,:]-logp[:,None]))
    assert abs(entropy-beta*dn)<1e-9
    delta=levels[:,None]-levels
    grouped=np.bincount((delta+n-1).ravel(),weights=weights.ravel(),minlength=2*n-1)
    return dn,entropy,grouped/grouped.sum()

rows=[]
dist={}
for n in [10,50,160]:
    for case,law in cases.items():
        for drive in ['linear','quadratic']:
            order=1 if drive=='linear' or case=='compensated' else 2
            g=e=rel=0.
            support=[]
            for v,w in law:
                dn,entropy,probs=oscillator(n,v,drive,case=='compensated')
                g+=w*dn/s**2
                rel+=w*entropy/(beta*s**2)
                e+=w*v*dn/s**2
                support.extend((k/s**2,v*k/s**2,w*p) for k,p in zip(range(1-n,n),probs))
            gt=sum(w*v**order for v,w in law)
            et=sum(w*v**(order+1) for v,w in law)
            err=max(abs(g-gt),abs(e-et),abs(rel-gt))
            if n==160:
                assert err<1e-8
                dist[case,drive]=np.array(support).T
            rows.append(dict(n=n,case=case,drive=drive,generator=g,entropy_scaled=rel,
                             energy=e,conversion=e/g,nominal=et/gt,err=err))
save(name+'-data',rows)
trials=[]
for case in ['fixed','shared']:
    for n in [2000,200000]:
        ratios=[]
        sd=[]
        for drive in ['linear','quadratic']:
            gen,en,p=dist[case,drive]
            p=p/p.sum()
            mean=p@gen
            ratio=p@en/mean
            sdg=np.sqrt(p@(gen-mean)**2)
            sdr=np.sqrt(p@(en-ratio*gen)**2)
            assert sdg<8 and sdr<4 and mean>=.9
            sd.extend([sdg,sdr])
            counts=rng.multinomial(n,p,size=31)
            means=counts@gen
            ratios.append(np.median(np.divide(counts@en,means,out=np.zeros(31),where=means!=0)))
        trials.append(dict(case=case,block=n,median_linear=ratios[0],median_quadratic=ratios[1],
                           difference=ratios[1]-ratios[0],max_gen_sd=max(sd[::2]),
                           max_residual_sd=max(sd[1::2])))
save(name+'-trials',trials)
risk=[]
for n in [2000,200000]:
    denom=64/(n*(.90-.005-.8)**2)
    residual=16/(n*(.035*.8-.005)**2)
    bad=min(1.,denom+residual)
    total=min(1.,2*binom.sf(15,31,bad))
    if n==200000:
        assert total<.001
    risk.append(dict(block=n,denom=denom,residual=residual,one_block=bad,two_medians=total))
save(name+'-risk',risk)
fig,(a,b)=figure(name,'Two ways to drive the same wave',(11,4.5))
x=np.arange(len(cases))
for d,col,dx in [('linear',blue,-.18),('quadratic',orange,.18)]:
    y=[r['conversion'] for r in rows if r['n']==160 and r['drive']==d]
    a.bar(x+dx,y,width=.36,color=col,label=d)
a.set(xticks=x,xticklabels=['fixed','shared','zero flag','adjusted','unequal'],
      ylabel='Energy per generator unit',title='Agreement can have two causes',ylim=(0,2.35))
a.tick_params(axis='x',labelsize=8)
a.legend(fontsize=8,ncol=2,loc='upper center')
t=np.linspace(0,1,250)
b.plot(t,1+t*t,color=blue,label='linear')
b.plot(t,(1+3*t*t)/(1+t*t),color=orange,label='quadratic')
b.scatter([.5,.5],[1.25,1.4],color=[blue,orange])
b.set(xlabel='Equal chances of scales 1 minus or plus x',ylabel='Energy per generator unit',
      title='A gap that closes when one scale is zero')
b.legend()
finish(fig,name)
