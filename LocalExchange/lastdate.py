"""64Z. Leave out the end-to-end pair and forecast its corrected phase."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import combinations

rng=np.random.default_rng(64026)
pi=np.pi
size=100000


def matrix(n,beta,L=None):
    if L is None:
        L=n+1
    theta=2*pi*np.arange(L)/L
    j=np.arange(n+1)
    r=1/np.sqrt(n)
    c=((np.arange(n)[:,None]==j%n)+r)/np.sqrt(2+2*r)
    u=c[None,:,:]*np.exp(1j*theta[:,None,None]*j)/np.sqrt(L)
    u[:,0,0]*=np.exp(1j*beta)
    u[:,0,n]*=np.exp(-1j*beta)
    return u,theta


def projection(u,theta,cols):
    n=u.shape[1]
    v=u[:,:,cols]
    p=abs(v[:,cols%n,np.arange(n)])**2
    q=abs(np.sum(v*np.exp(-1j*theta[:,None,None]*cols),axis=2)/n)**2
    return p.sum()/n,q.sum()


def signals(u,theta,cols,outer=False,shift=0):
    n=u.shape[1]
    prob=[]
    weights=[]
    for i,j in combinations(cols,2):
        for k in range(4):
            phi=k*pi/2
            amp=(u[:,:,i]+np.exp(1j*phi)*u[:,:,j])/np.sqrt(2)
            prob.append((abs(amp)**2).sum(axis=1))
            z=2*np.cos(phi+(j-i)*(theta+shift))
            weights.append(z if outer else 1/n+(1-1/n)*z)
    p,w=np.array(prob),np.array(weights)
    assert abs(p.sum(axis=1)-1).max()<1.e-11
    return p,w


def draw(p,w):
    k=rng.integers(len(p),size=size)
    l=(p[k].cumsum(axis=1)<rng.random((size,1))).sum(axis=1)
    return w[k,l].mean()


rows,trials,broken=[],[],[]
for n in [2,3,4,5,8,16]:
    r=1/np.sqrt(n)
    slope=(r-r*r)/n
    # Four phases for five columns already fail before optimizing.
    u,t=matrix(n,0,n)
    err=abs(u.reshape(-1,n+1).conj().T@u.reshape(-1,n+1)-np.eye(n+1)).max()
    broken.append(dict(dates=n,phases=n,error=err,accepted=int(err<1.e-9)))
    assert err>.99
    for beta in [0.,1.e-3,.05,.2,.5,1.,pi/2]:
        u,t=matrix(n,beta)
        f=u.reshape(-1,n+1)
        assert abs(f.conj().T@f-np.eye(n+1)).max()<1.e-11
        windows=[]
        for a in (0,1):
            js=np.arange(a,a+n)
            p,q=projection(u,t,js)
            probs,scores=signals(u,t,js)
            assert abs(q-np.sum(probs*scores,axis=1).mean())<1.e-9
            windows.append((p,q,probs,scores))
        total=sum(x[0]+x[1] for x in windows)
        deficits=2*(1+r)-total
        prob,score=signals(u,t,[0,n],outer=True)
        contrast=(prob*score).sum(axis=1).mean()
        analytic=1-(1+r)/2*(1-np.cos(2*beta))
        assert abs(contrast-analytic)<1.e-10 and deficits>=slope*(1-contrast)-1.e-10
        rows.append(dict(dates=n,angle=beta,p=p,q=q,deficit=deficits,contrast=contrast,
                         forced=max(-1.,1-deficits/slope),slope=slope,
                         ratio=deficits/(1-contrast) if beta else ''))
        if n==4 and beta in (0.,.2,pi/2):
            for flag in ([False,True] if beta==0 else [False]):
                z=[]
                for p,q,probs,scores in windows:
                    z.extend([rng.binomial(size,p)/size,draw(probs,scores)])
                prob,score=signals(u,t,[0,n],outer=True,shift=pi/n if flag else 0.)
                c=draw(prob,score)
                excess=sum(z)-2*(1+r)+slope*(1-c)
                trials.append(dict(case='flag' if flag else 'fixed',angle=beta,p1=z[0],q1=z[1],
                                   p2=z[2],q2=z[3],endpoint=c,excess=excess,reject=int(excess>.035)))
assert [a['reject'] for a in trials]==[0,1,0,0]
save('lastdate-data',rows)
save('lastdate-short',broken)
save('lastdate-trials',trials)
fig,(a,b)=figure('lastdate','Two four-date windows predict a fifth comparison')
for i in range(5):
    a.scatter(i,0,s=280,color=blue,zorder=3)
    a.text(i,0,str(i),color='white',ha='center',va='center',weight='bold')
for y,lo,hi,c,name in [(.6,0,3,green,'First test'),(.32,1,4,blue,'Second test'),(-.36,0,4,orange,'Held-out pair')]:
    a.plot([lo,lo,hi,hi],[0,y,y,0],lw=1.6,color=c)
    a.text((lo+hi)/2,y+(.09 if y>0 else -.13),name,ha='center',color=c)
a.set(xlim=(-.42,4.42),ylim=(-.75,1))
a.axis('off')
x=np.linspace(0,.13,101)
b.plot(x,np.maximum(-1.,1-16*x),color=blue,lw=2,label='Minimum contrast')
b.fill_between(x,-1,np.maximum(-1.,1-16*x),color=blue,alpha=.09)
z=[t for t in rows if t['dates']==4 and t['deficit']<.13]
b.scatter([s['deficit'] for s in z],[s['contrast'] for s in z],color=green,label='One receiver',zorder=3)
b.scatter([0],[-1],color=orange,label='Secret switch',zorder=3)
b.set(xlabel='Sum of shortfalls in the two tests',ylabel='End-to-end phase contrast',ylim=(-1.14,1.11))
b.legend(fontsize=8,loc='upper right')
finish(fig,'lastdate')
