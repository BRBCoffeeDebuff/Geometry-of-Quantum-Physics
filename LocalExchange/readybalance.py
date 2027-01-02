"""90Y. Energy present at the choice and a later sole payment."""
from common import np, save, figure, finish, blue, green, gray, orange
from scipy.optimize import linprog

rng = np.random.default_rng(90025)
name = 'readybalance'
rows = []
for n in [2,3,4,6,8]:
    q = (np.arange(n)+.5)/n
    for i in range(n+1):
        for j in range(n+1):
            r,s = i/n,j/n
            a,b = q>r,q<s
            # LP independently chooses none, A or B at each split.
            ok = np.array([np.ones(n,bool),a,b]).T
            f = (.5*(a.astype(float)+1-b.astype(float)))
            reward = np.array([0*q,1+2*(1-f),1+2*f]).T
            lp = linprog(-reward.ravel()/n, A_eq=np.repeat(np.eye(n),3,axis=1),
                         b_eq=np.ones(n), bounds=list(zip(np.zeros(3*n),ok.ravel().astype(int))))
            assert lp.success and abs(-lp.fun-(1-r+s))<1e-8
            rows.append(dict(cells=n,r=r,s=s,capacity=1-r+s,lp=-lp.fun,
                             gap=max(0,r-s),overlap=max(0,s-r)))
save(name+'-data',rows)
checks=[]
for n in [6,8,19,43,97]:
    q=(np.arange(n)+.5)/n
    H=q[None,:]>np.arange(n+1)[:,None]/n
    for test in range(170):
        r,s=rng.integers(n+1,size=2)
        A=H[r]&(rng.random(n)<.8)
        B=~H[s]&(rng.random(n)<.9)&~A
        dist=(A!=H).mean(axis=1)+(B==H).mean(axis=1)
        h=np.argmin(dist)
        K=1+(s-r)/n
        M=A.mean()+B.mean()
        error=(np.sum(A&~H[s])+np.sum(B&H[r]))/(2*n)
        assert 2*error+M<=K+1e-8
        assert (abs(r-h)+abs(s-h))/n<=K-M+dist[h]+1e-8
        checks.append(dict(n=n,trial=test,capacity=K,sole=M,wrong=error,cut_distance=dist[h],
                           reserve_distance=(abs(r-h)+abs(s-h))/n))
save(name+'-checks',checks)
power=[]
n=2000
cut=.04+5*np.sqrt(np.log(200)/(2*n))
for tag,vacuum,extra,eta in [('clean',0,0,1),('typical',.03,.01,.9),('weaker',.03,.01,.8),
                            ('half',0,0,.5),('sensitive',.03,.01,.98)]:
    sole=(1-vacuum-extra)*eta+2*extra*eta*(1-eta)
    # Blank, correct sole, wrong sole. The first balance is uniform.
    p=np.array([1-sole,sole*2/3,sole/3])
    sample=rng.multinomial(n,p,size=20000)
    scores=sample@np.array([-1,0,2])/n
    photons=rng.choice(3,p=[vacuum,1-vacuum-extra,extra],size=350000)
    q=rng.random(len(photons))
    R=rng.random(len(q))
    a,b=np.zeros((2,len(q)),int)
    for j in range(2):
        got=(photons>j)&(rng.random(len(q))<eta)
        left=rng.random(len(q))<q
        a+=got&left
        b+=got&~left
    valid=(a+b)==1
    w=valid&((a==1)!=(q+R>=1))
    obs=valid.astype(float)+2*w-1
    power.append(dict(case=tag,eta=eta,vacuum=vacuum,extra=extra,sole=sole,wrong=sole/3,
                      score=5*sole/3-1,mc=obs.mean(),se=obs.std()/np.sqrt(len(q)),
                      cutoff=cut,power=np.mean(scores>cut)))
save(name+'-power',power)
control=[]
for kind in ['ideal','extra','short','setting_leak','outside_supply']:
    r,q = rng.random((2,300000))
    s = r.copy()
    if kind=='extra':
        s = np.minimum(r+.2,1)
    if kind=='short':
        s = np.maximum(r-.2,0)
    if kind=='setting_leak':
        r = s = q-.00001*q
        s = np.zeros_like(q)
    a,b=q>=r,q<=s
    pick_first=rng.random(len(q))<.5
    expected=np.where(pick_first,a,~b)
    valid=a|b
    left=a
    if kind=='outside_supply':
        valid=np.ones_like(a)
        left=(rng.random(len(q))<q)
    error=valid&(left!=expected)
    score=valid.astype(float)+2*error-(1-r+s)
    control.append(dict(case=kind,reserve=(1-r+s).mean(),sole=valid.mean(),wrong=error.mean(),
                        score=score.mean(),se=score.std()/np.sqrt(len(q))))
save(name+'-control',control)
fig,(ax,bx)=figure(name,'When do two starting balances agree on the answer?',(10.5,3.8))
for j,(r,s) in enumerate([(.38,.38),(.32,.56),(.64,.44)]):
    ax.plot([0,s],[j-.07]*2,lw=7,color=orange,solid_capstyle='butt',label='B can pay' if not j else None)
    ax.plot([r,1],[j+.07]*2,lw=7,color=blue,solid_capstyle='butt',label='A can pay' if not j else None)
ax.set(yticks=[0,1,2],yticklabels=['Exact','Overlap','Gap'],ylim=(-.4,2.65),xlabel='Fraction delivered to A')
ax.legend(loc='upper center',ncol=2,fontsize=8)
q=np.linspace(0,1,201)
bx.plot(q,5*q/3-1,color=green,label='Independent recorded balance')
bx.axhline(0,color=blue,label='Wave limit')
bx.axhline(cut,ls='--',color=orange,label='Decision level')
bx.set(xlabel='Probability of one paid load',ylabel='Expected score')
bx.legend(fontsize=8,loc='upper left')
finish(fig,name)
