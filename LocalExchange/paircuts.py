"""Recover a full angular choice table from single and pair cuts and chamber support."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import linprog
from itertools import product,combinations
rng=np.random.default_rng(81004)
pi=np.pi
name='paircuts'
def axes(p,a):
    u=2*np.sqrt(p*(1-p))
    return np.stack([u*np.cos(a),u*np.sin(a),2*p-1],axis=1)
s=np.array([0.,0.,1.])
def overlap(u,v):
    # Projected vector area from normals of the three bounding great circles.
    n=np.array([s,u,v])
    if np.linalg.norm(u-v)<1e-10:
        return (1+u[2])/2
    if min(np.linalg.norm(u+v),np.linalg.norm(s+u),np.linalg.norm(s+v))<1e-10:
        return 0.
    if np.linalg.norm(s-u)<1e-10:
        return (1+v[2])/2
    if np.linalg.norm(s-v)<1e-10:
        return (1+u[2])/2
    area=0.
    for i,t in enumerate(n):
        a=np.cross(t,n[(i+1)%3])
        b=np.cross(t,n[(i+2)%3])
        arc=np.arctan2(np.linalg.norm(np.cross(a,b)),-a@b)
        area+=t[2]*arc
    return area/(2*pi)
def feasible(N,X):
    # Strict half-plane feasibility. No probability integration in this step.
    good=[]
    for word in X:
        signed=(2*word.astype(int)-1)[:,None]*N
        constraints=np.vstack([signed,s])
        fit=linprog([0.,0.,0.,-1.],np.c_[-constraints,np.ones(len(word)+1)],np.zeros(len(word)+1),
                    bounds=[(-1.,1.)]*3+[(0.,1.)],method='highs')
        assert fit.success,fit.message
        good.append(-fit.fun>1e-8)
    return np.array(good)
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

def reconstruct(p,a):
    X,C=tab(p)
    N=axes(p,a)
    pairs=list(combinations(range(len(p)),2))
    A=np.stack([np.ones(len(X)),*X.T,*[X[:,i]&X[:,j] for i,j in pairs]])
    b=np.r_[1.,p,[overlap(N[i],N[j]) for i,j in pairs]]
    ok=feasible(N,X)
    x=np.zeros(len(X))
    x[ok],_,rank,_=np.linalg.lstsq(A[:,ok],b,rcond=None)
    assert rank==ok.sum() and min(x)>-1e-8 and max(abs(A@x-b))<1e-8
    # Relax all support restrictions. Compute the maximum over joint laws
    # of the minimum over fixed relabelings.
    f=linprog(np.r_[np.zeros(len(x)),-1.],np.c_[-C.T,np.ones(C.shape[1])],np.zeros(C.shape[1]),
              np.pad(A,((0,0),(0,1))),b,method='highs')
    assert f.success and -f.fun>=min(x@C)-1e-8
    return N,X,C,A,b,ok,x,-f.fun
cases=[
    ('held', [.39574225,.3169225,.27488225,.45078623],[0.,2.15389648,5.02087742,4.01640049]),
    ('balanced',[.5]*4,[0.,.4,.8,1.2]),
    ('parallel',[.10,.19,.35,.4],[0.,0.,pi,0.]),
    ('repeated',[.3,.3,.5,.5],[.5,.5,pi,0.]),
    ('pole',[0.,.3,.4,.5],[0.,.6,.7,1.]),
    ('five',[.25,.25,.25,.5,.5],[0.,2*pi/3,4*pi/3,0.,pi/2])]
for i in range(48):
    cases.append(('random'+str(i),rng.uniform(.1,.5,4),rng.uniform(0.,2*pi,4)))
data=[]
grid=[]
table=[]
trials=[]
for name0,p,a in cases:
    p=np.array(p)
    a=np.array(a)
    N,X,C,A,b,ok,law,up=reconstruct(p,a)
    for n in ([384,1536,6144,32768] if not name0.startswith('random') else [32768]):
        ang=fractions(p,a-pi/n,n)
        grid.append(dict(case=name0,n=n,moment_error=max(abs(A@ang-b)),
                         cell_error=max(abs(law-ang)),cost_error=max(abs(law@C-ang@C))))
    assert max(abs(A@ang-b))<1e-4 and max(abs(law-ang))<1e-4
    data.append(dict(case=name0,axes=len(p),cells=ok.sum(),rank=np.linalg.matrix_rank(A[:,ok]),
            best=min(law@C),unrestricted=up,gap=up-min(law@C)))
    if name0.startswith('random'):
        continue
    for i,m in enumerate(law):
        table.append(dict(case=name0,code=i,realizable=int(ok[i]),reconstructed=m,angular=ang[i]))
    n=360000
    d=rng.standard_normal((n,2))
    r2=rng.random(n)
    point=np.c_[d*np.sqrt(r2/np.sum(d*d,axis=1))[:,None],np.sqrt(1-r2)]
    code=((point@N.T)>0)@(1<<np.arange(len(p)-1,-1,-1))
    freq=np.bincount(code,minlength=len(law))/n
    assert max(abs(freq-law))<.004 and max(abs(freq@C-law@C))<.004
    trials.append(dict(case=name0,n=n,error=max(abs(freq-law)),observed=min(freq@C),exact=min(law@C)))
for key,rows in [('data',data),('grid',grid),('cells',table),('trials',trials)]:
    save(name+'-'+key,rows)
fig,(a,b)=figure(name,'The regions tell us how to use six overlaps',(11.4,4.15))
cells=[d for d in table if d['case']=='held']
a.bar(np.arange(16),[d['reconstructed'] for d in cells],color=blue)
a.scatter(np.arange(16),[d['angular'] for d in cells],marker='x',color=orange,
          label='direct area integral',zorder=4)
a.set(xlabel='Four-bit answer code',ylabel='Probability',xticks=np.arange(0,16,2))
a.legend(fontsize=8)
random=data[6:]
b.scatter([r['best'] for r in random],[100*r['gap'] for r in random],color=green,s=18)
b.axhline(0,color=gray,lw=.8)
b.set(xlabel='Mean required by best wiring (pulse units)',ylabel='Extra allowance (hundredths of a pulse)')
finish(fig,name)
print(data[:6],max(data,key=lambda x:x['gap']))
