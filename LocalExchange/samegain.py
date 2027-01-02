"""66T. Shared receiver effects and finite tests of the coefficient conditions."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import factorial,comb,exp
rng=np.random.default_rng(66020)


def ordinary(eta):
    return (lambda n:(1-eta)**n,lambda x:exp(-eta*x))


models={'common':[ordinary(.4),ordinary(1.)],
        'constant':[ordinary(.7)],
        'two or more':[(lambda n:int(n<2),lambda x:(1+x)*exp(-x))],
        'one or two':[(lambda n:int(n!=1),lambda x:1-x*exp(-x)),
                      (lambda n:int(n!=2),lambda x:1-x*x*exp(-x)/2)],
        'always alike':[(lambda n:1,lambda x:1),(lambda n:0,lambda x:0)]}


def coeff(b,n):
    return sum((-1)**(n-j)*comb(n,j)*b(j) for j in range(n+1))/factorial(n)


def pair(a,b):
    return np.array([a*b,(1-a)*b,a*(1-b),(1-a)*(1-b)])


def direct(x,b):
    return sum(b(n)*exp(-x)*x**n/factorial(n) for n in range(32))


def score(v,p):
    return (1-p)*v[1]-p*v[2]


data,mom,trials=[],[],[]
for name,settings in models.items():
    for n in [1,2,4,8]:
        sq=np.mean([coeff(b,n)**2 for b,_ in settings])
        high=np.mean([coeff(b,2*n) for b,_ in settings])
        mom.append(dict(model=name,n=n,mean_square=sq,coefficient=high,residual=sq-high,
                        slope_ceiling=(2**(2*n-1)/factorial(2*n))**(1/(2*n))))
    for x,y in [(.3,1.2),(.75,.75)]:
        v=np.mean([pair(f(x),f(y)) for b,f in settings],0)
        u=np.mean([pair(direct(x,b),direct(y,b)) for b,f in settings],0)
        err=max(abs(v-u))
        assert err<1e-10
        data.append(dict(model=name,x=x,y=y,neither=v[0],A=v[1],B=v[2],both=v[3],
                         score=score(v,x/(x+y)),error=err))
        if x==.3:
            counts=rng.multinomial(2000000,v)
            trials.append(dict(model=name,neither=counts[0],A=counts[1],B=counts[2],
                        both=counts[3],contrast=score(counts,.2)/2000000))
save('samegain-data',data)
save('samegain-moments',mom)
save('samegain-trials',trials)
fig,(a,b)=figure('samegain','The same drift in both lamps cannot give the exact fractions over a range')
lines=[]
for color,(name,settings) in zip([blue,orange,green,gray],models.items()):
    x=np.arange(101)/100
    vals=[]
    for p in x:
        v=np.mean([pair(f(1.5*p),f(1.5*(1-p))) for _,f in settings],0)
        vals.append(score(v,p))
        lines.append(dict(model=name,p=p,score=vals[-1]))
    a.plot(x,np.array(vals)*100,c=color,label=name)
save('samegain-scan',lines)
a.legend(fontsize=7,ncol=2)
a.set(xlabel='Fraction of power to A',ylabel='Score per 100 launches',ylim=(-10,13))
b.plot([1,2,3,4],[r['slope_ceiling'] for r in mom[:4]],'o-',color=blue)
b.set(xticks=[1,2,3,4],xticklabels=['2','4','8','16'],ylim=(0,1.07),
      ylabel='Bound on mean sensitivity',xlabel='Highest coefficient tested')
finish(fig,'samegain')
