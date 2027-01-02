"""Early load budgets. Independent trinary actions, capacity LP, and finite-speed routing."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.stats import binom
from math import exp
from itertools import product
name='conefill'
rng=np.random.default_rng(79019)
def integral(q,r,h):
    x=np.r_[0.,np.minimum(q,h),h]
    return np.diff(x)@np.maximum.accumulate(np.r_[0.,r])
def price(q,p,h):return sum(integral(t,y,h) for t,y in [(q,p[:,0]),(1-q[::-1],p[::-1,1])])
def brute(q,p,h):
    # Enumerate no mark / A / B for every setting. Each word is charged
    # the smallest two initial fills that meet all its requirements.
    words=np.array(list(product([0,1,2],repeat=len(q))))
    left=(words==1);right=(words==2)
    cost=np.maximum(0,np.where(left,h-q,0).max(axis=1))+np.maximum(0,np.where(right,h-1+q,0).max(axis=1))
    mat=np.vstack((np.ones(len(words)),left.T,right.T))
    lp=linprog(cost,A_eq=mat,b_eq=np.r_[1,p[:,0],p[:,1]],bounds=(0,None))
    assert lp.success
    return lp.fun
menus=[]
for m in range(3,8):
    for i in range(10):
        q=np.sort(rng.random(m))
        if i%2==0:q[0]=0.;q[-1]=1.
        h=rng.choice([1.,.96,.65])
        p=rng.dirichlet([.9,.9,.9],m)[:,:2]
        lp=brute(q,p,h);val=price(q,p,h)
        assert abs(lp-val)<1e-8
        menus.append(dict(size=m,case=i,h=h,LP=lp,envelope=val,error=lp-val))
save(name+'-menus',menus)
data=[]
for h in [1.,.96,.65]:
    for m in [2,4,10,25,50,100,200,400,800,1600,3200]:
        q=np.linspace(0,1,m+1)
        p=np.array([q,1-q]).T
        val=price(q,p,h)
        assert -1e-12<=h*h-val<=2/m
        data.append(dict(h=h,steps=m,grid=val,limit=h*h,difference=h*h-val))
save(name+'-data',data)
# Causal transport on a line. Maximize target energy via the dual reach values
# from every space-time node, then check a forward greedy transport and distances.
route=[]
for intervals in [10,20,80,160]:
    for case,packets in [('bare',[(0,0,.3),(intervals,0,.7)]),
        ('loaded',[(0,0,.3),(intervals,0,.7),(0,0,.7)]),
        ('midpoint',[(0,0,.3),(intervals,0,.7),(intervals//2,0,.7)]),
        ('late',[(0,0,.3),(intervals,0,.7),(0,3*intervals//5,.7)])]:
        mass=np.zeros(intervals+1)
        for t in range(intervals+1):
            if t:
                old=mass.copy();mass[:-1]=old[1:];mass[0]+=old[0];mass[-1]=0.
            for j,s,v in packets:
                if t==s:mass[j]+=v
            reachable=np.eye(1,intervals+1,0).ravel()
            vals=[reachable]
            for k in range(t):
                reachable=np.maximum.reduce([reachable,np.r_[0,reachable[:-1]],np.r_[reachable[1:],0]])
                vals.append(reachable)
            bench=sum(vals[t-s][j]*v for j,s,v in packets if s<=t)
            cone=sum(v for j,s,v in packets if t-s>=j)
            assert abs(bench-cone)<1e-11 and abs(mass[0]-cone)<1e-11
            route.append(dict(case=case,resolution=intervals,t=t/intervals,arrival=mass[0],backward=bench,cone=cone))
save(name+'-transport',route)
# A pulse-dependent choice of reserve cheats the budget. In the honest
# construction derive each lamp's own decision from its threshold.
trials=[]
for h in [1.,.96]:
    for n in [5000,50000,500000]:
        q=rng.random(n)
        u=rng.random(n)
        for case in ['preplaced','informed','empty','capped']:
            if case=='preplaced':
                left=np.maximum(0,h-u);right=np.maximum(0,h-(1-u))
                A=q>u;B=1-q>1-u
            elif case=='informed':
                A=q>u;B=1-q>1-u
                left=np.maximum(0,h-q)*A;right=np.maximum(0,h-1+q)*B
            else:
                left=np.full(n,.325 if case=='capped' else 0.)
                right=left.copy()
                A=q+left>=h;B=1-q+right>=h
            assert not np.any(A&B)
            assert (q[A]+left[A]>=h-1e-12).all() and (1-q[B]+right[B]>=h-1e-12).all()
            used=A*np.maximum(0,h-q)+B*np.maximum(0,h-(1-q))
            score=(A&(q<h))|(B&((1-q)<h))
            if case in ('preplaced','informed') and n==500000:
                assert abs(score.mean()-h*h)<.005 and abs(used.mean()-h**3/3)<.005
            trials.append(dict(case=case,h=h,n=n,fill=(left+right).mean(),draw=used.mean(),
                sole=(A|B).mean(),score=score.mean(),se_score=score.std(ddof=1)/np.sqrt(n),
                se_fill=(left+right).std(ddof=1)/np.sqrt(n)))
save(name+'-trials',trials)
# Per gated preparation. The demonstration uses an ideal energy label on
# a registered photon. Dark-only marks do not count as certified payments.
weights=np.array([.015,.981,.004])
eta=.95;dark=.0002;h=.96
assert weights[1]*eta*(1-dark)**2>.92
det=[]
for q in [.1,.3,.5,.7,.9]:
    neither=left=right=0.
    for k,w in enumerate(weights):
        neither+=w*(1-dark)**2*(1-eta)**k
        left+=w*(1-dark)*(1-q*eta)**k
        right+=w*(1-dark)*(1-(1-q)*eta)**k
    det.append(dict(q=q,blank=neither,A_only=right-neither,B_only=left-neither,both=1-left-right+neither))
save(name+'-patterns',det)
n=600;cut=.75;null=.665;alt=.92*h*h-.015
def hoeff(t):return exp(-2*n*t*t)
assert max(hoeff(cut-null),hoeff(alt-cut))<.01
save(name+'-test',[dict(n=n,h=h,null=null,alt=alt,cut=cut,size=hoeff(cut-null),miss=hoeff(alt-cut),
    binomial_size=binom.sf(450,n,null),binomial_miss=binom.cdf(450,n,alt))])
fig,(a,b)=figure(name,'Before the other pad can help',(11.6,4.2))
for case,col,label in [('bare',blue,'Split pulse alone'),('midpoint',orange,'Extra at midpoint'),('loaded',green,'Extra on pad A')]:
    rows=[r for r in route if r['case']==case and r['resolution']==80]
    a.step([d['t'] for d in rows]+[1.13],[d['arrival'] for d in rows]+[rows[-1]['arrival']],
            where='post',lw=2.25,color=col,label=label,ls={'bare':'-','midpoint':'--','loaded':':'}[case])
a.set(xlabel='Deadline in crossing times',ylabel='Available energy at A in pulse units',
    title='A receives 30% initially',xlim=(0,1.1),ylim=(0,1.85));a.legend(loc='upper left',fontsize=8)
z=np.linspace(0,1,401)
b.fill_between(z,0,z,alpha=.12,color=blue)
b.plot(z,z,lw=2.2,color=blue,label='Probability A pays')
b.plot(z,1-z,lw=2.2,color=orange,label='Probability B pays')
b.annotate('A needs at least 0.7\non 30% of launches',xy=(.3,.3),xytext=(.39,.1),arrowprops=dict(arrowstyle='->',color=gray),fontsize=9)
b.set(xlabel='Fraction sent to A',ylabel='Sole-payment rate',title='One full unit in reserve covers the two areas',xlim=(0,1),ylim=(0,1.04))
b.legend(loc='upper center',fontsize=8)
finish(fig,name)
