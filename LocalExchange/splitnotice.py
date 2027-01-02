"""Physical cost of moving a residual balance after public notice about the next split."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.integrate import quad
from scipy.optimize import linprog
from scipy.sparse import kron,eye,vstack,csr_matrix
from math import exp
name='splitnotice'
rng=np.random.default_rng(79022)
def lower(s,a,b):
    if s==0:return (b*b-a*a)/2+b*(1-b)
    r=min(1.,b/s)
    return (1-s)*(b*b-a*a)/2+(r-b)*(b-.5*s*(r+b))
def mean(m):return 1/(6*m)+(1-1/(m*m))/36 if m else 1/36
checks=[]
for m in [0,1,2,4,8,32]:
    if m:
        seg=[(j/m,(j+1)/m) for j in range(m)]
        integral=sum(quad(lambda s:2*s*lower(s,a,b),0,1,points=[b])[0] for a,b in seg)/m
    else:
        integral=quad(lambda x:quad(lambda s:2*s*lower(s,x,x),0,1,points=[x])[0],0,1)[0]
    assert abs(integral-mean(m))<1e-8
    checks.append(dict(bins=m,integral=integral,target=mean(m),error=integral-mean(m)))
save(name+'-data',checks)
# Finite linear program independently enforces all presented threshold rates.
# A final cell has fixed mass from the requested CDF increments. Each input can
# be transported to the nearest point of that cell; ties can be split.
lp=[]
for k in [8,16,32,64,128]:
    for a,b in [(0,1),(0,.25),(.25,.5),(.25,.75),(.8,.8),(.33,.33),(0,0),(1,1)]:
        cut=np.unique(np.r_[0.,np.linspace(a,b,k+1),1.])
        J=len(cut)-1
        n=2*k
        E=vstack([kron(eye(n),csr_matrix(np.ones((1,J)))),kron(csr_matrix(np.ones((1,n))),eye(J))])
        for s in [.01,.3,.8,1.]:
            y=s*(np.arange(n)+.5)/n
            cost=np.maximum(0.,np.maximum(cut[:-1]-y[:,None],y[:,None]-cut[1:]))
            sol=linprog(cost.ravel(),A_eq=E,b_eq=np.r_[np.full(n,1/n),np.diff(cut)],bounds=(0,None))
            assert sol.success
            theory=lower(s,a,b)
            assert abs(sol.fun-theory) <= (b-a)/k+1/n+1.e-10
            lp.append(dict(n=n,segments=k,a=a,b=b,s=s,LP=sol.fun,continuum=theory,miss=sol.fun-theory))
save(name+'-lp',lp)
# Reuse initial conditions across programs. First gate precedes all announcements.
N=500000
r=rng.random(N);q=rng.random(N);q2=rng.random(N)
A=r+q>=1
s=np.where(A,q,1-q)
y=np.where(A,r+q-1,1-r-q)
u=y/s
x=np.where(A,1-q2,q2)
assert min(u)>=0 and max(u)<1+1e-10
trials=[];rates=[];traffic={}
for m in [1,2,4,8,32,0,-1,-2]:
    key={0:'exact',-1:'midpoint only',-2:'fresh'}.get(m,str(m))
    if m>0:
        a=np.floor(m*x)/m;b=a+1/m
        z=np.where(u<a,y,np.where(u<b,u,np.maximum(b,y)))
    elif m==-2:z=rng.random(N)
    else:
        point=x if m==0 else (np.floor(2*x)+.5)/2
        z=np.where(u>=point,np.maximum(point,y),y)
    repeat=z>=x
    A2=(A==repeat)
    if m>=0:assert np.array_equal(repeat,u>=x)
    change=abs(z-y)
    traffic[key]=change
    if m>=0:assert abs(change.mean()-mean(m))<.005
    if m==-2:assert abs(change.mean()-1/3)<.005
    err=[]
    for v in [0,1]:
        for j in range(10):
            sel=(A==v)&(np.floor(10*q2)==j)
            residual=A2[sel].astype(float)-q2[sel]
            err.append(abs(residual.mean()))
            rates.append(dict(rule=key,first=v,bin=j,n=int(sel.sum()),target=q2[sel].mean(),
                rate=A2[sel].mean(),se=residual.std(ddof=1)/np.sqrt(sel.sum())))
    if m!=-1:assert max(err)<.015 and abs(repeat.mean()-.5)<.005
    else:assert max(err)>.05
    trials.append(dict(rule=key,n=N,motion=change.mean(),motion_se=change.std(ddof=1)/np.sqrt(N),
               repeats=repeat.mean(),error_max=max(err),ties=(z==x).mean()))
save(name+'-trials',trials);save(name+'-rates',rates)
v=traffic['1']-traffic['exact'];n=4000
size=exp(-n*(.07-.008)**2/2)
miss=exp(-n*(5/36-.07-.008)**2/2)
assert max(size,miss)<.01
save(name+'-test',[dict(n=n,difference=v.mean(),se=v.std(ddof=1)/np.sqrt(N),first_n=v[:n].mean(),size=size,miss=miss)])
fig,(p,b)=figure(name,'When the next setting becomes known',(11.6,4.35))
s=.3;u=np.linspace(0,1,801)
for j,col,label in [(1,blue,'Hidden'),(2,green,'Threshold in [.5, 1]'),(0,orange,'Threshold exactly .6')]:
    if j==1:z=u
    if j==2:z=np.where(u>=.5,u,s*u)
    if j==0:z=np.where(u>=.6,.6,s*u)
    p.plot(u,z,color=col,lw=2.4,ls='--' if j==2 else '-',label=label)
p.plot(u,s*u,ls=':',color=gray,lw=1.7,label='Before exchange')
p.set(title='Pad just paid from a 30% share',xlabel='Rank of its remaining balance',ylabel='Stored amount after exchange')
p.legend(loc='upper left',fontsize=8)
m=np.array([1,2,4,8,16,32,64])
b.plot(m,[mean(i) for i in m],lw=2.2,color=blue,label='Minimum for one pair')
b.scatter(m[[0,1,2,3,5]],[r['motion'] for r in trials[:5]],s=32,color=orange,label='Simulated')
b.axhline(1/36,ls='--',color=gray,label='Exact setting')
b.set_xscale('log',base=2);b.set(xticks=m,xticklabels=m,title='More precise early notice reduces traffic',xlabel='Number of equally likely intervals',ylabel='Mean crossing in pulse units',ylim=(0,.185))
b.legend(fontsize=8)
finish(fig,name)
