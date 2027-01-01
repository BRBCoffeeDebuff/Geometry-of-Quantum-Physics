"""Two through five local questions. No results inferred from search alone."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import linprog,differential_evolution
from itertools import product
import sys
name='smallmenu'
rng=np.random.default_rng(81003)
pi=np.pi
def tab(p):
    X=np.array(list(product([0,1],repeat=len(p))),dtype=bool)
    demand=np.where(X,1-p,p)
    A=X[:,None,:]^X[None,:len(X)//2,:]
    cost=(A*demand[:,None,:]).max(2)+((~A)*demand[:,None,:]).max(2)
    return X,cost
def fractions(p,a,n=1024):
    theta=np.arange(n)[:,None]*(2*np.pi/n)
    c=1-2*p
    g=np.maximum(0,np.cos(theta-a))**2*(1-c*c)
    high=g/np.maximum(g+c*c,1e-24)
    order=np.argsort(-high,axis=1)
    hi=np.take_along_axis(high,order,axis=1)
    codes=2**(len(p)-1-order)
    row=((hi[:,:-1]-hi[:,1:]))
    out=np.bincount(np.cumsum(codes,axis=1).ravel(),
                    np.c_[row,hi[:,-1]].ravel(),minlength=2**len(p))
    out[0]=n-out[1:].sum()
    return out/n
def go(w,n=1024,dbg=False):
    p=w[:4]
    a=np.r_[0,w[4:]]
    m=fractions(p,a,n)
    X,cost=tab(p)
    if dbg: print(p,a,m,m@cost)
    return -np.min(m@cost)

# Three unbiased wiring coins give the same coefficient for each order statistic.
lps=[]
for p in [[.35,.40,.5],[.3,.35,.35,.45],[.25,.3,.4,.5]]:
    p=np.array(p)
    X,cost=tab(p)
    m=len(X)
    fit=linprog(np.r_[np.zeros(m),-1],np.c_[-cost.T,np.ones(m//2)],np.zeros(m//2),
                np.pad(np.vstack([X.T,np.ones(m)]),((0,0),(0,1))),np.r_[p,1])
    assert fit.success
    lps.append(dict(p='-'.join(map(str,p)),unrestricted=-fit.fun))
counts=np.zeros(16,dtype=int)
counts[[1,2,3,4,5,6,8,9,10,12]]=[111,149,120,149,120,51,141,99,30,30]
assert counts.sum()==1000
x4,c4=tab(np.array([.30,.35,.35,.45]))
assert np.array_equal(counts@x4,[300,350,350,450]) and min(counts@c4)>1020
# Optional replay of the exploratory search. No optimizer certifies impossibility.
if '--search' in sys.argv:
    for i in range(3):
        fit=differential_evolution(lambda w:go(w,384),[(.08,.4999)]*4+[(0,6.28)]*3,
                         tol=1e-6,popsize=9,maxiter=440,seed=81003+i)
        go(fit.x,65536,True)
w=np.array([.39574225,.3169225,.27488225,.45078623,2.15389648,5.02087742,4.01640049])
# Fixed five-setting construction. Angle units here are pi/6.
p=np.array([.25,.25,.25,.5,.5])
directions=np.array([0,4,8,0,3])*pi/6
X,cost=tab(p)
# Probability mass per interval for each rare cap, normalized by 2 pi.
def primitive(z):
    return z/(2*pi)-np.arctan2(.5*np.sin(z),np.cos(z))/(4*pi)
mass=np.diff(primitive(np.arange(4)*pi/6))
pieces=[]
P=np.zeros(32)
def sector(i,mass):
    alpha=i+.5
    code=2*int(np.cos(alpha*pi/6)>0)+int(np.sin(alpha*pi/6)>0)
    active=[]
    for t,axis in enumerate([0,4,8]):
        delta=abs((alpha-axis+6)%12-6)
        if delta<3:
            active.append((int(delta),16>>t))
    vals=[]
    last=1/12
    for k,bit in sorted(active):
        vals.append((code,last-mass[k]))
        code+=bit
        last=mass[k]
    vals.append((code,last))
    return vals
for i in range(12):
    for code,m in sector(i,mass):
        P[code]+=m
        pieces.append(dict(sector=i,code=code,mass=m))
assert abs(P.sum()-1)<1e-12 and np.max(abs(P@X-p))<1e-12
pred=P@cost
# Conservative proof with rational arithmetic, independent of the atan calls.
from fractions import Fraction as Q
def atan_bounds(z):
    term=z
    acc=Q(0)
    for j in range(120):
        acc+=term/(2*j+1)
        term=-term*z*z
    return acc,acc+term/241
u,v=atan_bounds(Q(1,5))
r,t=atan_bounds(Q(1,239))
pl,ph=16*u-4*t,16*v-4*r
a=Q(1732050807568,10**12)
b=a+Q(1,10**12)
assert a*a<3<b*b
spans=[(Q(0),Q(0))]
for k,div in [(1,6),(2,2)]:
    low=atan_bounds(a/div)[0]
    high=atan_bounds(b/div)[1]
    spans.append((Q(k,12)-high/(4*pl),Q(k,12)-low/(4*ph)))
spans.append((Q(1,8),Q(1,8)))
ll=[spans[i+1][0]-spans[i][1] for i in range(3)]
hh=[spans[i+1][1]-spans[i][0] for i in range(3)]
def exact_weights(ms):
    # The same combinatorics with integer directional tests.
    sums=[Q(0)]*32
    for i in range(12):
        code=2*int(i<3 or i>=9)+int(i<6)
        old=Q(1,12)
        cells=sorted((abs((2*i+1-8*j+12)%24-12)//2,16>>j) for j in range(3))
        for k,bit in cells:
            if k<3:
                sums[code]+=old-ms[k]
                old=ms[k]
                code+=bit
        sums[code]+=old
    return [sum(sums[z]*int(4*cost[z,h])/4 for z in range(32)) for h in range(16)]
corners=[exact_weights(m) for m in product(*zip(ll,hh))]
cert=[min(c) for c in zip(*corners)]
assert min(cert)>Q(1012,1000)
# Refine a direct angular integral, then sample normals and take 3D signs.
grid=[]
for n in [120,1200,12000,120000]:
    pm=fractions(p,directions-pi/n,n)
    grid.append(dict(nodes=n,max_error=max(abs(pm@cost-pred)),five=min(pm@cost),
                     four_search_candidate=-go(w,n)))
assert grid[-1]['max_error']<1e-7
N=400000
v=rng.random(N)
a=2*pi*rng.random(N)
points=np.stack([np.sqrt(v)*np.cos(a),np.sqrt(v)*np.sin(a),np.sqrt(1-v)],axis=1)
axes=np.stack([2*np.sqrt(p*(1-p))*np.cos(directions),
               2*np.sqrt(p*(1-p))*np.sin(directions),2*p-1])
sign=points@axes>0
needs=np.where(sign,1-p,p)
data=[]
for h in range(16):
    win=sign^((h&np.array([16,8,4,2,1]))!=0)
    val=(win*needs).max(1)+((~win)*needs).max(1)
    assert abs(val.mean()-pred[h])<.004
    data.append(dict(wiring=h,analytic=pred[h],lower=float(cert[h]),observed=val.mean(),
                     se=val.std()/np.sqrt(N)))
trials=[dict(n=N,adaptive_wiring=needs.max(1).mean(),fixed_min=min(pred),
             three_wiring_bound=307/320,abstract_four_min=min(counts@c4)/1000)]
def risk(mean):
    a,b=.962/4.75,mean/4.75
    return np.exp(-325000*(a*np.log(a/b)+(1-a)*np.log((1-a)/(1-b))))
risks=[dict(n=325000,high=.978,low=.947,threshold=.962,
            error_arrow=risk(.978),error_balance=risk(.947))]
for key,table in [('data',data),('grid',grid),('sectors',pieces),('trials',trials),
                  ('risk',risks),('relaxation',lps)]:
    save(name+'-'+key,table)
fig,(a,b)=figure(name,'Five choices suffice for a mean above one',(11.35,4.25))
t=np.linspace(0,2*pi,512)
a.fill(np.cos(t),np.sin(t),color=blue,alpha=.06)
a.plot(np.cos(t),np.sin(t),color=gray)
u=np.linspace(-pi/2,pi/2,400)
for angle,col in zip(directions[:3],[blue,orange,green]):
    z=np.exp(1j*angle)*(.5*np.cos(u)+1j*np.sin(u))
    rim=np.exp(1j*(angle+u[::-1]))
    path=np.r_[z,rim]
    a.fill(path.real,path.imag,color=col,alpha=.2)
    a.plot(z.real,z.imag,color=col)
a.axhline(0,color=gray,ls='--')
a.axvline(0,color=gray,ls='--')
a.set(aspect='equal',xticks=[],yticks=[],xlabel='Three quarter-area cuts and two diameters')
b.bar(np.arange(16),pred-1,color=[orange if m<1.02 else blue for m in pred],bottom=1)
b.set(xlabel='Fixed assignments up to a pad swap',ylabel='Mean spare pulses',
      xticks=np.arange(0,16,2),ylim=(.98,1.155))
b.axhline(1,color=gray)
finish(fig,name)
print(trials,risks,mass)
