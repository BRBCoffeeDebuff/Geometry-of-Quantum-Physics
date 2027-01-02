"""92O. A three-gate inequality for arbitrary correlation at fixed cap marginals."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product,permutations
from scipy.optimize import linprog
from scipy.integrate import quad
name='threecaps'
rng=np.random.default_rng(92015)
eta=.90
q=1.e-5
states=np.array(list(product([0,1],repeat=3)))
score=np.minimum(states.sum(axis=1)*2/3,1)


def pair(r,s):
    # Uniform label u, marks are u<r and 1-u<s, with saturation.
    edges=np.unique(np.r_[0.,1.,np.clip([r,1-s],0,1)])
    a,b=edges[:-1],edges[1:]
    u=(a+b)/2
    idx=(u<r).astype(int)+2*(1-u<s).astype(int)
    return np.bincount(idx,weights=b-a,minlength=4)


def check_pair(r,s):
    lo=2*.994/.999-1
    def exact(i):
        def avg(k):
            bounds=[k,1.] if k<1 else [1.,np.inf]
            splits=sorted(set(bounds+[1/t for t in (r,s,r+s) if t>0 and bounds[0]<1/t<bounds[1]]))
            return sum(quad(lambda w:pair(w*r,w*s)[i]*(.999/(1-lo) if k<1 else .002/w**3),
                            a,b,epsabs=1e-12)[0] for a,b in zip(splits,splits[1:]))
        return avg(lo)+avg(1)
    row=np.array([exact(i) for i in range(4)])
    pred=np.zeros(4)
    # Number mixture with at most two photons, independently assigned to a port or lost.
    for n,p in enumerate([.005,.994,.001]):
        for seq in product([0,1,2],repeat=n):
            idx=int(1 in seq)+2*int(2 in seq)
            pred[idx]+=p*np.prod([[1-r-s,r,s][k] for k in seq])
    assert max(abs(row-pred))<1e-8
    return dict(a=r,b=s,empty=row[0],only_a=row[1],only_b=row[2],both=row[3],
                discrepancy=np.max(abs(row-pred)))


save(name+'-pairs',[check_pair(x,y) for x,y in list(rng.dirichlet(np.ones(3),size=45)[:,:2])
                    +[(0,0),(0,1),(.49,.49),(.5,.5),(.1,.8)]])


def maxima(p):
    res=linprog(-score,A_eq=np.vstack((np.ones(8),states.T)),b_eq=[1.,p,p,p],bounds=(0,None))
    assert res.success
    ceil=(min(1,3*p)+2*min(1,1.5*p))/3
    t=np.sort(np.unique([0,1/3,2/3,1,*((p-np.arange(3)/3)%1)]))
    u=(t[1:]+t[:-1])/2
    flags=((u[:,None]+np.arange(3)/3)%1<p)
    v=np.diff(t)@np.minimum(flags.sum(axis=1)*2/3,1)
    assert abs(v-ceil)+abs(res.fun+ceil)<1e-8,(p,res.fun,v,ceil)
    return dict(p=p,LP=-res.fun,correlated=v,independent=1-(1-p)**2,ceiling=ceil)

edges=[maxima(p) for p in np.linspace(0,1,151)]
save(name+'-data',edges)


def routing(n,h):
    weights={(0,0,0):1.}
    for i in range(n):
        nxt={}
        for lab,w in weights.items():
            nxt[lab]=nxt.get(lab,0)+w*(1-h)
            for j in range(3):
                new=list(lab)
                new[j]=1
                m=tuple(new)
                nxt[m]=nxt.get(m,0)+w*h/3
        weights=nxt
    return sum(w*(1-(1-r[0])*(1-r[1])) for r,w in weights.items())


def gate(model,h,dark):
    def silent(x):
        if model=='laser':
            return np.exp(-3*x)
        if model=='almost':
            return .005+.994*(1-x)+.001*(1-x)**2
        return (1-x)**model
    a=1-(1-dark)**2*silent(2*h/3)
    b=1-(1-dark)*(silent(h)+2*silent(h/2))/3
    if isinstance(model,int):
        assert abs(routing(model,h)-(1-silent(2*h/3)))<1e-8
    return dict(source=model,h=h,dark=dark,pair=a,average=b,gap=a-b)
scans=[gate(k,h,dark) for k in [0,1,2,3,5,12,'almost','laser']
       for h in [0,.03,.1,.35,2/3,.9,1] for dark in [0,q]]
save(name+'-sources',scans)
# Single photon at and below 2/3. Permute the three thresholds before setting.
cases=[]
for h in [.2,2/3,.7,.9,1]:
    for r in list(rng.dirichlet(np.ones(3),size=24))+[np.array([.5,.5,0])]:
        cuts=[0,1/3]
        for t in h*r:
            cuts.extend([t,2/3-t,t-2/3])
        cuts=np.unique(np.clip(cuts,0,1/3))
        v=(cuts[:-1]+cuts[1:])/2
        T=np.column_stack((v,2/3-v,2/3+v))
        prob=np.zeros(8)
        for cols in permutations(range(3)):
            idx=(T[:,cols]<h*r)@np.array([1,2,4])
            prob+=np.bincount(idx,weights=np.diff(cuts)*.5,minlength=8)
        assert np.max(abs(prob[[1,2,4]]-h*r))<1e-8 or h>2/3
        cases.append(dict(h=h,x=r[0],y=r[1],z=r[2],blank=prob[0],multiple=prob[[3,5,6,7]].sum()))
save(name+'-thresholds',cases)
def test(m):
    N=200000
    row=gate('laser',eta,q)
    a=rng.binomial(N,(1-m)*row['pair'],size=10000)/N
    b=rng.binomial(N,(1-m)*row['average']+m,size=10000)/N
    cutoff=.002+2*np.sqrt(np.log(400)/(2*N))
    return dict(N=N,missing=m,margin=cutoff,expected=row['gap'],mean=(a-b).mean(),
                power=(a-b>cutoff).mean())
save(name+'-power',[test(m) for m in [0,.001,.002,.004,.006,.008,.01,.015,.02]])
fig,(ax,bx)=figure(name,'A shared threshold can rescue two ports. Can it rescue three?',(10.6,3.85))
for key,lab,col in [('ceiling','Best coordinated',blue),('independent','Independent',orange)]:
    ax.plot([r['p'] for r in edges],[r[key] for r in edges],label=lab,color=col)
ax.set(xlabel='Per-port hit probability at fixed brightness',ylabel='Pair sees any mark')
ax.legend(fontsize=8)
hs=np.linspace(0,1,201)
for k,lab,col in [(2,'Two photons',blue),('laser','Ordinary laser, mean 3',orange),(1,'One photon',green)]:
    bx.plot(hs,[gate(k,z,0)['gap'] for z in hs],label=lab,color=col,lw=2)
bx.set(xlabel='Efficiency',ylabel='Excess over threshold limit')
bx.legend(fontsize=8)
finish(fig,name)
