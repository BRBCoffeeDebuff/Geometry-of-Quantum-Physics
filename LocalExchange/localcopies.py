"""Unknown qubit copies, finite-resolution event and common analog blur."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import linprog
from scipy.special import ndtr
from scipy.stats import binom

name = "localcopies"
rng = np.random.default_rng(74015)
# Frozen nominal grid from gaincurve-data.csv, T=32, n=1024.
gains = [.7,.02,.17,.5]
target = np.array([649,111,451,712])/1024
assert target.tolist()==[.6337890625,.1083984375,.4404296875,.6953125]


def state(p,phase,k):
    a = np.array([np.sqrt(p),np.sqrt(1-p)*np.exp(1j*phase)])
    y = np.ones(1,complex)
    for _ in range(k):
        y = np.kron(y,a)
    return y


def mixed(p,k):
    states = np.array([state(t,theta,k) for t in (p,1-p)
                       for theta in 2*np.pi*np.arange(k+1)/(k+1)])
    return states.T@states.conj()/len(states)


def counts(p,k):
    w = binom.pmf(np.arange(k+1),k,p)
    return (w+w[::-1])/2


rows,hold,coefficients = [],[],[]
first = None
for k in range(1,7):
    rho = [mixed(p,k) for p in gains]
    delta = rho[0]-rho[1]
    vals,U = np.linalg.eigh(delta)
    projection = U[:,vals>1e-10]@U[:,vals>1e-10].conj().T
    dtrace = abs(vals).sum()/2
    W = np.array([counts(p,k) for p in gains])
    gap = abs(W[0]-W[1]).sum()/2
    assert abs(gap-dtrace)<1e-9
    assert abs(np.trace(projection@delta)-gap)<1e-9
    # A revealed program can classify the gain groups independently of the input.
    register = np.kron(np.diag([1,0]),rho[0])-np.kron(np.diag([0,1]),rho[1])
    leaked = abs(np.linalg.eigvalsh(register)).sum()/2
    assert abs(leaked-1)<1e-9
    # Positive response for the bit as a function of the raw basis count.
    M = W[:2]
    b = target[:2]
    fit = linprog(np.r_[np.zeros(k+1),1.],A_ub=np.c_[np.vstack([M,-M]),-np.ones(4)],
                  b_ub=np.r_[b,-b],bounds=(0,1),method='highs')
    assert fit.success
    h = fit.x[:-1]
    h = (h+h[::-1])/2
    assigned = W@h
    assert abs(abs(assigned[:2]-b).max()-fit.fun)<1e-8
    if fit.fun<1e-9 and first is None:
        first = k
    weights = np.array([i.bit_count() for i in range(2**k)])
    for j,p in enumerate(gains):
        direct = (rho[j].diagonal().real*h[weights]).sum()
        assert abs(direct-assigned[j])<1e-8
        hold.append(dict(k=k,p=p,used=int(j<2),nominal=target[j],
                         fitted=assigned[j],error=assigned[j]-target[j]))
    for j,r in enumerate(h):
        coefficients.append(dict(k=k,count=j,response=r))
    rows.append(dict(k=k,gap_counts=gap,gap_tensor=dtrace,tag_leaked=leaked,
                     rate0=assigned[0],rate1=assigned[1],max_error=fit.fun))
save(name+'-data',rows)
save(name+'-holdout',hold)
save(name+'-coefficients',coefficients)

# Independent piecewise-constant unitary propagation of the programmed model.
# Each small step is an exact exponential of its midpoint generator.
def propagate(p,n,m):
    x = (np.arange(n)+.5)/n
    H = np.zeros((n,3,3))
    H[:,1,1] = x/(x+p)
    H[:,2,2] = (1-x)/(2-p-x)
    y = np.zeros((n,3),complex)
    y[:,0] = 1
    for s in (np.arange(m)+.5)/m:
        H[:,0,0] = -.2+1.4*s*s*(3-2*s)
        H[:,0,1:] = H[:,1:,0] = .4*np.sin(np.pi*s)**2/np.sqrt(2)
        values,U = np.linalg.eigh(H)
        y = np.einsum('nij,nj->ni',U,
                      np.exp(-1j*values*(32/m))*np.einsum('nji,nj->ni',U,y))
    assert abs((abs(y)**2).sum(1)-1).max()<1e-9
    return abs(y[:,1:])**2


blur = []
for n,m in [(1024,256),(4096,256),(4096,512)]:
    q = [propagate(p,n,m) for p in gains[:2]]
    for sigma in [0.,.005,.01,.02,.05,.1,.2,.4,1.,3.,10.,100.]:
        rates = [np.prod(ndtr((z-.2)/sigma),axis=1).mean() if sigma>0
                 else (z.min(axis=1)>=.2).mean() for z in q]
        blur.append(dict(n=n,steps=m,sigma=sigma,p70=rates[0],p02=rates[1],
                         difference=rates[0]-rates[1],constant_bit_gap=0.))
save(name+'-blur',blur)

# Fixed separation from integer enclosures. Trials for the two nearest limits.
u = 2275/4096-.02
v = 507/4096+.02
f,g = 2*.7*.3,2*.02*.98
cut = ((u-v)+(f-g))/2
n0 = int(np.ceil(np.log(1000)/((u-v)-cut)**2))
trials = []
for n in [2048,16384,n0]:
    for label,a,b in [('quantum_max',f,g),('sweep_min',u,v),('nominal',*target[:2])]:
        result = (rng.binomial(n,a,20000)-rng.binomial(n,b,20000))/n
        trials.append(dict(case=label,n=n,rate0=a,rate1=b,cut=cut,
                           hoeffding=min(1.,np.exp(-n*(a-b-cut)**2)),
                           above=(result>cut).sum(),equal=(result==cut).sum(),repeats=len(result)))
save(name+'-trials',trials)

fig,(a,b) = figure(name,'A single threshold hides most of the information in the two deposits',(10.9,4.25))
gap = [r['gap_counts'] for r in rows]
a.bar(range(1,7),gap,color=[blue if k<first else green for k in range(1,7)],width=.63)
a.axhline(target[0]-target[1],ls='--',color=orange,lw=2,label='Nominal split-rate difference')
a.axhline(u-v,ls=':',color=gray,lw=2,label='Guarded lower bound')
a.set(ylim=(0,1.1),xticks=np.arange(1,7),xlabel='Identical copies per launch',
      ylabel='Largest difference in one event rate')
a.legend(loc='upper left',fontsize=8.7)
m = [r for r in blur if r['steps']==512 and r['sigma']>0]
b.semilogx([r['sigma'] for r in m],[r['difference'] for r in m],
           color=orange,marker='o',lw=2.4)
b.axhline(f-g,color=gray,ls=':',label='Maximum with two copies')
b.set(xlabel='Noise standard deviation / incident action',
      ylabel='Difference in measured split rates',title='Independent Gaussian noise at each meter',
      ylim=(-.025,.57))
b.legend(fontsize=8.5)
finish(fig,name)
