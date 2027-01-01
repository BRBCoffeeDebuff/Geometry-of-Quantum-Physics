"""Mixed slope of two independently tilted stages and direct moment constraints."""
from fractions import Fraction as F
from itertools import product
from scipy.optimize import linprog
from common import np,save,figure,finish,blue,orange,green,gray
name='mixedfork'
eps=1e-9
rng=np.random.default_rng(73024)
mu=.75
def moments(y):
    x=y.sum(axis=1)
    a=y[:,0]+y[:,1]-y[:,2]-y[:,3]
    d=y[:,0]-y[:,1]
    e=y[:,2]-y[:,3]
    return np.stack((x,a*a,d*d+e*e,a*(d*d-e*e),x*x,x*(x-1)**2),axis=1)
def record(v):
    t,a,b,m,q,r=v.T
    return m+t-(2*a+4*b)/3
data,sharp,checks,fd,trials,robust,power=[],[],[],[],[],[],[]
# Linear programs allow any distribution of readings, with no path restriction.
for den,L in [(2,1.5),(4,1.5),(6,1.5),(12,1.5),(12,5/3),(4,2)]:
    k=round(L*den)
    pts=np.array([(a,b,c,d) for a in range(k+1) for b in range(k-a+1)
                for c in range(k-a-b+1) for d in range(k-a-b-c+1)],float)/den
    stats=moments(pts)
    q=record(stats)
    x=stats[:,0]
    if L<=1.5:
        lo=x<=4/3
        assert min(q)>-eps and min(q[lo]-stats[lo,-1])>-eps
        assert min(16*q[~lo]-stats[~lo,3])>-eps
    for common in [0,1]:
        goal=np.ones(4+common)*mu
        lp=linprog(-stats[:,-1],A_eq=np.vstack((stats[:,:len(goal)].T,np.ones(len(pts)))),
                  b_eq=np.r_[goal,1.],method='highs')
        assert lp.success
        if L<=1.5 or common:
            assert abs(lp.fun)<eps
        else:
            assert -lp.fun>eps
        checks.append(dict(denominator=den,cap=L,points=len(pts),common_phase=common,
                           min_certificate=min(q),max_departure=-lp.fun))
# Direct adversarial continuously distributed readings, plus sub-threshold perturbations.
random=rng.dirichlet(np.full(4,.33),size=100000)*rng.uniform(0,1.5,(100000,1))
test=moments(random)
q=record(test)
assert min(q)>-eps
lo=test[:,0]<=4/3
assert min(q[lo]-test[lo,-1])>-eps
assert min(16*q[~lo]-test[~lo,3])>-eps
ideal=np.array([mu]*5+[0.])
for ratio in [1e-7,1e-5,.001,.01,.10,.50,1.]:
    for label,dist in [('continuous',test.mean(0)),
                       ('split',moments(np.array([[.75,0,.75,0]]))[0]),
                       ('half',moments(np.array([[.5,0,0,0.]]))[0])]:
        vec=(1-ratio)*ideal+ratio*dist
        t,a,b,m,g,v=vec
        q=max(0,record(vec))
        bound=q+.25*(abs(m-t)+16*q+7/3*np.sqrt(t*q))
        assert v<bound+eps
        robust.append(dict(fraction=ratio,model=label,departure=v,certificate=q,upper=bound))
# Rational family immediately above the threshold. Raw moment equations are exact.
for r in (F(1000001,1000000),F(101,100),F(21,20),F(11,10),F(5,4),F(3,2),F(7,4)):
    b=3*r/(1+r)
    a=F(3,4)
    p=a/r**3
    z=a*(1-1/r**2)/b
    assert p+z<=1 and 1<r<b
    v=[p*r+z*b,p*r*r+z*b*b/3,p*r*r+z*b*b/3,p*r**3]
    assert v==[a]*4
    # Explicit leaf patterns. Reflections do not change the four moments.
    vals=moments(np.array([[float(r),0,0,0],[float(b/2),float(b/2),0,0],
                           [float(b/2),0,float(b/2),0],[0,0,0,0]]))
    table=np.array([float(p),float(z/3),float(2*z/3),float(1-p-z)])@vals
    assert max(abs(table[:4]-mu))<eps and table[-1]>0
    sharp.append(dict(exclusive=str(r),upper=str(b),p_exclusive=str(p),p_upper=str(z),
                      p_vacuum=str(1-p-z),second=table[4],departure=table[5]))
