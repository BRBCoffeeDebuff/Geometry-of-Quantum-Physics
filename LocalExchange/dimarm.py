"""66V. All four probabilities and a dim-arm test with one shutter."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import exp,factorial
from scipy.optimize import linprog
from scipy.integrate import quad
rng=np.random.default_rng(66022)
p=8/9
q=1-p
score=np.array([0.,q,-p,0.])
meter=np.array([0.,0.,1.,1.])


def linear(r,delta):
    solve=linprog([0,0,0,1],A_ub=[score,-score],b_ub=[delta,delta],
                  A_eq=[[1,1,1,1],meter],b_eq=[1,r],bounds=(0,None),method='highs')
    assert solve.success
    return solve.fun


def shared(x,y):
    def prob(v):
        return (1-exp(-v))/v if v else 1.
    a,b=prob(x),prob(y)
    if x==0:
        return np.array([b,0.,1-b,0.])
    bothblank=quad(lambda s:exp(-x*s-y*(1-s)),0,1,epsabs=1e-14)[0]
    return np.array([bothblank,b-bothblank,a-bothblank,1-a-b+bothblank])


data=[]
for delta in [0.,.01,.04]:
    for i in range(101):
        r=i/100
        value=max(0,(r-q-delta)/p)
        check=linear(r,delta)
        assert abs(check-value)<1e-9
        data.append(dict(B=r,tolerance=delta,min_both=value,lp=check))
save('dimarm-data',data)
trials=[]
results=[]
for source in ['sharing','global']:
    for x in (0.,4.):
        y=.5
        truth=shared(x,y) if source=='sharing' else np.array([0,x/(x+y),y/(x+y),0])
        results.append(dict(source=source,A_mean=x,neither=truth[0],A=truth[1],B=truth[2],
                            both=truth[3],B_rate=truth@meter,score=truth@score if x else 0.))
        if source=='sharing':
            u=rng.random(200000)
            a=rng.poisson(u*x)>0
            b=rng.poisson((1-u)*y)>0
            counts=np.bincount(a+2*b,minlength=4)
        else:
            counts=rng.multinomial(200000,truth)
        trials.append(dict(source=source,A_mean=x,neither=counts[0],A=counts[1],B=counts[2],
                           both=counts[3],B_rate=counts@meter/200000,
                           score=counts@score/200000 if x else 0.))
save('dimarm-check',results)
save('dimarm-trials',trials)
sector=[]
acc=0
for n in range(2,31):
    w=exp(-1)*(.7**n*.3+.3**n*.7)/factorial(n)
    low=.5-1/(n+1)
    acc+=w*low
    # Integrate on a Fock preparation (n,1) with complementary efficiencies.
    z=quad(lambda u:(1-(1-u)**n)*(1-u),0.,1.)[0]
    assert z>=low-1e-12 and abs(z-(.5-1/(n+2)))<1e-11
    sector.append(dict(n=n,weight=w,minimum=low,shared=z,cumulative=acc))
save('dimarm-sectors',sector)
fig,(a,b)=figure('dimarm','As the other arm brightens, some of the dim lamp’s marks must be shared')
for delta,c in [(0.,blue),(.01,orange),(.04,green)]:
    sel=[r for r in data if r['tolerance']==delta][:46]
    a.plot([r['B'] for r in sel],[r['lp'] for r in sel],c=c,label=f'Score tolerance {delta:g}')
a.scatter([results[1]['B_rate']],[results[1]['both']],c=gray,s=40,label='Shared efficiency')
a.set(xlabel='Dim lamp rate',ylabel='Minimum coincidence probability')
a.legend(fontsize=8)
xs=np.linspace(0,6.,101)
curve=np.array([shared(x,.5) for x in xs])
b.plot(xs,curve@meter,c=blue,label='Dim lamp, total')
b.plot(xs,curve[:,2],c=green,label='Dim lamp alone')
b.plot(xs,curve[:,3],c=orange,label='Both')
b.axvline(4,c=gray,ls=':',lw=1)
b.set(xlabel='Mean photons in arm A',ylabel='Probability per launch',ylim=(0,.27))
b.legend(fontsize=8,ncol=2)
finish(fig,'dimarm')
