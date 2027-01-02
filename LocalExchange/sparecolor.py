"""91G. Initial energy inferred on a different color from the demand."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import linear_sum_assignment
from scipy.stats import binom
name='sparecolor'
rng=np.random.default_rng(91007)


def violation(a,b):
    # Row demand and column fund. Solve the assignment without a threshold.
    cost=(a[:,None]>b[None,:]+1e-11)
    rows,cols=linear_sum_assignment(cost.astype(int))
    smallest=cost[rows,cols].mean()
    # Shortage via a sweep of thresholds. Round only to collapse floating ties.
    z=np.unique(np.round(np.r_[a,b],11))
    dif=(np.searchsorted(np.sort(np.round(b,11)),z,side='right')-
         np.searchsorted(np.sort(np.round(a,11)),z,side='right'))/len(a)
    assert abs(smallest-max(dif))<1e-8
    return smallest


meshes=[]
for n in [8,16,32,64,128,256]:
    for l in [1.,.5,.63,.25]:
        u=(np.arange(n)+.5)/n
        need=u[:,None]-l*u[None,:]
        idx=linear_sum_assignment(np.where(need>=-1e-12,need**2,10))
        v=np.mean(need[idx]**2)
        assert np.all(need[idx]>=-1e-12)
        assert abs(v-(1-l)**2*np.mean(u**2))<1e-8
        for label,b in [('same',u),('scaled',l*u),('extra',u+.13),
                        ('missing',l*u+.15*(1-l)),
                        ('two_atoms',np.where(u<.44,.2,1.))]:
            z=violation(u,b)
            meshes.append(dict(cells=n,low=l,law=label,unfunded=z,
                               second_moment=v,continuum=(1-l)**2/3,
                               bias=(1-l)**2/3-v))
save(name+'-mesh',meshes)


# A shared reserve U. The lower-color demand uses a folded coordinate
# V=2 min(U,1-U) for L<=.5. V is uniform, L*V<=U.
rows=[]
n=300000
for l in [.5,.63,.25,1.]:
    for label in ['same','fold','extra','preinformed','unseen','external']:
        if label=='fold' and l>.5:
            continue
        s=rng.random(n)
        v=2*np.minimum(s,1-s) if label=='fold' else s
        lowstock=l*v if label in ('preinformed','external') else s
        if label=='extra':
            lowstock=lowstock+.12
        credited=l*v
        left=lowstock-credited
        if label=='unseen':
            left[:]=0
        # Independent high launches. In the external control, l*high was
        # preloaded and (1-l)*high added after the choice.
        high=rng.random(n)
        low=credited+left
        assert left.min()>=-1e-12
        a=(high-.02>.75)
        b=(low+.02>.75)
        delta=left**2-(1-l)**2*s*s-l*(s-v)**2
        if label in ('same','fold'):
            assert abs(delta.mean()-(l*l-l)*(v*v-s*s).mean())<1.e-9
        rows.append(dict(low=l,law=label,left=left.mean(),second=np.mean(left**2),
                         second_se=np.std(left**2)/np.sqrt(n),distance=np.mean((s-v)**2),
                         high=a.mean(),low_alarm=b.mean(),score=a.mean()-b.mean(),
                         se=np.sqrt((a.var()+b.var())/n)))
save(name+'-data',rows)

# Equally weighted incident bins. T is end of bin. A clean record is
# a single photon detected with no independent dark event.
power=[]
N=1000
crit=.02+np.sqrt(np.log(200)/N)
cut=int(np.floor(N*crit))+1
for bins in [8,32,128,1024]:
    x=np.arange(1,bins+1)/bins
    early=np.mean(1-x-.02>.75)
    for eta,p1,dark in [(1,1,0),(.98,.99,.0002),(.95,.98,.0002),(.90,.98,.0002),
                        (.8,.98,.0002)]:
        clean=eta*p1*(1-dark)
        pa=clean*early
        pb=1-clean
        k=np.arange(N+1)
        p=binom.pmf(k,N,pb)@binom.sf(k+cut-1,N,pa)
        run=(rng.binomial(N,pa,20000)-rng.binomial(N,pb,20000)>=cut)
        power.append(dict(bins=bins,eta=eta,single=p1,dark=dark,early=early,high=pa,
                          low_alarm=pb,criterion=crit,critical_count=cut,probability=p,
                          simulated=run.mean(),mc_se=run.std()/np.sqrt(len(run))))
save(name+'-power',power)

# Standard one-port comparator, separate from the deliberately adverse
# coding above. Unresolved double hits in a thermal integration gate
# are one record of extra energy.
counts=[]
for eta in [1,.98,.95,.9,.8]:
    p0,p1,p2=.015,.98,.005
    none=p0+p1*(1-eta)+p2*(1-eta)**2
    one=p1*eta+2*p2*eta*(1-eta)
    two=p2*eta**2
    assert abs(none+one+two-1)<1.e-10
    counts.append(dict(eta=eta,zero=none,one=one,two=two,mean_quanta=one+2*two))
save(name+'-counts',counts)
fig,(ax,bx)=figure(name,'The same starting store has to cover both colors',(10.7,3.95))
s=np.linspace(0,1,501)
ax.fill_between(s,.5*s,s,color=green,alpha=.18)
ax.plot(s,s,color=blue,label='Starting store, also high demand')
ax.plot(s,.5*s,color=orange,label='Low demand, same tag fraction')
ax.plot(s,np.minimum(s,1-s),ls='--',color=green,label='Low demand, changed tag fraction')
ax.annotate('Energy left',xy=(.78,.59),xytext=(.31,.72),arrowprops={'arrowstyle':'->','color':gray})
ax.set(xlabel='Position in the high demand distribution',ylabel='Energy in high pulse units')
ax.legend(fontsize=8,loc='upper left')
bx.plot(s,1-s,color=blue,label='High demand')
bx.plot(s,np.maximum(0,1-2*s),color=orange,label='Low demand with no leftover')
bx.plot(s,1-s,'--',color=green,label='Low demand plus correct leftover')
bx.axvline(.75,ls=':',color=gray)
bx.scatter([.75,.75],[0,.25],color=[orange,blue])
bx.set(xlabel='Energy threshold',ylabel='Fraction above threshold')
bx.legend(fontsize=8)
finish(fig,name)
