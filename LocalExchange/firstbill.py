"""90Z. First response, unknown payout, mean curve and reserve calibration."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

name='firstbill'
rng=np.random.default_rng(90026)
prog=[]
for n in [3,5,9,17,31,65]:
    t=(np.arange(n)+.5)/n
    # Unknown conditional probabilities over reserve values 0 ... 1.
    r=np.unique(np.round(np.r_[np.linspace(0,1,15),1-t],14))
    p=len(r)
    cost=(t[:,None]+r-1)**2
    # Constrain the cumulative conditional payments at all grid stops.
    H=np.kron(np.eye(n),np.ones((1,p)))
    G=np.tri(n)@(H*(t[:,None]+r).ravel())
    F=csr_matrix(np.vstack([H,G]))
    lo,hi=[linprog(sign*cost.ravel()/n,A_eq=F,b_eq=np.r_[np.ones(n),np.arange(1,n+1)],
                   method='highs') for sign in [1,-1]]
    assert lo.success and hi.success and abs(lo.fun)<1e-8
    assert abs(hi.fun+np.mean(t*(1-t)))<1e-8
    prog.append(dict(n=n,lowest=lo.fun,highest=-hi.fun,analytic=np.mean(t*(1-t)),mesh=-hi.fun-1/6))
save(name+'-data',prog)
curves,control=[],[]
N=400000
for frac in [0,.2,.5,1]:
    t=rng.random(N)
    r=np.where(rng.random(N)<frac,(rng.random(N)<1-t).astype(float),1-t)
    y=r+t
    for x in np.linspace(0,1,21):
        a=t<=x
        b=(1-t)<=1-x
        assert np.all(a^b)
        for label,hit,amount,Q in [('first',a,y,x),('second',b,2-y,1-x)]:
            result=hit*amount
            curves.append(dict(random=frac,side=label,stop=Q,rate=hit.mean(),mean=result.mean(),
                               std_error=result.std()/np.sqrt(N),expected=Q))
    start=1-t
    delayed=1+(2*rng.integers(0,2,N)-1)*start
    assert np.all(delayed<=start+1+1e-10)
    control.append(dict(random=frac,mean=y.mean(),mean_square=np.mean((y-1)**2),
                        reserve_square=np.mean(r*r),expected=frac/6,
                        predicted=np.mean(r*r)-1/3,delayed=np.mean((delayed-1)**2)))
save(name+'-curve',curves)
save(name+'-control',control)
power=[]
n=2000
limit=.02+.01+np.sqrt(np.log(200)/(2*n))
for frac in [0,.1,.25,.35,.4,.5,1]:
    values=[]
    for _ in range(40):
        t=rng.random((250,n))
        r=np.where(rng.random(t.shape)<frac,(rng.random(t.shape)<1-t).astype(float),1-t)
        values.extend(((r+t-1)**2).mean(axis=1))
    power.append(dict(random=frac,mean=frac/6,cut=limit,power=np.mean(np.array(values)>limit)))
save(name+'-power',power)
fig,(ax,bx)=figure(name,'The same mean can hide a whole range of payments',(10.8,3.9))
for f,color,mark in [(0,green,'o'),(1,orange,'x')]:
    v=[row for row in curves if row['side']=='first' and row['random']==f]
    ax.plot([r['stop'] for r in v],[r['mean'] for r in v],color=color,marker=mark,
            ls='none',label='Fixed payment' if not f else 'Variable payment',markersize=6)
ax.plot([0,1],[0,1],ls='--',color=gray,lw=1)
ax.set(xlabel='Energy admitted before stopping',ylabel='Mean delivered to the load')
ax.legend(fontsize=8)
t=rng.random(1700)
r=(rng.random(len(t))<1-t).astype(int)
bx.scatter(t,t+r,s=5,alpha=.36,color=orange,label='Randomly loaded full or empty')
bx.axhline(1,color=green,label='Loaded to the exact shortfall')
bx.set(xlabel='Energy admitted at the mark',ylabel='Energy paid on that launch',ylim=(-.05,2.4))
bx.legend(fontsize=8,loc='upper center')
finish(fig,name)
