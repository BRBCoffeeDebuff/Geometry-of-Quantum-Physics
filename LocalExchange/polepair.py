"""Arbitrary correlated monotone thresholds, one open input added, and two pole checks."""
from common import np,save,blue,green,orange,gray,figure,finish
from fractions import Fraction
from math import exp
from scipy.optimize import linprog
name='polepair'
rng=np.random.default_rng(79017)
def ab(x):return x**3/(2-x-x**3),2*(1-x)/(x*x+x+2)
def score(x,k,l,c):
    a,b=ab(x)
    return (1+a)*2*(k-l)/3+b*(1-2*k/3)+(2-b)*(1-c)
# Exact coefficient check for the extremal cubic in ascending powers of y.
polys=[]
for x in [Fraction(i,100) for i in range(1,100)]:
    a,b=ab(x)
    p=[a,-a,b-1-a,1+a]
    q=[a/x**2,1+a]
    v=[x*x,-2*x,Fraction(1)]
    prod=[sum(q[j]*v[k-j] for j in range(2) if 0<=k-j<3) for k in range(4)]
    assert p==prod and min(q)>0
    polys.append(dict(point=float(x),alpha=float(a),beta=float(b),constant=str(q[0]),slope=str(q[1])))
save(name+'-factors',polys)
# Build threshold columns from probabilities under both random projections.
lp=[]
for m in [10,30,60]:
    u,y,closed=np.meshgrid(np.arange(-m,m+1)/m,np.arange(m+1)/m,[0,1],indexing='ij')
    u,y,closed=[v.ravel() for v in (u,y,closed)]
    def yes(t):return np.where(closed,t>=y,t>y).astype(float)
    c=yes(u)-yes(-u)
    b=(1-y)/2;h=b*b;k=6*(b-h)
    l=1.5*u*(1-y*y)
    M=np.array([0*u+1,k,l,c])
    for x in [.2,.5,.7,.9]:
        gap=score(x,k,l,c)-(1-u)
        assert gap.min()>-1.e-12
        for w in [[.30,.7,0],[.52,.4,.08],[.87,.10,.03]]:
            columns=[np.where((u==1)&(y==0))[0][0],
                     np.where((u==x)&(y==x)&(closed==1))[0][0],
                     np.where((u==-1)&(y==1)&(closed==0))[0][0]]
            target=M[:,columns]@w
            sol=linprog(u,A_eq=M,b_eq=target,bounds=(0,None))
            r=score(x,*target[1:])
            assert sol.success and abs(1-sol.fun-r)<1e-8
            lp.append(dict(mesh=m,point=x,w0=w[0],w1=w[1],w2=w[2],K=target[1],L=target[2],C=target[3],
                           true_max=1-sol.fun,upper=r,smallest_slack=gap.min()))
save(name+'-linear',lp)
x=.7;a,b=ab(x)
# An intended improvement to the pole coefficient is unsafe.
bad=score(x,k,l,c)-.01*(1-c)-(1-u)
assert bad.min() < -.009
N=500000
def sample(case,setting):
    # A fresh draw from the same instruction distribution for each setting.
    u=np.ones(N)
    rand=rng.random(N)
    if case=='support':
        u[rand<.4]=x;u[rand>=.92]=-1
    if case=='hemisphere':u=np.sqrt(rand)
    if case=='flag':
        mask=rand<.6
        u[mask]=np.sqrt(rng.random(mask.sum()))
    if case=='reversed':u[rand<1/6]=-1
    if case=='silent':u[rand<1/3]=-1
    if setting in ('N','S'):
        z=np.full(N,1. if setting=='N' else -1.)
        t=u*z
    else:
        z=rng.uniform(-1,1,N)
        t=u*z+np.sqrt((1-u*u)*(1-z*z))*np.cos(rng.uniform(0,2*np.pi,N))
        if setting=='extra':t=np.sqrt(rng.random(N))*(1+t)-1
    coin=rng.random(N)
    if case=='support':answer=np.where(u==x,t>=x,np.where(u<0,False,t>=0))
    if case=='hemisphere':answer=t>=0
    if case=='flag':answer=np.where(mask,t>=0,2*coin<1+t)
    if case=='silent':answer=np.where(u<0,coin<.5,t>=0)
    if case=='reversed':
        cubic=t*(5*t*t-3)/2
        g=np.where(u<0,-cubic,(6*t-cubic)/5)
        assert abs(g).max()<=1+1e-12
        answer=2*coin<1+g
    if case=='affine':answer=2*coin<1+.98*t
    if case=='ideal':answer=2*coin<1+t
    return u,z,answer.astype(float)
