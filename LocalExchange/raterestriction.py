"""Exact tag bound when both calibrated questions have the required target rates."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize_scalar,differential_evolution
rng=np.random.default_rng(81011)
name="raterestriction"
c=1/np.sqrt(2)
l,h=(1-c)/2,(1+c)/2
s,z=np.sqrt(l),np.sqrt(h)
k,n=np.sqrt(c),np.sqrt(1-c)
b=(4*c-1)/3
w=s/b
u=np.sqrt(1-2*w*w)
a=(k/n)*(1-b/c)
m=1/np.sqrt(1+a*a)
r0,t0=1-w*w,s*w
opt=(36+11*np.sqrt(2))/62
beta=(201+126*np.sqrt(2))/961
def cap(r,t):
    return np.array([(l*r-t*t)/(l*h+l*r-c*t),(h*(1-r)-t*t)/(h*l+h*(1-r)-c*t)])
def limits(r,x):
    return cap(r,x*np.sqrt(l*np.minimum(r,1-r)))
def obj(y,bound):
    return -np.minimum(limits(*y),[bound,1]).mean()
rows=[]
for bound in [1,c]:
    res=differential_evolution(obj,[(0,1),(-1,1)],args=(bound,),seed=81011,
                              tol=1e-12,polish=True)
    r,x=res.x
    a1,a2=limits(r,x)
    rows.append(dict(upper_plus=bound,r=r,x=x,plus_cap=a1,minus_cap=a2,
                     best=-res.fun,success=int(res.success)))
    assert res.success
assert abs(rows[1]['best']-opt)<1e-8
ind=minimize_scalar(lambda y:obj([y,1],1),bounds=(.55,.78),method='bounded',
                    options={'xatol':1e-14})
assert abs(ind.fun+rows[0]['best'])<1e-8
# A direct check of a proposed rank-one parent lift, with product spin and tags.
def lift(r):
    g=np.sqrt(1-r)
    V=np.array([[0,np.sqrt(2*r-1)],[s,g],[s,-g],[k,0]])
    rays=np.array([[s,z],[z,-s],[s,-z],[z,s]])
    mask=np.array([[1,1,0,0],[0,0,1,1],[1,0,1,0],[0,1,0,1]])
    def constrained(y,d):
        U=V*d[:,None]
        sol=np.linalg.lstsq(U.T,y,rcond=None)[0]
        return sol/np.linalg.norm(sol)
    Y=np.stack([constrained(x,d) for x,d in zip(rays,mask)])
    amps=np.sum(Y*(rays@V.T),axis=1)
    cross=(Y[:2]@Y[2:].T)/(rays[:2]@rays[2:].T)
    f=amps[:2]
    return (cross-np.outer(f,f))/np.sqrt(np.outer(1-f*f,1-f*f))
checks=[]
for r in [ind.x,r0,h]:
    C=lift(r)
    checks.append(dict(r=r,plus_plus=C[0,0],plus_minus=C[0,1],
                       minus_minus=C[1,1],outside=max(0,abs(C).max()-1)))
assert checks[0]['outside']>.2 and np.max(abs(lift(r0)+1))<1e-9
# Input and output columns. Check a physical unitary on all six vectors.
v=np.array([[1,0],[0,1],[s,z],[z,-s],[s,-z],[z,s]])
f=np.array([[1,0],[1,0],[k,n],[m,m*a],[k,-n],[m,-m*a]])
raw=np.stack([np.kron(y,x) for x,y in zip(v,f)],axis=1)
out=np.array([[0,s,s,k],[u,w,-w,0],[n,k,0,0],
              [0,0,b*m,(z-s*b)*m/k],[-n,0,k,0],[0,b*m,0,(z-s*b)*m/k]]).T
U=out@np.linalg.pinv(raw)
assert max(np.linalg.norm(raw.T@raw-out.T@out),np.linalg.norm(U.T@U-np.eye(4)),
           np.linalg.norm(U@raw-out))<1e-9
assert np.max(abs(cap(r0,t0)-[c,m*m]))<1e-9 and abs((c+m*m)/2-opt)<1e-9
B=(U@raw)**2
assert max(abs(B[:,0]-[0,l,l,c]))<1e-9
operator=[dict(outcome=lab,f0s=row[0],f0other=row[1],f1s=row[2],f1other=row[3])
          for lab,row in zip(['++','+-','-+','--'],U)]
# Independent angular quadrature for arbitrary compatible symmetric pairs.
grid=[]
for N in [40,100,400,1000]:
    r=np.linspace(0,1,N+1)[:,None]
    x=np.linspace(-1,1,N+1)[None,:]
    t=x*np.sqrt(l*np.minimum(r,1-r))
    A,D=cap(r,t)
    dual=(beta*A+D)-(beta*c+m*m)
    assert dual.max()<=1e-10
    grid.append(dict(N=N,unrestricted=np.max((A+D)/2),new=np.max((np.minimum(A,c)+D)/2),
                     max_dual=dual.max(),optimum=opt))
# Actual early measurement followed by a later random index and reserve readout.
trials=[]
G=np.array([[1,1],[1,0],[0,1],[0,0]])
for N in [100000,400000,1200000]:
    x=rng.integers(6,size=N)
    col=np.where(x<2,0,x)
    rec=(B.cumsum(axis=0).T[col]<rng.random((N,1))).sum(axis=1)
    # The ++ branch has no target weight. Use both stores high for that calibration flag.
    r=rng.random(N)
    A=np.choose(rec,[1,h+l*r,l*r,l+c*r])
    D=np.where(rec==0,1,1-A)
    j=rng.integers(2,size=N)
    y=G[rec,j]
    match=(x-2)//2==j
    target=x<2
    err=np.mean(y[match]!=1-x[match]%2)
    d=np.mean(y[target]!=np.where(j[target]==0,A[target]>h,D[target]>h))
    rate=[np.mean(y[target&(j==q)]) for q in (0,1)]
    assert max(err,d)==0 and max(abs(np.array(rate)-l))<.004
    trials.append(dict(n=N,rate1=rate[0],rate2=rate[1],calibration=err,
                       prediction=d,meanA=A[target].mean(),meanA2=np.mean(A[target]**2),
                       both_plus=np.mean(rec[target]==0),probe_both=np.mean(rec[~target]==0)))
for key,records in [('data',rows),('lift',checks),('gate',operator),('grid',grid),('trials',trials)]:
    save(name+'-'+key,records)
fig,(left,right)=figure(name,'The price of getting the target rates right',(11.5,4.2))
r=np.linspace(.54,.81,800)
A,D=limits(r,1)
left.plot(r,(A+D)/2,label='One probe at a time',color=orange)
left.plot(r,(np.minimum(A,c)+D)/2,label='Two plus probes together',color=blue)
left.scatter([r0],[opt],color='black',s=22,zorder=4)
left.set(title='Along the compatibility boundary',xlabel='Plus response on the opposite pole',
         ylabel='Upper bound on mean overlap')
left.legend(fontsize=8)
x=np.arange(4)
right.bar(x-.18,[0,l,l,c],width=.36,color=blue,label='Required early signs')
right.bar(x+.18,B[:,0],width=.36,color=green,label='Unitary and four ports')
right.set(xticks=x,xticklabels=['++','+−','−+','−−'],xlabel='The recorded pair',
          ylabel='Probability',title='On the target signal')
right.legend(fontsize=8,loc='upper left')
finish(fig,name)
print(rows,checks,opt)
