"""A split-only screen and the exact maximum of the random wiring average."""
from common import np,save,figure,finish,blue,green,orange,gray
from fractions import Fraction as Q
from itertools import product,combinations_with_replacement
from scipy.optimize import linprog
rng=np.random.default_rng(81006)
pi=np.pi
name="splitfilter"
def tab(p):
    X=np.array(list(product([0,1],repeat=len(p))),dtype=bool)
    demand=np.where(X,1-p,p)
    A=X[:,None,:]^X[None,:len(X)//2,:]
    cost=(A*demand[:,None,:]).max(2)+((~A)*demand[:,None,:]).max(2)
    return X,cost
def fractions(p,a,n=1024):
    theta=np.arange(n)[:,None]*(2*np.pi/n)
    c=1-2*p
    g=np.maximum(0,np.cos(theta-a))**2*(1-c*c)
    high=g/np.maximum(g+c*c,1e-24)
    order=np.argsort(-high,axis=1)
    hi=np.take_along_axis(high,order,axis=1)
    codes=2**(len(p)-1-order)
    row=((hi[:,:-1]-hi[:,1:]))
    out=np.bincount(np.cumsum(codes,axis=1).ravel(),
                    np.c_[row,hi[:,-1]].ravel(),minlength=2**len(p))
    out[0]=n-out[1:].sum()
    return out/n

def f(t):
    m=np.floor(t)
    return 2+(t-m-2)*np.exp2(-m)
def screen(p):
    a=np.atleast_2d(p)
    k=a.shape[1]
    S=np.column_stack([np.zeros(len(a)),np.cumsum(a,axis=1)])
    w=np.diff(np.column_stack([np.zeros(len(a)),a,np.full(len(a),.5)]),axis=1)
    return ((f(S)+f(S+(k-np.arange(k+1))))*w).sum(axis=1)
def systematic(p):
    # Exact probabilities of all patterns of a common uniform start.
    z=np.r_[0,np.cumsum(p)]
    b=np.unique(np.r_[0,(-z)%1,1])
    idx=np.diff(np.floor(z[None,:]+.5*(b[1:]+b[:-1])[:,None]),axis=1)
    code=(idx@2.**np.arange(len(p)-1,-1,-1)).astype(int)
    return np.bincount(code,weights=np.diff(b),minlength=2**len(p))
def upper(w,Q=Q):
    a,b,c,d=w
    m=Q(811,646)
    return (a*Q(15,8)+(b-a)*(Q(7,4)+a*Q(9,8))+(c-b)*(Q(3,2)+Q(5,4)*(a+b))
            +(d-c)*(Q(5,2)+m*(a+b+c-1))+(Q(1,2)-d)*(1+a+b+c+d))
# Recover the exact Hessian by finite differences, exact for this quadratic.
opt=[Q(340,1079),Q(361,1079),Q(378,1079),Q(1,2)]
basis=np.eye(4,dtype=int).tolist()
def at(u,v):
    return upper([x+y+z for x,y,z in zip(opt,u,v)])
zero=[0]*4
assert upper(opt)==Q(4499,4316)
for h in basis:
    assert at(h,zero)==at([-t for t in h],zero)
M=[[at(u,zero)+at(v,zero)-upper(opt)-at(u,v) for u in basis] for v in basis]
assert all(row[i]>sum(abs(v) for j,v in enumerate(row) if j!=i) for i,row in enumerate(M))
tests=[np.array(list(map(float,opt))),np.array([.27488225,.3169225,.39574225,.45078623]),
       np.array([.25,.25,.25,.5,.5]),np.array([.25,.25,.5,.5]),np.array([0.,.5,.5,.5])]
tests.extend(np.sort(rng.uniform(0,.5,k)) for k in range(2,9) for j in range(12))
checks=[]
for p in tests:
    X,C=tab(p)
    A=np.vstack([np.ones(len(X)),X.T])
    law=systematic(p)
    b=np.r_[1,p]
    fit=linprog(-C.mean(axis=1),A_eq=A,b_eq=b,method='highs')
    assert fit.success and max(abs(A@law-b))<1e-9
    value=screen(p)[0]
    assert max(abs(value+fit.fun),abs(value-(law@C).mean()))<1e-8
    checks.append(dict(split=str(p.tolist()),n=len(p),filter=value,LP=-fit.fun,
                       systematic=(law@C).mean(),cheapest=min(law@C)))
data=[]
for k in [10,20,40,80]:
    # Sorted grid with repetitions, distinct design points, not random launches.
    pts=[]
    counters=np.zeros(4,int)
    def batch(pts):
        p=np.asarray(pts)/float(2*k)
        u=screen(p)
        q=np.asarray(upper(p.T,lambda a,b:a/b),float)
        assert max(u-q)<1e-10 and max(q)<1.042401
        return np.array([len(u),sum(u<=1+1e-12),sum(q<=1+1e-12),sum(u>1.03)])
    for row in combinations_with_replacement(range(k+1),4):
        pts.append(row)
        if len(pts)==40000:
            counters+=batch(pts)
            pts=[]
    if pts:
        counters+=batch(pts)
    data.append(dict(step=.5/k,total=counters[0],excluded=counters[1],
                     quadratic_excluded=counters[2],above_1_03=counters[3]))
# Perturb the probabilities, preserving azimuths and the exact same point in each run.
trials=[]
p0=tests[1].copy()
p0[2:]=.5
a=np.array([5.02087742,2.15389648,0.,4.01640049])
N=360000
phi=rng.random(N)*2*pi
r=np.sqrt(rng.random(N))
x=np.stack([r*np.cos(phi),r*np.sin(phi),np.sqrt(1-r*r)],axis=1)
for d in [0.,.0002,.0004,.001,.01,.025,.05,.09]:
    p=p0.copy()
    p[2:]-=d
    h=2*np.sqrt(p*(1-p))
    axes=np.stack([np.cos(a)*h,np.sin(a)*h,2*p-1])
    win=x@axes>0
    _,C=tab(p)
    costs=np.bincount(win@[8,4,2,1],minlength=16)@C/N
    integral=fractions(p,a,65536)@C
    if d==0:
        baseline=integral
        old=win
    move=4*d*(.5-d)
    assert max(abs(costs-integral))<.004 and max(integral-baseline)<move+2e-5
    trials.append(dict(shift=d,old_to_new_change=np.mean(win[:,2:]!=old[:,2:]),
        best=min(integral),sample=min(costs),allowed_increase=move,
        actual_largest_increase=max(integral-baseline)))
for key,rows in [('data',data),('lp',checks),('trials',trials)]:
    save(name+'-'+key,rows)
fig,(a,b)=figure(name,'Which splits are worth an angular search?',(11.25,4.25))
z=np.linspace(0,.5,201)
grid=np.array([[r,s,s,.5] for r in z for s in z if r<=s])
U=screen(grid)
im=a.tricontourf(grid[:,0],grid[:,1],U,levels=20,cmap='viridis')
a.tricontour(grid[:,0],grid[:,1],U,levels=[1.],colors='white',linewidths=1.8)
a.set(xlabel='Smallest rare probability',ylabel='Two equal middle probabilities',
      title='Fourth split is balanced',aspect='equal')
fig.colorbar(im,ax=a,label='Upper bound in pulses')
z=np.linspace(.2,.5,121)
for kind,lab,col in [('filter','Wiring average',blue),('cheapest','Cheapest wiring',orange)]:
    vals=[]
    for x in z:
        p=np.array([x,x,x,.5])
        y=systematic(p)@tab(p)[1]
        vals.append(min(y) if kind=='cheapest' else y.mean())
    b.plot(z,vals,color=col,label=lab)
b.axhline(1,ls='--',color=gray)
b.set(title='An artificial table attaining the average bound',xlabel='Three equal rare probabilities',
      ylabel='Mean spare pulses',ylim=(.52,1.17))
b.legend(fontsize=8)
finish(fig,name)
print(data,checks[:3])
