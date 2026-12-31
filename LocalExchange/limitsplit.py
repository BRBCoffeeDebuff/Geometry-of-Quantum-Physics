"""Sensitivity to close colors. No use of a response rule in propagation."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom

def mix(x,d,n):
    w=x*np.exp(.08*((np.arange(n)+.5)/n-.5))
    return binom.pmf(np.arange(d+1)[:,None],d,np.cos(w/2)**2)@w/w.sum()

rows=[];checks=[];cases=[('wide',np.pi/8,7*np.pi/8),('apart',np.pi/3,2*np.pi/3),('close',np.pi/3,1.14*np.pi/3)]
for label,x,y in cases:
    lo=x*np.exp(.04);hi=y*np.exp(-.04)
    rho=np.cos((hi-lo)/2)
    for d in range(4097):
        rows.append(dict(case=label,n=d,rho=rho,split_error=.0002*d,
                         overlap_bound=rho**d,defect=.0002*d+4*rho**d))
    print(min(rows[-4097:],key=lambda t:t['defect']))
    for d in (1,4,16,32,64):
        p=np.arange(d+1)
        for n in (32,128,512,2048,8192):
            obs=np.sum(np.sqrt(mix(x,d,n)*mix(y,d,n)))
            edge=np.sum(np.sqrt(binom.pmf(p,d,np.cos(lo/2)**2)*binom.pmf(p,d,np.cos(hi/2)**2)))
            assert obs<rho**d+1.e-12 and abs(edge-rho**d)<1.e-11
            if n==8192:assert abs(obs-checks[-1]['obs'])<1.e-8
            checks.append(dict(case=label,n=n,depth=d,obs=obs,edge=edge,bound=rho**d))
save('limitsplit-data',
     [r for r in rows if r['n']<=128 or r['n']%16==0 or r['n']==round(np.log(-.0002/(4*np.log(r['rho'])))/np.log(r['rho']))])
save('limitsplit-steps',checks)
alt=[]
def cost(g):
    return (np.abs(g)**2).sum(axis=-1)+.8*np.abs(g[...,0]*g[...,1])

for gap in (.01,.001,.0001):
    for delay in (1.,2*np.pi*round(.5/gap)):
        for d in (1,4,8,64):
            for n in (16,64,256,1024,4096):
                w=np.exp(np.log1p(gap)/4*((np.arange(n)+.5)/n-.5))[:,None]*np.array([1,1+gap])
                z=np.exp(-1j*delay*w)
                plus=(1+z)/2;minus=(1-z)/2
                aff=abs(plus).prod(axis=-1)+abs(minus).prod(axis=-1)
                inp=cost(np.ones_like(w)).mean()/2
                val=1+.4*np.mean(aff**d)
                if n==64 and d<=8:
                    u=np.ones_like(w)[None]
                    for _ in range(d):u=np.concatenate(((u+z*u)/2,(u-z*u)/2))
                    assert abs(cost(u).sum(axis=0).mean()/2-val)<1.e-10
                q=cost(np.eye(2)).sum()/2
                row=dict(r=gap+1,delay=delay,depth=d,n=n,combined=inp,separate=q,
                        out=val,deficit=inp-val,per_energy=(inp-val)/w.mean())
                if n==4096:assert abs(alt[-1]['out']-val)<1.e-8
                alt.append(row)
            if d==1:print(row)
save('limitsplit-pairs',alt)
fig,(a,b)=figure('limitsplit','How much can a small conservation error conceal?',size=(10,3.95))
for (tag,x,y),c,lab in zip(cases,[green,blue,orange],['Wide gap','Separated','Close']):
    z=[r for r in rows if r['case']==tag]
    a.plot([r['n'] for r in z],[r['defect'] for r in z],color=c,label=lab)
    r=min(z,key=lambda k:k['defect'])
    a.scatter([r['n']],[r['defect']],c=c,s=15)
a.set(xscale='log',yscale='log',xlim=(1,4400),xlabel='Stages per route',ylabel='Upper bound on additivity error')
a.legend(fontsize=8,loc='lower right')
gaps=np.array([.0001,.001,.01])
for d,col in [(1,gray),(64,blue)]:
    vals=[r['deficit'] for r in alt if r['depth']==d and r['n']==4096 and r['delay']==1]
    b.plot(gaps,vals[::-1],marker='o',color=col,label=f'Delay one, {d} stage'+('s' if d>1 else ''))
b.axhline(.4,color=orange,label='Direct comparison')
b.set(xscale='log',yscale='log',xlabel='Relative frequency gap',ylabel='Discrepancy per unit action',ylim=(1e-10,2))
b.legend(loc='upper left',fontsize=8,bbox_to_anchor=(0,0.91))
finish(fig,'limitsplit')
