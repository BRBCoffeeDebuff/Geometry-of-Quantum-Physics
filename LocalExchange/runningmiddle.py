"""Forecast settled payment deviations using only the past cumulative readings."""
import itertools
from functools import lru_cache
from scipy.optimize import linprog
from common import np,save,figure,finish,blue,green,orange,gray

name = "runningmiddle"
rng = np.random.default_rng(81018)
tol = 1e-10


def audit(x,width=1.):
    low = np.minimum.accumulate(x,axis=-1)
    high = np.maximum.accumulate(x,axis=-1)
    span = high-low
    g = ((low+high-2*x)/width)[...,:-1]
    d = np.diff(x,axis=-1)
    v = (width-high+x)*(width-x+low)
    extra = np.diff(span,axis=-1)*(width-span[...,1:])
    slack = width*g*d-d**2-(np.diff(v,axis=-1)+extra)
    assert np.max(abs(slack))<tol
    assert np.max(abs(g))<=1+tol and np.max(span)<=width+tol
    return g,d


# Independent minimax optimization, normalized cumulative levels on a lattice.
policy=[]
@lru_cache(None)
def minimax(n,j,left,right):
    if j==0:
        return 0.
    A,y=[],[]
    for step in range(right-n,n-left+1):
        next_l = max(0,left+step)
        next_r = max(0,right-step)
        loss = (step/n)**2 + minimax(n,j-1,next_l,next_r)
        A.append([-step/n,-1.])
        y.append(-loss)
    sol=linprog([0.,1.],A_ub=A,b_ub=y,bounds=[(-1,1),(None,None)])
    assert sol.success
    forecast,risk = sol.x
    assert abs(forecast-(right-left)/n)<tol
    assert abs(risk-(1-left/n)*(1-right/n))<tol
    policy.append(dict(divisions=n,horizon=j,left=left,right=right,signal=forecast,risk=risk))
    return risk


for n in [3,6,10]:
    for l in range(n+1):
        for r in range(n-l+1):
            minimax(n,6,l,r)
save(name+"-policy",policy)

enum=[]
for steps in range(1,8):
    x = np.array(list(itertools.product(np.arange(5)/4.,repeat=steps+1)))
    g,d = audit(x)
    cost = ((d-g)*d).sum(1)
    assert cost.max()==1.
    enum.append(dict(steps=steps,tested=len(x),maximum_cost=cost.max(),
                     mean_cost=cost.mean(),mean_score=(d*g).sum(1).mean()))
save(name+"-paths",enum)

# Train measures the aggregate paid into both output pads. Sign does not enter.
def experiment(initial,p,steps):
    flip = rng.random((len(initial),steps))<p
    side = (initial[:,None]+np.cumsum(flip,axis=1))%2
    return np.column_stack([initial,side]).astype(float)


seqs=[]

def run(label,x,shared=True,width=1.):
    d=np.diff(x,axis=1)
    if shared:
        g,meas=audit(x,width)
        assert np.allclose(meas,d)
    else:
        h=np.maximum.accumulate(x,axis=1)
        l=np.minimum.accumulate(x,axis=1)
        g=np.clip(((h+l-2*x)/width)[:,:-1],-1,1)
    scores=np.sum(g*d,axis=1)
    q=np.sum(d*d,axis=1)
    z = x.shape[1]-1
    if shared:
        assert (q/width-scores).max()<=width+tol
    for i in range(z):
        seqs.append(dict(model=label,launch=i+1,before=x[0,i]-x[0,0],
                         forecast=g[0,i],paid=2+d[0,i],score=g[0,i]*d[0,i]))
    return dict(model=label,trains=len(x),length=z,mean_payment=2+d.mean(),variation=q.mean()/z,
                mean_score=scores.mean()/z,threshold=np.sqrt(2*z*np.log(100.)),
                fraction_above=np.mean(scores>np.sqrt(2*z*np.log(100.))),
                outside_store=np.mean(np.ptp(x,axis=1)>width+tol))


trials=[]
for N in [512,8192]:
    for j in [128,1024]:
        nblock=256
        entry=[]
        for _ in range(N//nblock):
            x=experiment(rng.integers(0,2,nblock),.125,j)
            a=run("reused",x)
            f=rng.choice([-1.,0.,1.],p=[.0625,.875,.0625],size=(nblock,j))
            fresh=run("fresh",np.cumsum(np.column_stack([np.zeros(nblock),f]),axis=1),False)
            entry.append([a,fresh])
        for k in [0,1]:
            row=entry[0][k].copy()
            row["trains"]=N
            for field in ["mean_payment","variation","mean_score","fraction_above","outside_store"]:
                row[field]=np.mean([v[k][field] for v in entry])
            target = (.125-(1-.875**j)/j) if k==0 else 0.
            row["expected_score"]=target
            trials.append(row)
            if N==8192:
                assert abs(row["mean_score"]-target)<.005
save(name+"-trials",trials)
seqs.clear()

steps=1024
x=experiment(np.array([0]),.125,steps)
data=[run("shared",x),run("no_motion",np.zeros_like(x)),
      run("uncorrelated_lags",np.array([np.arange(steps+1)//8%2],float)),
      run("once",np.array([[0.]+[1.]*steps])),
      run("alternate",np.array([np.arange(steps+1)%2],float))]
u=np.linspace(0.,1.,steps+1)
nonstationary=rng.uniform(size=(128,steps+1))*u[None,:]
data.append(run("expanding",nonstationary))
# A bounded cumulative error widens the allowed span. It can also create fake scores.
e=.02
error=e*(2*(np.arange(steps+1)%2)-1)
data.append(run("readout_only",np.array([error]),width=1+2*e))
data.append(run("imperfect",x+error,width=1+2*e))
# Known store position gives a valid first direction on the two-level chain.
true_sign=1-2*x[0,:-1]
assert np.all(true_sign*np.diff(x[0]) == np.diff(x[0])**2)
save(name+"-data",data)
save(name+"-trace",seqs)
print(trials[-2:])
fig,(ax,h)=figure(name,"What can the past tell us about the next deposit?",(10.6,4.02))
seg=np.arange(41)
ax.step(seg,x[0,seg],where="post",label="Cumulative excess",color=blue)
g,d=audit(x)
ax.scatter(seg[1:],g[0,:40],s=15,color=orange,label="Forecast before launch")
ax.set(xlabel="Launch",yticks=[-1,0,1],ylim=(-1.25,1.55),title="After a jump, expect a return")
ax.legend(fontsize=8,ncol=2,loc="upper center")
j=np.arange(1,steps+1)
h.plot(j,np.cumsum(g[0]*d[0]),color=blue,label="Visible forecast score")
h.plot(j,np.cumsum(d[0]**2),color=orange,ls="--",label="Squared deviations")
h.plot(j,.125*j-(1-.875**j),color=green,lw=1.5,label="Expected score")
h.scatter(j[-1],np.sqrt(2*steps*np.log(100)),s=30,color=gray,label="Fixed final 1% cutoff")
h.set(xlabel="Launch",ylabel="Cumulative value (width one)",title="A reused store leaves a measurable pattern")
h.legend(fontsize=8)
finish(fig,name)
