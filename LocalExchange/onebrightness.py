"""66R. Same coherent splitter test at two total intensities."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import exp,expm1,factorial,comb
from scipy.integrate import quad
rng=np.random.default_rng(66018)
L=1.
k=.4
eta=expm1(k*L)/L


def blank(x,k=k):
    y=k*(L-2*x)
    return 1-k*x*(expm1(y)/y if y else 1.)


def bn(n,k):
    if n==0:
        return 1.
    return 1-k*n*quad(lambda t:exp(k*L*t)*(1-2*k*t)**(n-1),0.,1.,epsabs=1e-14)[0]


coef=[]
for z in (k,-.1,.9):
    for n in range(46):
        coef.append(dict(k=z,n=n,blank=bn(n,z)))
save('onebrightness-sectors',coef)
bs=[row['blank'] for row in coef if row['k']==k]
assert min(bs)>=0 and max(bs)<=1
assert bn(1,-.1)>1 and bn(1,.9)<0


def direct(x):
    return exp(-x)*sum(v*x**n/factorial(n) for n,v in enumerate(bs))


def law(a,b):
    return np.array([a*b,(1-a)*b,a*(1-b),(1-a)*(1-b)])


def split(p,z):
    return sum(exp(-z)*z**n/factorial(n)*comb(n,j)*p**j*(1-p)**(n-j)*
               law(bs[j],bs[n-j]) for n in range(len(bs)) for j in range(n+1))


def score(p,vals):
    return (1-p)*vals[1]-p*vals[2]


fig,(a,b)=figure('onebrightness','One receiver can match every angle at one brightness')
rows=[]
values=[]
trials=[]
for z,c in [(1,blue),(2,orange)]:
    for name,response in [('Tuned',blank),('Ordinary',lambda x:exp(-eta*x))]:
        p=.7
        hit=law(response(p*z),response((1-p)*z))
        rows.append(dict(label=name,total=z,p=p,neither=hit[0],A=hit[1],B=hit[2],
                         both=hit[3],fraction=hit[1]/(hit[1]+hit[2]),D=score(p,hit)))
        if name=='Tuned':
            assert max(abs(hit-split(p,z)))<1e-11
            counts=rng.multinomial(2000000,hit)
            trials.append(dict(total=z,neither=counts[0],A=counts[1],B=counts[2],both=counts[3],
                               contrast=score(p,counts)/sum(counts)))
        xs=np.arange(101)/100
        line=[]
        for p in xs:
            val=law(response(p*z),response((1-p)*z))
            diff=score(p,val)
            check=abs(response(p*z)-direct(p*z)) if name=='Tuned' else 0.
            assert check<1.e-11
            if z==1 and name=='Tuned':
                assert abs(diff)<1e-12
            values.append(dict(label=name,total=z,p=p,neither=val[0],A=val[1],B=val[2],
                               both=val[3],D=diff,check=check))
            line.append(diff)
        b.plot(xs,np.asarray(line)*100,c=c,ls='-' if name=='Tuned' else '--',
               label=f'{name}, mean {z}')
save('onebrightness-data',rows)
save('onebrightness-scan',values)
save('onebrightness-trials',trials)
x=np.arange(16)
a.plot(x,1-np.array(bs[:16]),'o-',c=blue,label='Tuned receiver')
a.plot(x,1-(1-eta)**x,'s--',c=orange,label='Independent photons')
a.axhline(.5,c=gray,lw=.8)
a.legend(fontsize=8)
a.set(xlabel='Number of incoming photons',ylabel='Chance of a mark')
b.legend(fontsize=7,loc='upper center',ncol=2)
b.set(xlabel='Power fraction to A',ylabel='Signed score per 100 launches',ylim=(-7,9))
finish(fig,'onebrightness')
