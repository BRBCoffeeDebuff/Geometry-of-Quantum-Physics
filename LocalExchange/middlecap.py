"""Compare a continuous two-color flow with a full time-layer transport LP."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.stats import binom
name='middlecap'
rng=np.random.default_rng(80005)
pi=np.pi
def cap(x):
    return np.sin(.5*np.clip(x,0,pi))**2
def angle(t):
    return np.arccos((1-2*t).clip(-1,1))
def bound(a,b,L):
    return np.minimum(np.minimum(cap(a),cap(b)),
                      np.maximum(cap((a+b-L)/2),cap(a)+cap(b)-cap((a+b+L)/2)))
def end(a,b,L):
    return np.minimum(np.minimum(cap(a),cap(b)),
                      np.maximum(cap(np.maximum(a,b)-L),cap(a)+cap(b)-cap(np.minimum(a,b)+L)))
def layer(n,first,last,steps):
    # Each directed stay or nearest-neighbor arc carries either color.
    mass=np.diff(cap(np.linspace(0,pi,n+1)))
    u=np.r_[np.arange(n),np.arange(1,n),np.arange(n-1)]
    v=np.r_[np.arange(n),np.arange(n-1),np.arange(1,n)]
    k,c,e=np.indices((steps,2,len(u))).reshape(3,-1)
    i,j=u[e],v[e]
    nc=len(i)
    col=np.arange(nc)
    # Outgoing by color minus previous incoming. Total arriving at every slice.
    tail=(2*k+c)*n+i
    head=(2*(k+1)+c)*n+j
    carry=k+1<steps
    total=(2*steps+k)*n+j
    mat=coo_matrix((np.r_[np.ones(nc),-np.ones(carry.sum()),np.ones(nc)],
           (np.r_[tail,head[carry],total],np.r_[col,col[carry],col])),
           shape=(3*n*steps,nc)).tocsr()
    rhs=np.zeros(3*n*steps)
    rhs[:first]=mass[:first]
    rhs[n+first:2*n]=mass[first:]
    rhs[2*n*steps:]=np.tile(mass,steps)
    cost=((c==0)&(k==steps-1)&(j<last)).astype(float)
    sol=linprog(cost,A_eq=mat,b_eq=rhs,method='highs',
                options={'primal_feasibility_tolerance':1e-9})
    assert sol.success,sol.message
    return sol.fun,abs(mat@sol.x-rhs).max()
grids=[]
# Angles in twelfths of pi, all mesh aligned.
for u,v,w in [(6,6,4),(6,6,3),(4,7,5),(7,4,5),(8,5,5),(5,8,1)]:
    a,b,L=np.array([u,v,w])*pi/12
    for n in [24,48,96]:
        m=n//12
        value,res=layer(n,u*m,v*m,w*m)
        exact=bound(a,b,L)
        assert abs(value-exact)<pi/n and res<1e-7
        grids.append(dict(a_pi12=u,b_pi12=v,L_pi12=w,bins=n,steps=w*m,
                          lp=value,continuum=exact,error=value-exact,feasibility=res))
print('LP',max(abs(d['error']) for d in grids),flush=True)
trials=[]
n=125000
x=rng.random(n)
def inv(a,t,x):
    # Invert each label's unnormalized CDF. Keep the same rank at each time.
    q=cap(a)
    old=x<q
    rank=np.where(old,x,x-q)
    lo=np.zeros(len(x))
    hi=np.full(len(x),pi)
    for _ in range(39):
        y=(hi+lo)/2
        F=bound(a,y,t)
        left=np.where(old,F,cap(y)-F)<rank
        lo=np.where(left,y,lo)
        hi=np.where(left,hi,y)
    return (lo+hi)/2
for a,b,L in [(pi/2,pi/2,pi/3),(pi/3,7*pi/12,5*pi/12),(2*pi/3,5*pi/12,5*pi/12)]:
    q=cap(a)
    old=x<q
    prev=angle(x)
    stats=[]
    for t in np.linspace(0,L,9)[1:]:
        state=inv(a,t,x)
        speeds=abs(state-prev)/(L/8)
        prev=state
        u=np.sort(cap(state))
        cdf=max((np.arange(1,n+1)/n-u).max(),(u-np.arange(n)/n).max())
        overlap=np.mean(old&(state<=b))
        exact=bound(a,b,t)
        assert cdf<.006 and abs(overlap-exact)<.006 and speeds.max()<1.0001
        trials.append(dict(first_angle=a,last_angle=b,L=t,n=n,exact=exact,
                           joint=overlap,error=overlap-exact,max_step_speed=speeds.max(),
                           uniform_KS=cdf))
# Broken control. The endpoint swap crosses into the other latitude band.
dst=np.select([(x>=.25)&(x<.5),(x>=.5)&(x<.75)],[x+.25,x-.25],x)
broken=[]
for s in np.linspace(0,1,9):
    u=cap((1-s)*angle(x)+s*angle(dst))
    broken.append(dict(stage=s,n=n,middle_mass=np.mean((u>=.375)&(u<=.625)),
                       uniform_target=.25,AA=np.mean((x<=.5)&(u<=.5))))
assert broken[4]['middle_mass']>.44
rows=[]
for t in np.linspace(0,pi/2,241):
    rows.append(dict(L=t,endpoint=end(pi/2,pi/2,t),continuous=bound(pi/2,pi/2,t),
                     rotation=.5-t/(2*pi),flux_only=max(0,.5-t/4),independent=.25))
risk=[dict(n=5000,min_ideal=bound(pi/2,pi/2,.75),highest_rejection_count=1399,
           false_reject=binom.cdf(1399,5000,bound(pi/2,pi/2,.75)-.01),
           miss=binom.sf(1399,5000,.26))]
assert risk[0]['false_reject']<.01 and risk[0]['miss']<.01
for key,table in [('data',rows),('grid',grids),('trials',trials),('broken',broken),('risk',risk)]:
    save(name+'-'+key,table)
fig,(a,b)=figure(name,'What must pass through the middle of the reset?',(10.8,4.2))
for tag,label,col in [('endpoint','endpoints only',gray),('continuous','uniform throughout',blue),('rotation','rigid turn',orange)]:
    a.plot([d['L']*180/pi for d in rows],[d[tag] for d in rows],label=label,color=col)
a.axhline(.25,ls='--',color=green,label='independent')
a.set(xlim=(0,90),ylim=(0,.53),xticks=[0,15,30,45,60,75,90],xlabel='Allowed angular travel (degrees)',ylabel='Lowest AA rate, balanced choices')
a.legend(loc='lower left',fontsize=8)
b.plot([r['stage'] for r in broken],[r['middle_mass'] for r in broken],'o-',color=orange,label='shortest interval swap')
b.axhline(.25,ls='--',color=blue,label='uniform throughout')
b.set(xlabel='Fraction of the swap completed',ylabel='Mass in the central quarter of area',ylim=(.2,.56))
b.legend(loc='upper right',fontsize=8)
finish(fig,name)
print('KS',max(d['uniform_KS'] for d in trials),'error',max(abs(d['error']) for d in trials))
