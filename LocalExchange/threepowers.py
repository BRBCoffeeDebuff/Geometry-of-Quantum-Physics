"""66S. Test the three sole-mark probabilities on one coherent split."""
from common import np,save,figure,finish,blue,orange,green,gray
from fractions import Fraction as F
from math import factorial,exp,expm1,prod
from itertools import product
from scipy.integrate import quad
rng=np.random.default_rng(66019)
h=F(1,4)
t=sum(h**n/factorial(n) for n in range(16))
T=t+2*h**16/factorial(16)
c=F(119,500)
assert F(99,400)/(T-F(99,400))>c
def M(a):
    return T**3/(1+3*a)-3*t**2/(1+2*a)+3*T/(1+a)-1


norm=T**6*(6/(1+2*c)+3/(1+3*c))
assert M(c)<-F(44,10000)
assert -M(c)/norm>F(16,100000)
l=1/T
# The upper blank for port 3 uses 1/t**3.
w=1-F(99,100)*(1-1/t**3)
mono=l*l*(l*(1-w)/3-w*(1-l))
assert mono>F(1,100)
save('threepowers-bounds',[dict(a_min=float(c),max_difference=float(M(c)),
               factor=float(norm),gap=float(-M(c)/norm),monotone=float(mono))])


def odds(x,k):
    if x==0:
        return 1.
    z=k*(1-2*x)
    return 1-k*x*(expm1(z)/z if z else 1.)


def tuned(n):
    return 1-.4*n*quad(lambda u:exp(.4*u)*(1-.8*u)**(n-1),0,1)[0] if n else 1.


def tricky(x,r):
    return exp(-x)*(1+.01*x+r*x*x/2)


patterns=list(product((0,1),repeat=3))
labels=['p'+''.join(map(str,i)) for i in patterns]
def law(b):
    return np.array([prod((1-t if u else t) for t,u in zip(b,pattern)) for pattern in patterns])


def scores(values,means=(1,2,3)):
    a,b,c=values[[4,2,1]]
    return b*(means[0]/means[1])-a,c*(means[0]/means[2])-a


def simulate(z,fn,coeff):
    b=[fn(x) for x in z]
    vals=law(b)
    # Sum all local number probabilities with responses for both outcomes.
    check=np.array([sum(exp(-x)*x**n/factorial(n)*np.array([coeff(n),1-coeff(n)])
                      for n in range(28)) for x in z])
    raw=np.kron(check[0],np.kron(check[1],check[2]))
    err=max(abs(raw-vals))
    assert err<1e-10
    return vals,err


base=[.25,.5,.75]
rows,trials=[],[]
for name,means,fn,coeff in [
        ('ideal',base,lambda x:exp(-x),lambda n:float(n==0)),
        ('one only',base,lambda x:1-x*exp(-x),lambda n:float(n!=1)),
        ('weak',base,lambda x:exp(-.5*x),lambda n:.5**n),
        ('balanced',[.5]*3,lambda x:exp(-x),lambda n:float(n==0)),
        ('66R',[1/6,2/6,3/6],lambda x:odds(x,.4),tuned),
        ('near match',base,lambda x:tricky(x,.7),lambda n:[1.,.01,.7][n] if n<=2 else 0.)]:
    vals,err=simulate(means,fn,coeff)
    v,w=scores(vals,means)
    if name=="balanced":
        assert max(abs(v),abs(w))<1e-12
    rows.append(dict(model=name,**dict(zip(labels,vals)),score2=v,score3=w,error=err))
    counts=rng.multinomial(20000000,vals)
    q,r=scores(counts/sum(counts),means)
    trials.append(dict(model=name,**dict(zip(labels,counts)),score2=q,score3=r))
save('threepowers-data',rows)
save('threepowers-trials',trials)
grid=[]
fig,(a,b)=figure('threepowers','Sole marks at a single three-way split can come close to the power ratios')
for i in range(101):
    u=i/100
    y,z=scores(law([tricky(x,u) for x in base]))
    grid.append(dict(two_blank=u,score2=y,score3=z,largest=max(abs(y),abs(z))))
save('threepowers-scan',grid)
for k,c,title in [('score2',blue,'Port 2 vs 1'),('score3',orange,'Port 3 vs 1')]:
    a.plot([r['two_blank'] for r in grid],[1000*r[k] for r in grid],color=c,label=title)
    b.plot([r['two_blank'] for r in grid],[1000*r[k] for r in grid],color=c,label=title)
for ax in (a,b):
    ax.axhspan(-1.6,1.6,facecolor=green,alpha=.12)
    ax.axhline(0,c=gray,lw=.7)
    ax.set(xlabel='Chance of blank on two photons',ylabel='Score per thousand pulses')
    ax.legend(fontsize=8)
b.set_xlim(.55,.85);b.set_ylim(-5,5)
b.axvline(.7,color=gray,ls=':',lw=.9)
finish(fig,'threepowers')
