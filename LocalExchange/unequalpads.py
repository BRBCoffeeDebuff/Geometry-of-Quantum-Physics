"""Two reserve tests with no restriction on the law of the initial division."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import linprog
from scipy.stats import binom
rng=np.random.default_rng(81001)
name='unequalpads'
# Optimize separately on each possible pair of pad demands.
def solve(credits,wins,total=1.,weights=(.5,.5)):
    A=np.zeros((3,4))
    A[0,:2]=1
    b=[total]
    for j,(q,y) in enumerate(zip(credits,wins)):
        A[j+1,1-int(y)]=-1.
        A[j+1,2+j]=-1.
        b.append(-(1-q if y else q))
    fit=linprog([0.,0.,*weights],A_ub=A,b_ub=b,method='highs')
    assert fit.success
    return fit.fun,fit.x
sectors=[]
checks=[]
for p,r in [(.25,.5),(.25,.25),(.18,.43),(.04,.5),(.3,.49)]:
    for flip in [False,True]:
        q2=1-r if flip else r
        for budget in [1.,1.01,1.2,1.25]:
            for u in [False,True]:
                for v in [False,True]:
                    val,x=solve([p,q2],[u,v],budget)
                    answer=.5*max(0,1+q2-p-budget) if u and not v else 0.
                    assert abs(val-answer)<1e-11
                    sectors.append(dict(p=p,q2=q2,budget=budget,A1=int(u),A2=int(v),
                                   R_A=x[0],R_B=x[1],value=val,formula=answer))
grid=[]
# All possible overlaps are scanned, including ones not attained geometrically.
for m in [9,21,49,101]:
    best=[-1]
    for i in range(m+1):
        p=.5*i/m
        j=np.arange(i,m+1)
        r=.5*j[:,None]/m
        t=p*np.arange(m+1)[None,:]/m
        merit=.5*np.minimum((r-p)*(p-t),(1-r-p)*t)
        row,col=np.unravel_index(np.argmax(merit),merit.shape)
        if merit[row,col]>best[0]:
            best=[merit[row,col],p,r[row,0],t[0,col]]
    grid.append(dict(m=m,value=best[0],p=best[1],r=best[2],t=best[3],bound=1/64))
N=480000
rho=np.sqrt(rng.random(N))
angle=rng.uniform(0,2*np.pi,N)
X=np.stack([rho*np.cos(angle),rho*np.sin(angle),np.sqrt(1-rho*rho)],axis=1)
J=rng.integers(0,2,N)
s=np.array([0.,0.,1.])
def axis(p,h):
    return np.array([2*np.sqrt(p*(1-p))*np.cos(h),2*np.sqrt(p*(1-p))*np.sin(h),2*p-1])
trials=[]
for p,r,h in [(.25,.5,np.pi/2),(.25,.5,0.),(.25,.25,np.pi/2),(.18,.43,1.16)]:
    a=X@axis(p,0)>0
    b=X@axis(r,h)>0
    t=np.mean(a&b)
    assert max(abs(a.mean()-p),abs(b.mean()-r))<.004
    for flip in [False,True]:
        Q=1-r if flip else r
        c=(~b if flip else b)
        wins=np.where(J==0,a,c)
        q=np.where(J==0,p,Q)
        # Hold enough for the most demanding request at each site.
        needA=np.maximum(a*(1-p),c*(1-Q))
        needB=np.maximum((~a)*p,(~c)*Q)
        # Protect first choice when the two requirements exceed one.
        R=needA
        loss=np.maximum(0,np.where(wins,1-q-R,q+R-1))
        price=.5*(Q-p)*np.mean(a&~c)
        assert abs(loss.mean()-price)<.0015
        if p==.25 and r==.5 and h>1:
            assert abs(t-.125)<.004 and abs(loss.mean()-1/64)<.0015
            assert abs(np.mean(loss>.08)-1/16)<.004
        trials.append(dict(p=p,r=r,azimuth=h,flip=int(flip),overlap=t,
                     conflict=np.mean(a&~c),short_mean=loss.mean(),estimate=price,
                     flag=(loss>.08).mean(),mean_sufficient=(needA+needB).mean(),
                     max_sufficient=(needA+needB).max()))
# Vary the crossing angle. Separate quadrature of t from angular sampling.
data=[]
for alpha in np.linspace(0,np.pi,37):
    a=X@axis(.25,0)>0
    b=X@axis(.5,alpha)>0
    t=np.mean(a&b)
    # At fixed azimuth f, rare sign requires cos(f)>0 and rho^2>1/(1+3 cos(f)^2).
    f=(np.arange(16384)+.5)*2*np.pi/16384
    w=3*np.maximum(np.cos(f),0.)**2
    q=np.mean((w/(1+w))*(np.cos(f-alpha)>0))
    assert abs(t-q)<.004
    data.append(dict(azimuth=alpha,overlap=t,quadrature=q,
             cost_same=.125*(.25-q),cost_flip=.125*q,minimum=.125*min(q,.25-q)))
# A fixed source and a separately prepared reserve that cannot predict the output.
V=rng.random(N)
q=np.where(J==0,.25,.5)
for label,R,win in [('pure_half',np.full(N,.5),V<q),('common_threshold',V,V>1-q)]:
    lack=np.maximum(0.,np.where(win,1-q-R,q+R-1))
    checks.append(dict(case=label,n=N,mean=lack.mean(),flag=np.mean(lack>.08),
                  A1=win[J==0].mean(),A2=win[J==1].mean()))
risk=[dict(n=500,critical=9,low=.05,high=.003,miss=binom.cdf(9,500,.05),
           false_balance=binom.sf(9,500,.003))]
for key,vals in [('data',data),('trials',trials),('grid',grid),('lp',sectors),
                 ('controls',checks),('risk',risk)]:
    save(name+'-'+key,vals)
fig,(a,b)=figure(name,'The same spare pulse must cover either question',(11.2,4.18))
z=np.linspace(-1,1,600)
w=np.sqrt(1-z*z)
a.fill_betweenx(z,-w,w,color=blue,alpha=.18)
a.fill_betweenx(z[z<0],.5*w[z<0],w[z<0],color=orange,alpha=.74)
a.plot(.5*w,z,color=gray)
a.axhline(0,color=gray)
a.text(-.2,.47,'A on the 50/50 setting',ha='center',fontsize=9)
a.text(-.22,-.35,'B on the 50/50 setting',ha='center',fontsize=9)
a.annotate('Conflict',xy=(.66,-.39),xytext=(.65,-.91),arrowprops={'arrowstyle':'->'},fontsize=9)
a.set(aspect='equal',xlabel='Right segment selects A at 25/75',xticks=[],yticks=[])
x=np.degrees([r['azimuth'] for r in data])
for key,lab,col in [('cost_same','one wiring',gray),('cost_flip','reversed',orange),
                    ('minimum','less expensive choice',blue)]:
    b.plot(x,[100*r[key] for r in data],label=lab,color=col,lw=3 if key=='minimum' else 1.4)
b.set(xlabel='Angle between the two transverse directions (°)',
      ylabel='Minimum mean shortfall (% of pulse)',ylim=(0,4.2))
b.legend(loc='upper center',ncol=2,fontsize=8)
finish(fig,name)
print(risk,checks,trials[:2])
