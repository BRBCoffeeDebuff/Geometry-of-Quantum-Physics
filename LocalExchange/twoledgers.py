"""Selection by two diagonal charges, a nonlinear swap and reservoir controls."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import binom
from itertools import product

rng=np.random.default_rng(71015)
name='twoledgers'
pairs=list(product(range(3),repeat=2))
src,dst=pairs.index((1,0)),pairs.index((0,1))
N=len(pairs)
i,j=np.array(pairs,dtype=float).T
k=i+j

def move(n,a,b,angle):
    h=np.zeros((n,n))
    h[a,b]=h[b,a]=1
    return expm(-1j*angle*h)

def comm(u,d):
    return np.linalg.norm(d[:,None]*u-u*d[None,:])

theta=np.arcsin(np.sqrt(.96))
cases={'constant':[(1.,1.,1.)],'shared':[(1.,1.,.5),(1.3,1.3,.5)],
       'independent':[(x,y,.25) for x,y in product([1.,1.3],repeat=2)],
       'asymmetric':[(x,y,p*q) for x,p in [(1.,.8),(1.3,.2)] for y,q in [(1.,.3),(1.3,.7)]]}
rows=[]
trials=[]
for label,law in cases.items():
    probs=[]
    weights=[]
    for x,y,w in law:
        energy=x*i+y*j
        allowed=(abs(k-k[src])<1e-11)&(abs(energy-energy[src])<1e-11)
        h=np.zeros((N,N))
        h[src,allowed]=1
        h[src,src]=0
        u=expm(-1j*theta*(h+h.T))
        predicted=.96 if x==y else 0
        prob=abs(u[dst,src])**2
        stay=abs(u[pairs.index((2,0)),pairs.index((2,0))])**2
        assert max(abs(prob-predicted),comm(u,k),comm(u,energy),abs(stay-1),
                   np.linalg.norm(u.T.conj()@u-np.eye(N)))<1e-10
        probs.append(prob)
        weights.append(w)
        rows.append(dict(case=label,x=x,y=y,weight=w,dimension=allowed.sum(),transfer=prob,
                         double_stay=stay,energy_error=comm(u,energy),clock_error=comm(u,k)))
    p=np.dot(weights,probs)
    for n in (2000,30000):
        idx=rng.choice(len(law),size=n,p=weights)
        hits=rng.random(n)<np.array(probs)[idx]
        se=np.sqrt(p*(1-p)/n)
        assert abs(hits.mean()-p)<5*se+1e-10
        trials.append(dict(case=label,n=n,prediction=p,frequency=hits.mean(),se=se,
                           successes=hits.sum(),failures=n-hits.sum()))
save(name+'-data',rows)
save(name+'-trials',trials)

controls=[]
def check(label,gen,en,a,b,p):
    u=move(len(gen),a,b,np.arcsin(np.sqrt(p)))
    prob=np.abs(u[:,a])**2
    dk=gen-gen[a]
    de=en-en[a]
    perr=np.sqrt(prob@(de**2))
    kerr=np.sqrt(prob@(dk**2))
    assert abs(prob[b]-p)<1e-10
    controls.append(dict(case=label,p=p,energy_rms=perr,generator_rms=kerr,
                         energy_signed=prob@de,generator_signed=prob@dk))
    return perr,kerr

e,f=check('partial',k,i+1.15*j,src,dst,.01)
assert abs(e-.015)<1e-10 and f==0
e,f=check('clock_only',k,i+1.3*j,src,dst,1.)
assert abs(e-.3)<1e-10 and f==0
e,f=check('energy_only',k,2*i+j,src,pairs.index((0,2)),1.)
assert e==0 and abs(f-1.)<1e-10
r=list(product([0,1],repeat=4))
a,b=r.index((1,0,0,1)),r.index((0,1,1,0))
g=np.sum(r,axis=1)
en=np.array(r)@np.array([1,1.3,1,1.3])
e,f=check('reverse_battery',g,en,a,b,1.)
assert max(e,f)<1e-10
# Two equally probable oppositely ordered sectors, both trigger an unconditional exchange.
en=np.r_[i+1.3*j,1.3*i+j]
u=np.kron(np.eye(2),move(N,src,dst,np.pi/2))
delta=[]
for z in [src,N+src]:
    delta.append(abs(u[:,z])**2@(en-en[z]))
assert abs(np.mean(delta))<1e-10 and abs(np.std(delta)-.3)<1e-10
controls.append(dict(case='zero_mean',p=1,energy_rms=np.std(delta),generator_rms=0.,
                     energy_signed=np.mean(delta),generator_signed=0.))
save(name+'-controls',controls)

risk=[]
for label,p in [('null',.82),('target',.95)]:
    n=2000
    bound=np.exp(-2*n*(p-.90)**2)
    tail=binom.sf(1800,n,p) if label=='null' else binom.cdf(1800,n,p)
    assert tail<=bound<.001
    risk.append(dict(case=label,n=n,least_favorable=p,tail=tail,bound=bound))
save(name+'-risk',risk)
fig,(a,b)=figure(name,'Transfer can select only the runs with matching scales',(11,4.4))
yy=np.arange(4)
t=trials[::2]
a.barh(yy,[r['prediction'] for r in t],color=blue,alpha=.7)
a.errorbar([r['frequency'] for r in t],yy,xerr=[2*r['se'] for r in t],fmt='o',color=orange,capsize=3)
a.axvline(.9,color=gray,ls=':')
a.set(yticks=yy,yticklabels=['fixed','shared','independent','asymmetric'],xlim=(0,1.02),
      xlabel='Success fraction including failures',title='Selective nonlinear switch')
a.invert_yaxis()
d=np.geomspace(.005,.5,400)
b.semilogx(d,np.minimum(1,(.015/d)**2),color=blue)
b.scatter([.15],[.01],color=orange,zorder=3)
b.annotate('1% at a gap of 0.15',(.15,.01),xytext=(-105,31),textcoords='offset points',
           arrowprops={'arrowstyle':'->','color':orange})
b.set(xlabel='Minimum gap in action units',ylabel='Upper probability bound',title='Transfer and mismatch together')
finish(fig,name)
