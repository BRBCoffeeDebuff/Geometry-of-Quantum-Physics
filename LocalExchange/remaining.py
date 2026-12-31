"""Stationary recovery bounds and a clocked reset simulated independently."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog,brentq
from scipy.sparse import coo_matrix
from math import sqrt,log
data,checks=[],[]
def minimum(w,t):
    n=np.floor(t)
    return w**(n+1)/(w+(1-w)*(t-n))
def tail(w,t,a):
    n=np.floor(t)
    r=t-n
    cost=(np.minimum(a,r)+w*np.maximum(0.,r-a))/(a+(1-a)*w)
    return w**n*(1-(1-w)*cost)
def lp(w,M,h):
    # Four independent periods, the last repeated geometrically thereafter.
    n=4*M
    weights=np.ones(n)
    weights[-M:]=1/(1-w)
    c=weights.copy()
    c[:h]=0
    i=np.repeat(np.arange(n),M)
    j=i+np.tile(np.arange(1,M+1),n)
    back=j>=n
    j[back]-=M
    s=np.arange(n*M)
    A=coo_matrix((np.r_[np.full(len(i),w),-np.where(back,w,1.)],
                  (np.r_[s,s],np.r_[i,j])),shape=(len(s),n)).tocsr()
    R=linprog(c,A_ub=A,b_ub=np.zeros(len(s)),A_eq=[weights],b_eq=[1],method="highs",
              options=dict(primal_feasibility_tolerance=1.e-10,dual_feasibility_tolerance=1.e-10))
    assert R.success and (A@R.x).max()<1.e-9
    return R.fun
for w in [.98,.5]:
    a=sqrt(w)/(1+sqrt(w))
    for m in [4,12,36,72]:
        for h in [m//4,m,m+m//3,2*m+3*m//4,3*m]:
            val=lp(w,m,h)
            expected=minimum(w,h/m)
            assert abs(val-expected)<1.e-8
            checks.append(dict(test="grid",w=w,n=m,horizon=h/m,computed=val,limit=expected))
    for t in np.arange(0,3.01,.01):
        opt=minimum(w,t)
        v=tail(w,t,a)
        assert abs(tail(w,t,t%1)-opt)<1.e-12 and min(v,w**t)>opt-1.e-12
        data.append(dict(w=w,H=t,infinite_floor=opt,exponential=w**t,least_mean=v,
                         fixed_quarter=tail(w,t,.25)))
w=.98
first=brentq(lambda u:minimum(w,u)-.001,0,500)
print("100, time at .001, corresponding exponential time",minimum(w,100),first,log(.001)/log(w))
for t in [100.,first,342.]:
    checks.append(dict(test="long gate",w=w,n=0,horizon=t,computed=w**t,limit=minimum(w,t)))

rng=np.random.default_rng(611921)
# Exact exponential decay between successive impulses at 0.05 ns intervals.
def run(x,reset,base=0.):
    y=[]
    for i,v in enumerate(x):
        if i==reset: base=0.
        base=base*w**.05+v
        y.append(base)
    return np.array(y)
for cut in [120,-1]:
    worst=-1.
    for rep in range(300):
        x=np.zeros(220)
        x[:95]=rng.uniform(0,1,95)
        delay=int(rng.integers(0,21))
        past=rng.uniform(0,200)
        a=run(x,cut,past)
        b=run(w*np.roll(x,delay),cut,past)
        worst=max(worst,np.max(b-a))
    assert worst<=1.e-9
    checks.append(dict(test="shared past",w=w,n=300,horizon=cut,computed=worst,limit=0.))
x=np.zeros(220)
x[110]=1
late=w*np.roll(x,20)
A=run(x,120)
B=run(late,120)
assert np.max(B[:120]-A[:120])<=0 and B[130]>A[130]+.95
checks.append(dict(test="across reset",w=w,n=1,horizon=120,computed=B[130]-A[130],limit=0.))
bias=run(late,-1,.01)-run(x,-1)
assert bias[130]>0.
checks.append(dict(test="unequal past",w=w,n=1,horizon=130,computed=bias[130],limit=0.))
save("remaining-data",data)
save("remaining-tests",checks)
fig,(a,b)=figure("remaining","A slow response and a scheduled reset are different operations",size=(10,3.9))
keep=[r for r in data if r['w']==.5]
for k,c,s in [("infinite_floor",blue,"Floor at each closing time"),("least_mean",orange,"Shortest mean lag"),("fixed_quarter",green,"Fixed first drop at 0.25")]:
    a.plot([r["H"] for r in keep],[r[k] for r in keep],label=s,color=c,lw=1.8)
a.legend(fontsize=8)
a.set(xlabel="Closing time / maximum delay",ylabel="Response area remaining",title="50% transmission")
time=np.arange(len(A))*.05
b.step(time,A,where="post",lw=2,color=blue,label="Open")
b.step(time,B,where="post",lw=2,color=orange,label="Filtered, 1 ns later")
b.axvline(6,color=gray,ls="--",lw=1,label="Reset")
b.set(xlim=(5,9.2),ylim=(-.05,1.32),xlabel="Time (ns)",ylabel="Stored signal (relative)",title="98% transmission")
b.legend(ncol=2,fontsize=8)
finish(fig,"remaining")
