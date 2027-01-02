"""One incident field, independent arms and counts from detector multiplication."""
from common import np,save,figure,finish,blue,orange,gray,green
from scipy.stats import poisson,binom
rng=np.random.default_rng(63026)
K=20
def fractions(name,tau,n):
    x=(np.arange(n)+.5)/n
    if name=='flat':
        w=(np.array([[1.],[2.]])*np.pi/3)*np.exp(.08*(x-.5))
        dw=w*(.08/n)
        z=np.ones_like(w,dtype=complex)
    else:
        w=.85+2*x
        dw=np.full_like(w,2/n)
        z=(1+x)*np.exp(3j*w*w)
    arm=z/np.sqrt(2)
    delayed=arm*np.exp(-1j*tau*w)
    v=np.stack([arm+delayed,arm-delayed])/np.sqrt(2)
    weights=abs(v)**2*dw/w
    return weights.reshape(2,-1).sum(axis=1)/np.sum(abs(z)**2*dw/w)
def conditional(A,rate,b,clip):
    # Sum over the number of primary events, each with at most one extra.
    n=np.arange(K+1)
    a=binom.pmf(n[None,:]-n[:,None],n[:,None],b).T@poisson.pmf(n,A*rate)
    if clip:a[1:]=0.;a[1]=1-a[0]
    return a
def recurrence(A,rate,b):
    p=np.zeros(K+1);p[0]=np.exp(-A*rate)
    for i in range(1,K+1):
        p[i]=A*rate*((1-b)*p[i-1]+2*b*p[i-2])/i
    return p
def draw(A,rate,b,clip):
    n=rng.poisson(A*rate,20000)
    c=n+rng.binomial(n,b)
    return np.minimum(c,1) if clip else c
models=[('single',1,0,False),('extra',1,.3,False),('same_mean',1/1.3,.3,False),('clipped',1,0,True)]
data=[];steps=[];samples=[];display=[]
for name,tau in [('flat',1.),('ramp',.4)]:
    last=0.
    for n in (8,32,128,512,2048,8192):
        a=fractions(name,tau,n)
        assert abs(a.sum()-1)<1.e-12
        steps.append(dict(name=name,n=n,tau=tau,plus=a[0],change=abs(a[0]-last) if n>8 else 0))
        last=a[0]
    assert steps[-1]['change']<1.e-7
    for A in (1.,.2,2.,4.):
        for label,r,b,clip in models:
            p=conditional(A,r,b,clip)
            s=np.convolve(*[conditional(A*t,r,b,clip) for t in a])[:K+1]
            if not clip:assert np.max(abs(np.r_[p-recurrence(A,r,b),s-p]))<1.e-9
            if clip:assert s[2]>1.e-6
            for j,(u,v) in enumerate(zip(np.r_[p,max(0,1-p.sum())],np.r_[s,max(0,1-s.sum())])):
                data.append(dict(name=name,A=A,model=label,count=j if j<=K else 'over',input=u,arms=v))
            if name=='flat' and A==1.:
                display.append((label,p,s))
                for case,obs,th in [('input',draw(A,r,b,clip),p),('arms',sum(draw(t*A,r,b,clip) for t in a),s)]:
                    samples.append(dict(model=label,case=case,trials=len(obs),none=int(sum(obs==0)),
                                        singles=int(sum(obs==1)),p0=th[0],p1=th[1],
                                        max_error=max(abs(np.mean(obs==j)-th[j]) for j in (0,1))))
save('clusters-data',data);save('clusters-steps',steps);save('clusters-trials',samples)
fig,(a,b)=figure('clusters','Which detectors pass the same delay test?',size=(10,3.9))
for (label,p,s),color,text in zip(display,[blue,orange,green,gray],['Single','30% doubles','Doubles, same mean','Saturates at one']):
    a.plot(range(7),p[:7],marker='o',color=color,label=text)
    print(label,p[:3],s[:3])
a.set(xlabel='Number of reports before splitting',ylabel='Probability at unit action',xticks=range(7))
a.legend(fontsize=8)
x=np.arange(4)
b.bar(x-.18,[p[1] for _,p,s in display],width=.36,color=blue,label='One meter')
b.bar(x+.18,[s[1] for _,p,s in display],width=.36,color=orange,label='Sum of two meters')
b.set(xticks=x,xticklabels=['Single','30% doubles','Same mean','Saturates'],ylabel='Probability of one report',ylim=(0,.78))
b.legend(fontsize=8,ncol=2,loc='upper center')
finish(fig,'clusters')