def targets(case):
    # A,B,H,L,C.
    if case=='support':
        b=.52*.5+.4*.15
        return .72,b,.52*.25+.4*.15**2,1.5*(.52+.4*.7*.51),.92
    if case=='hemisphere':return 2/3,.5,.25,1,1
    if case=='silent':return 1/3,.5,1/3,1,2/3
    if case=='flag':return .8,.5,.6*.25+.4/3,1,1
    if case=='reversed':return 2/3,.5,1/3,1,1
    if case=='affine':return 1,.5,.01+.98/3,.98,.98
    return 1,.5,1/3,1,1
data=[];trials=[]
for case in ['support','hemisphere','flag','silent','affine','ideal','reversed']:
    A,B,H,L,C=targets(case)
    K=6*(B-H)
    R=score(x,K,L,C)
    if case!='reversed':assert R>=1-A-1e-12
    else:assert R<1-A-.25
    u,z,yes=sample(case,'two')
    h=sample(case,'extra')[2]
    north=sample(case,'N')[2];south=sample(case,'S')[2]
    ell=3*z*(2*yes-1)
    yy=score(x,6*(yes-h),ell,north-south)
    assert max(abs(u.mean()-A),abs(yes.mean()-B),abs(h.mean()-H),
               abs(north.mean()-south.mean()-C))<.005
    assert abs(ell.mean()-L)<.017 and abs(yy.mean()-R)<.025
    data.append(dict(case=case,A=A,B=B,H=H,K=K,L=L,C=C,deficit=1-A,bound=R,slack=R-1+A))
    trials.append(dict(case=case,n_per_setting=N,A=u.mean(),B=yes.mean(),H=h.mean(),L=ell.mean(),
                     C=north.mean()-south.mean(),score=yy.mean(),score_se=yy.std(ddof=1)/np.sqrt(N),
                     first_125k=yy[:125000].mean()))
save(name+'-data',data)
save(name+'-trials',trials)
# Fixed decision. Variance bounds use independent configurations and a uniform command z.
v=8*(1+a-b)**2+4*(1+a)**2/3+(2-b)**2/2
m=8*(1+a-b)+4*(1+a)+2*(2-b)
n=125000
def bern(t):return exp(-n*t*t/(2*(v+m*t/3)))
target=score(x,.98,.98,.98)
size=bern(.2-.15-.006)
miss=bern(.15-.006-target)
assert max(size,miss)<.01
save(name+'-test',[dict(n=n,v=v,m=m,target=target,size=size,miss=miss,broken_beta=bad.min())])
fig,(p,q)=figure(name,'An extra message does not erase every restriction',(11.5,4.15))
xx=np.linspace(.0001,.995,1500)
for i,(key,col) in enumerate([('ideal',blue),('affine',green),('support',orange)]):
    d=next(s for s in data if s['case']==key)
    p.plot(xx,score(xx,d['K'],d['L'],d['C']),color=col,lw=2.1,
           label=['Ideal readings','98% contrast','Equality example'][i])
p.axvline(.7,color=gray,ls='--',lw=1)
p.set(ylim=(-.01,.58),xlabel='Choice of supporting point',ylabel='Upper bound on mean misalignment',
      title='Different bounds from the same four settings')
p.legend(fontsize=8)
zz=np.linspace(-1,1,201)
cub=(5*zz**3-3*zz)/2
q.plot(zz,(1+(6*zz-cub)/5)/2,lw=2.2,color=blue,label='Ordinary direction, weight 5/6')
q.plot(zz,(1+cub)/2,lw=2.2,color=orange,label='Reversed direction, weight 1/6')
q.plot(zz,(1+zz)/2,color=gray,lw=2,ls='--',label='Their mean')
q.set(title='Failure with a nonmonotone meter',xlabel='Analyzer height',ylabel='Yes probability')
q.legend(fontsize=8)
finish(fig,name)
