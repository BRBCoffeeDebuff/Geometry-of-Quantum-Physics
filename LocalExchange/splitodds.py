"""66Q. Two identical receivers after a lossless coherent splitter."""
from common import np,save,figure,finish,blue,orange,green,gray,ROOT
from math import comb,exp,factorial
from fractions import Fraction as F
import csv
rng=np.random.default_rng(66017)
with (ROOT/'blankcurve-sectors.csv').open() as stream:
    bn=[F(row['blank']) for row in csv.DictReader(stream)]
assert len(bn)==7
eta=1-bn[1]
error=F(333,10**7)


def blank(z):
    a=sum((-z)**n/factorial(n) for n in range(21))
    b=a-z**21/factorial(21)
    w=[z**n/factorial(n) for n in range(7)]
    value=sum(k*q for k,q in zip(w,bn))
    r=sum(w[1:])*error
    tail=1-b*sum(w)
    return b*(value-r),min(F(1),a*(value+r)+tail),exp(-float(z))*float(value)


def law(a,b):
    return [a*b,(1-a)*b,a*(1-b),(1-a)*(1-b)]


def score(p,Q):
    return (1-p)*Q[1]-p*Q[2]


def direct(p,x,quiet):
    # Diagnostic completion gives zero blanks above six photons before dark counts.
    mass=np.zeros(4)
    b=[quiet*float(v) for v in bn]+[0.]*24
    for n in range(28):
        for k in range(n+1):
            mass+=np.array(law(b[k],b[n-k]))*(comb(n,k)*p**k*(1-p)**(n-k)*
                        exp(-x)*x**n/factorial(n))
    return mass


rows=[]
for p in [F(7,10),F(11,20),F(9,10),F(1,2)]:
    for x in [F(1),F(1,2)]:
        for q in [F(99,100),F(1)]:
            a,A,u=blank(p*x)
            b,B,v=blank((1-p)*x)
            lower=score(p,law(q*A,q*b))
            upper=score(p,law(q*a,q*B))
            assert upper-lower<F(5,10000)
            values=law(float(q)*u,float(q)*v)
            err=max(abs(direct(float(p),float(x),float(q))-values))
            assert err<1e-10
            rows.append(dict(p=float(p),total=float(x),quiet=float(q),neither=values[0],
                A=values[1],B=values[2],both=values[3],fraction=values[1]/sum(values[1:3]),
                low=float(lower),high=float(upper),difference=float(score(p,values)),error=err))
save('splitodds-data',rows)
p=.7
trials=[]
for case,sample in [('bit',rows[0]),('perfect read',rows[1])]:
    counts=rng.multinomial(2000000,[sample[k] for k in ('neither','A','B','both')])
    trials.append(dict(model=case,neither=counts[0],A=counts[1],B=counts[2],both=counts[3],
                       contrast=score(p,counts)/sum(counts)))
save('splitodds-trials',trials)
lines=[]
fig,(a,b)=figure('splitodds','Does 70% of the power mean 70% of the single marks?')
for name,f,c in [('Bit',lambda z:blank(z)[2],blue),
                 ('Ladder',lambda z:exp(-float(eta*z)),orange),
                 ('Classical odds',lambda z:1/(1+float(eta*z)),green)]:
    xvals=[F(i,100) for i in range(1,101)]
    probs=np.array([law(f(F(7,10)*x),f(F(3,10)*x)) for x in xvals])
    frac=probs[:,1]/probs[:,1:3].sum(1)
    a.plot(list(map(float,xvals)),100*frac,c=c,label=name)
    b.plot(list(map(float,xvals)),100*probs[:,3],c=c,label=name)
    for x,vals,u in zip(xvals,probs,frac):
        lines.append(dict(model=name,total=float(x),neither=vals[0],A=vals[1],B=vals[2],
                          both=vals[3],conditional=u,contrast=score(p,vals)))
save('splitodds-scan',lines)
for ax,lab in [(a,'A among single marks (%)'),(b,'Both among all launches (%)')]:
    ax.set(xlabel='Mean photons per pulse',ylabel=lab)
    ax.legend(fontsize=8)
finish(fig,'splitodds')
