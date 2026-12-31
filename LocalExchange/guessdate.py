"""64X. Filter into energy bins, then use a coherent mode analyzer inside each bin."""
from common import np,save,figure,finish,blue,orange,green,gray

pi=np.pi
rng=np.random.default_rng(64024)


def upper(dates,bins,k=1):
    t=2*pi*np.arange(dates)
    err=1/(np.sqrt(12)*bins*k)
    return np.sin(min(pi/2,np.arcsin(np.sqrt(min(k/dates,1)))+np.std(t)*err))**2


def exact(n,bins):
    # The choice of bin center gives a diagonal unitary on the Gram matrix.
    g=np.sinc(np.subtract.outer(np.arange(n),np.arange(n))/bins)
    d,v=np.linalg.eigh(g)
    assert min(d)>-1.e-11
    root=(v*np.sqrt(np.maximum(0,d)))@v.T
    return np.diag(root)**2


def direct(n,bins,m,index):
    # m independent midpoint cells within a selected physical bin
    w=1+(index+(np.arange(m)+.5)/m)/bins
    t=np.arange(n)*2*pi
    modes=np.exp(1j*np.outer(w,t))/np.sqrt(m)
    u,_,vh=np.linalg.svd(modes,full_matrices=False)
    analysis=vh.conj().T@u.conj().T
    trans=abs(analysis@modes)**2
    assert abs(trans.sum(axis=0)-1).max()<1.e-10
    return trans


table,mesh,draws=[],[],[]
for n in [2,4,8,16]:
    for bins in [1,2,4,8,16,32,64,128,256]:
        p=exact(n,bins)
        u=upper(n,bins)
        assert p.mean()<u+1.e-6
        best=min((upper(n,bins,k),k) for k in range(1,n+1))
        table.append(dict(dates=n,bins=bins,one_center=u,list_bound=best[0],
                          centers=best[1],decoder=p.mean(),blind=1/n))
        for m in [16,64,256,1024]:
            a=direct(n,bins,m,bins//2)
            mesh.append(dict(dates=n,bins=bins,cells=m,decoder=a.trace()/n,
                             difference=abs(a.trace()/n-p.mean())))
        assert mesh[-1]['difference']<1.e-5
        if (n,bins)==(8,64):
            # Draw a date, then a uniform energy bin and use its own analyzer.
            mat=np.array([direct(n,bins,256,b) for b in range(bins)])
            i=rng.integers(n,size=20000)
            b=rng.integers(bins,size=len(i))
            y=mat[b,:,i]
            j=(y.cumsum(axis=1)<rng.random((len(i),1))).sum(axis=1)
            for name,guess in [('filter',j),('independent',i),('blind',rng.integers(n,size=len(i)))]:
                draws.append(dict(case=name,correct=int((guess==i).sum()),
                                  observed=(i==guess).mean(),ceiling=u,reject=int((guess==i).mean()>u+.05)))
assert [row['reject'] for row in draws]==[0,1,0]
save('guessdate-data',table)
save('guessdate-mesh',mesh)
save('guessdate-trials',draws)

# Independent finite-line control. Two frequencies 1,1.5 carry actions 1,1.5.
# Condition on the meter product. The middle label leaves a two-mode clock.
rows=[]
for weights in [(1.,0.),(.5,.5),(.25,.75)]:
    for n in [2,4,8]:
        total=0.
        ceiling=0.
        for prod in [4,6,9]:
            group=[(i/2,weights[j-2]/2) for i in [2,3] for j in [2,3]
                   if i*j==prod and weights[j-2]>0]
            if not group:
                continue
            m=np.vstack([np.sqrt(v)*np.exp(2j*pi*w*np.arange(n)) for w,v in group])
            q,_,r=np.linalg.svd(m,full_matrices=False)
            total+=np.mean(abs(np.diag(r.conj().T@q.conj().T@m))**2)
            ceiling+=sum(v for w,v in group)*len(group)/n
        assert total<=ceiling+1.e-10
        rows.append(dict(lower_action_weight=weights[0],dates=n,success=total,bound=ceiling))
save('guessdate-lines',rows)

fig,(a,b)=figure('guessdate','Which of eight launch times was used?')
for col,c,title in [('one_center',orange,'One center per bin'),
                    ('list_bound',green,'Best list bound'),('decoder',blue,'Bin then read time')]:
    a.plot([r['bins'] for r in table if r['dates']==8],
           [r[col] for r in table if r['dates']==8],lw=2,marker='.',color=c,label=title)
a.set_xscale('log',base=2)
a.axhline(1/8,color=gray,ls='--',label='Blind guess')
a.set(xlabel="Number of energy bins",ylabel="Mean success",ylim=(.06,1.04))
a.legend(loc="upper right",fontsize=8)
im=b.imshow(mat[10],vmin=.08,vmax=.17,cmap='Blues',origin='lower',extent=(-.5,7.5,-.5,7.5))
b.set(xlabel="True launch index",ylabel="Reported index",title="Inside one of 64 energy bins")
fig.colorbar(im,ax=b,label='Probability',shrink=.86)
finish(fig,'guessdate')
