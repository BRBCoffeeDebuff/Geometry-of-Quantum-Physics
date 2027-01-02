"""65A. Solve a scalar dual, build optical rows, and compare actual probabilities."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import combinations

rng=np.random.default_rng(65001)
pi=np.pi


def sides(n,mode,b,weight):
    # Endpoint multiplier with lambda/2 subtracted. Infinite weight = perfect bit.
    m=n-1
    r=1/np.sqrt(n)
    d=r-1/n+mode
    h=(2*(1+r)+b)*np.eye(m)-2*np.ones((m,m))/n
    h[0,0]-=2*mode
    x=np.linalg.solve(h,np.ones(m)/n)
    z=np.sum(x)/n
    if np.isinf(weight):
        a=z-d
        ends=np.array([np.sqrt(2),0.])
    else:
        t=weight/2
        a=z-d+z*z/(np.hypot(z,t)+t)
        ends=np.array([np.hypot(z,t)+t,z])
        ends*=np.sqrt(2)/np.linalg.norm(ends)
    y=np.r_[ends[0],x*sum(ends),ends[1]]
    return a,y


def solve(n,weight):
    m=n-1
    h=2*(1+1/np.sqrt(n))*np.eye(m)-2*np.ones((m,m))/n
    h[0,0]-=2
    lo=-np.linalg.eigvalsh(h).min()
    hi=4.
    for _ in range(70):
        b=(hi+lo)/2
        sides0,sides1=[sides(n,i,b,weight) for i in range(2)]
        _,v=max([sides0,sides1],key=lambda z:z[0])
        if v[1:-1]@v[1:-1]>m:
            lo=b
        else:
            hi=b
    (a0,x),(a1,y)=[sides(n,i,b,weight) for i in range(2)]
    q0=x[1:-1]@x[1:-1]
    q1=y[1:-1]@y[1:-1]
    if abs(a0-a1)<1.e-10:
        mix=np.clip((q1-m)/(q1-q0),0.,1.)
    else:
        mix=float(a0>a1)
    value=2*max(a0,a1)+m*b
    return value,max(a0,a1),b,mix,x,y


def dual_check(n,weight,a,b):
    # Reassemble both full-window projectors, independently of the Schur calculation.
    err=1.
    for g in range(n):
        z=np.diag([a]+[b]*(n-1)+[a])
        for j in [0,1]:
            i=np.arange(n)+j
            z[np.ix_(i,i)]+=(1+1/np.sqrt(n))*np.eye(n)-np.ones((n,n))/n
            k=i[i%n==g][0]
            z[k,k]-=1
        if np.isinf(weight):
            z=z[:-1,:-1]
        else:
            z[-1,-1]+=weight
        err=min(err,np.linalg.eigvalsh(z).min())
    assert err>=-1.e-8
    return err


def build(n,w,x,y):
    phase=2*pi*np.arange(n+1)/(n+1)
    amp=np.zeros((n,2,n+1,n+1),complex)
    for g in range(n):
        v=x.copy() if g==0 else y.copy()
        v*=np.sqrt((w if g==0 else (1-w)/(n-1))/(2*(n+1)))
        if g:
            v[[1,g]]=v[[g,1]]
        for k in range(2):
            amp[g,k]=np.exp(1j*phase[:,None]*np.arange(n+1))*v
            v[[0,-1]]=v[[-1,0]]
    mat=amp.reshape(-1,n+1)
    assert abs(mat.conj().T@mat-np.eye(n+1)).max()<1.e-8
    return amp,phase


def scores(amp,theta):
    n=len(amp)
    bit=(abs(amp[:,0,:,0])**2+abs(amp[:,1,:,-1])**2).sum()/2
    j=np.arange(n)
    single=abs(amp)**2
    p=single[j,:,:,j].sum()/n
    ph=np.exp(-1j*theta[:,None]*j)
    q=(abs((amp[:,:,:,:n]*ph).sum(axis=-1)/n)**2).sum()
    return bit,p,q


def trials(name,amp,theta,sup,flag=False):
    m=200000
    n=len(amp)
    z=[]
    for start in [0,1]:
        window=np.arange(start,start+n)
        path=(abs(amp[window%n,:,:,window])**2).sum()/n
        z.append(rng.binomial(m,path)/m)
        cases=[]
        for i,j in combinations(window,2):
            for phi in pi*np.arange(4)/2:
                u=(amp[:,:,:,i]+np.exp(1j*phi)*amp[:,:,:,j])/np.sqrt(2)
                prob=(abs(u)**2).sum(axis=(0,1))
                w=1/n+2*(1-1/n)*np.cos(phi+(j-i)*theta)
                cases.append((prob,w))
        freq=rng.multinomial(m,np.ones(len(cases))/len(cases))
        z.append(sum(rng.multinomial(k,p)@w for k,(p,w) in zip(freq,cases))/m)
    chance,_,_=scores(amp,theta)
    bit=1. if flag else rng.binomial(m,min(1.,chance))/m
    test=.5*(2*bit-1)-n*(2*(1+1/np.sqrt(n))-sum(z))
    return dict(case=name,p0=z[0],q0=z[1],p1=z[2],q1=z[3],cycle=bit,score=test,
                excess=test-sup,reject=int(test>sup+.22))


def run(n,weight):
    val,a,b,mix,x,y=solve(n,weight)
    ev=dual_check(n,weight,a,b)
    amp,t=build(n,mix,x,y)
    bit,p,q=scores(amp,t)
    deficit=2*(1+1/np.sqrt(n)-p-q)
    check=-n*deficit if np.isinf(weight) else weight*(2*bit-2)-n*deficit
    assert abs(check-val)<1.e-8
    stat=dict(n=n,weight=weight,cycle=bit,p=p,q=q,deficit=deficit,
              elementary=(1/np.sqrt(n)-1/n)/n*(1-2*np.sqrt(max(0,bit*(1-bit)))),
              multiplier=a,middle=b,mixture=mix,dual=val,least_eigenvalue=ev,gap=val-check)
    return stat,amp,t


data=[]
for n in [2,3,4,5,8,12]:
    for weight in [0.,.05,.25,.5,1.,3.,10.,np.inf]:
        data.append(run(n,weight)[0])
save('cycledate-data',data)
opt,amp,t=run(4,.5)
sup=opt['dual']+.5
draws=[trials('optical',amp,t,sup)]
for name,weight in [('blind',0),('perfect',np.inf),('switch',0)]:
    _,amp,t=run(4,weight)
    draws.append(trials(name,amp,t,sup,flag=name=='switch'))
save('cycledate-trials',draws)
curve=[run(4,v)[0] for v in np.r_[0,np.geomspace(.001,1.e2,80),np.inf]]
save('cycledate-curve',curve)
fig,(a,b)=figure('cycledate','The cost of telling two visits to the same clock position apart')
p=[z['cycle'] for z in curve]
a.plot(p,[z['deficit'] for z in curve],color=blue,lw=2,label='Sharp minimum')
a.plot(p,[z['elementary'] for z in curve],color=orange,ls='--',lw=2,label='Two-path estimate')
a.scatter(opt['cycle'],opt['deficit'],color=green,zorder=3,label='Tested slope')
a.set(xlabel='Chance of naming the visit',ylabel='Lost score across two windows')
a.legend(fontsize=8)
b.plot(p,[z['p'] for z in curve],color=blue,lw=2,label='Date modulo four')
b.plot(p,[z['q'] for z in curve],color=green,lw=2,label='Phase score')
b.set(xlabel='Chance of naming the visit',ylabel='Score within each window')
b.legend(fontsize=8)
finish(fig,'cycledate')