# Test local product laws, common control and shared memory by direct enumeration.
def table(label,r,s):
    prior=[(0,.25),(1.,.75)] if label=='ordinary' else [(.5,.75),(1.5,.25)]
    out=[]
    for t,p in prior:
        for a,b in product([-1,1],repeat=2):
            if label=='joint':
                # Ordinary route with affine correction in amount, as in 73W.
                base=(1+a*r)*(1+a*b*s)/4
                k=.25+t*(base-.25)
            else:
                delta=np.sqrt(.5) if label=='memory' and t==.5 else 0
                k=sum((1+a*(t+h*delta)*r)*(1+a*b*(t-h*delta)*s)/8 for h in [-1,1])
            assert k>=-eps
            out.append((t,a,b,p*k))
    t,a,b,p=np.array(out).T
    assert abs(p.sum()-1)<eps
    return t,a,b,p
def average(label,r,s):
    t,a,b,p=table(label,r,s)
    return np.array([t@p,(t*a)@p,(t*a*b)@p,(t*b)@p])
for label in ('ordinary','local','joint','memory'):
    t,a,b,p=table(label,0.,0.)
    M=p@t**3
    target=.9375 if label=='local' else .75
    data.append(dict(case=label,mean=p@t,second=p@t**2,third=M,p_mixed=target,
                     extra_term=target-M,departure=p@(t*(t-1)**2)))
    for h in [.0005,.02,.1,.2,.4,.6]:
        if label=='joint' and h>.4:
            continue
        both=sum(i*j*average(label,h*i,h*j)[3] for i,j in product([-1,1],repeat=2))/(4*h*h)
        first=(average(label,h,0)[1]-average(label,-h,0)[1])/(2*h)
        second=(average(label,0,h)[2]-average(label,0,-h)[2])/(2*h)
        assert max(abs(first-mu),abs(second-mu),abs(both-target))<eps
        fd.append(dict(case=label,step=h,root=first,children=second,mixed=both))
def cutoff(n):
    return .015+(3/.6**2)*np.sqrt(np.log(1000)/(2*n))
for n in (1000,50000):
    for label in ('ordinary','local','memory'):
        t=rng.choice([0,1] if label=='ordinary' else [.5,1.5],p=[.25,.75] if label=='ordinary' else [.75,.25],size=n)
        i,j,k=rng.choice([-1,1],size=(3,n))
        offset=k*np.sqrt(.5)*(t==.5) if label=='memory' else 0.
        a=np.where(rng.random(n)<.5*(1+.6*i*(t+offset)),1,-1)
        b=np.where(rng.random(n)<.5*(1+.6*j*a*(t-offset)),1,-1)
        est=t*b*i*j/.6**2
        true=.9375 if label=='local' else .75
        se=np.sqrt(mu/.6**4-true**2)/np.sqrt(n)
        assert abs(est.mean()-true)<5*se+.0001
        direct=t*(t-1)**2
        trials.append(dict(case=label,n=n,response=est.mean(),expected=true,standard_error=se,
                           critical=mu+cutoff(n),reject=int(est.mean()>mu+cutoff(n)),
                           direct=direct.mean(),mean=t.mean()))
for n in (100,1000,10000,30000,50000,100000):
    short=.015+.375*np.sqrt(np.log(1000)/(2*n))
    power.append(dict(n=n,response_margin=cutoff(n),direct_margin=short,
                      response_power=int(2*cutoff(n)<3/16),direct_power=int(2*short<3/16)))
for tag,rows in zip(('data','family','checks','steps','trials','errors','power'),
                    (data,sharp,checks,fd,trials,robust,power)):
    save(name+'-'+tag,rows)
fig,(ax,bx)=figure(name,'When two successive turns can identify a unit',(10.6,4.2))
r=np.linspace(1,2,500,endpoint=False)
up=3*r/(r+1)
gap=.75*((r-1)**2/r**2+(1-1/r**2)*(up-1)**2)
ax.axvspan(1.32,1.5,color=green,alpha=.12)
ax.axvline(1.5,color=green,ls='--',lw=1)
ax.plot(up,gap,lw=2,color=orange,label='Fractional examples')
ax.set(xlim=(1.32,2),ylim=(-.02,.82),xlabel='Ceiling on total action',ylabel='Mean of T(T − 1)²',title='Matching all three response averages')
ax.text(1.41,.29,'Forced\\nzero'.replace('\\n','\n'),ha='center',color=green)
ax.legend(loc='upper left',fontsize=9)
xx=np.arange(3)
rows=trials[-3:]
bx.bar(xx-.17,[v['response'] for v in rows],width=.34,color=blue,label='Two controls')
bx.bar(xx+.17,[v['direct'] for v in rows],width=.34,color=orange,label='Direct departure')
bx.axhline(mu+cutoff(50000),color=gray,lw=1,ls='--',label='Response cutoff')
bx.set(xticks=xx,xticklabels=['Ordinary','Fractional','With memory'],ylim=(0,1.35),
       title='50,000 simulated launches per case',ylabel='Estimated value')
bx.legend(loc='upper center',fontsize=9,ncol=2)
finish(fig,name)
