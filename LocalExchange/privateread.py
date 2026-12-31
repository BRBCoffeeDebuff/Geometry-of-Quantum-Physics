"""Trace out a private memory in both arms, then test what a reader can guess."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,sqrt,cos,sin,exp,asin
rng=np.random.default_rng(68022)
tol=1e-9
N=30000
slack=.013
bias=.002
risk=12*exp(-2*N*slack**2)
def floor(a,beta=1,b=0):
    t=max(0.,2*a-1)
    return max(0.,(1-sqrt(beta*min(1.,(1+sqrt(max(0.,1-t*t+b*b)))/2)))/2)
assert risk<.001 and floor(.9,1.01,.07)>.045 and 3*.055**2<.01
def dag(A):return A.conj().T
def power(A):return np.linalg.norm(A)**2
def herm(A):return (A+dag(A))/2
def iso(n,d):return np.linalg.qr(rng.normal(size=(n,d))+1j*rng.normal(size=(n,d)))[0]
def device(n,h):return iso(2*h*n,n).reshape(2,h,n,n)
def simulate(K):
    # i,h are the first visible and private labels, j,g the second.
    n=K.shape[-1]
    real=np.einsum('jgab,ihbc->ihjgac',K,K)
    copy=np.zeros_like(real)
    for i in (0,1):copy[i,:,i,0]=K[i]
    dark=power((real-copy)/2)/n
    bright=power((real+copy)/2)/n
    assert abs(dark+bright-1)<tol
    records=np.einsum('ihab,igab->ihg',K,K.conj())/n
    guess=(1+sum(abs(np.linalg.eigvalsh(records[0]-records[1]))))/2
    return dark,guess
def check(K):
    n=K.shape[-1]
    p,a=simulate(K)
    Q=np.einsum('ihab,ihcb->iac',K,K.conj())
    S=Q.sum(axis=0)
    beta=power(S)/n
    H=sqrt(np.mean((1-np.sqrt(np.clip(np.linalg.eigvalsh(S),0,None)))**2))
    prior=np.trace(Q[0]).real/n
    z=sum(np.trace(K[i,0]@Q[i]) for i in [0,1]).real/n
    predicted=(1-z)/2
    vals=np.linalg.eigvalsh(herm(K[0,0]-K[1,0]))
    d2=2-2*(np.trace(K[1,0]).real+sum(np.maximum(vals,0)))/n
    bound=4*(sqrt(p)+H)**2
    f=floor(a,beta,2*prior-1)
    assert abs(p-predicted)<tol and p+tol>=f and d2<=bound+tol and H**2<=beta-1+tol
    return dict(p=p,a=a,prior=prior,beta=beta,H=H,floor=f,d2=d2,bound=bound)
def meter(t,tilt=0.):
    K=np.zeros((2,2,2,2),complex)
    for i in [0,1]:
        u=(-1)**i*t+tilt
        K[i,:,i,i]=[cos(u),sin(u)]
    return K
def reset(n):
    K=np.zeros((2,2,n,n),complex)
    for i in range(n):K[i%2,i//2,i%2,i]=1
    return K
def unequal():
    K=np.zeros((2,2,4,4),complex)
    K[0,0]=np.diag([1,1,1,0])
    K[1,0,3,3]=1
    return K
rows=[]
for name,K in [('empty',meter(0)),('reader 90%',meter(.5*asin(.8))),('perfect',meter(pi/4)),
        ('tilted reference',meter(pi/4,.32)),('reset 3',reset(3)),('reset 4',reset(4)),
        ('prior only',unequal())]:
    rows.append(dict(case=name,**check(K)))
assert rows[5]['p']<tol and abs(rows[5]['d2']-1)<tol
save('privateread-data',rows)
other=[]
for n,h in [(2,1),(2,2),(3,3),(4,4),(6,2)]:
    values=[]
    for _ in range(150):
        K=device(n,h)
        r=check(K)
        U=iso(n,n)
        x=check(U@K@dag(U))
        assert max(abs(r[j]-x[j]) for j in r)<tol
        values.append(r)
    other.append(dict(n=n,private=h,count=len(values),min_gap=min(q['p']-q['floor'] for q in values),
                      min_distance_slack=min(q['bound']-q['d2'] for q in values)))
save('privateread-random',other)
grids=[]
for m in [12,53,201,800]:
    t=np.linspace(0,pi/4,m+1)
    data=np.array([simulate(meter(v)) for v in t])
    delta=max(abs(row[0]-floor(row[1])) for row in data)
    assert delta<tol
    j=np.nonzero(data[:,1]>=.9)[0][0]
    grids.append(dict(intervals=m,max_error=delta,first_power=data[j,0],excess=data[j,0]-floor(.9)))
save('privateread-grid',grids)
# Six observed binary means. Columns are label 0, correct private guess,
# three positive Pauli outcomes on the signal and the difference port.
L=25000
trials=[]
for name,r in [('empty',[.5,.5,.5,.5,.5,0.]),('fresh 95%',[.5,.95,.5,.5,.5,floor(.95)]),
      ('fresh perfect',[.5,1.,.5,.5,.5,floor(1.)]),
      ('shared once',[.5,1.,.5,.5,.5,0.]),('adverse shared',[.502,.998,.502,.502,.502,.002])]:
    f=rng.binomial(N,np.array(r),size=(L,6))/N
    reject=(abs(2*f[:,0]-1)<=.04)&(f[:,1]>=.915)&(np.max(abs(2*f[:,2:5]-1),axis=1)<=.025)&(f[:,5]<=.03)
    se=np.sqrt(np.array(r)*(1-np.array(r))/(N*L))
    assert np.all(abs(f.mean(axis=0)-r)<5*se+tol)
    trials.append(dict(case=name,N_each=N,batches=L,guess=r[1],port=r[5],mean_guess=f[:,1].mean(),
                   mean_port=f[:,5].mean(),rejected=reject.sum(),family_bound=risk))
save('privateread-trials',trials)
fig,(a,b)=figure('privateread','The cost of a fresh private record',(10.3,3.85))
a.plot(data[:,1]*100,data[:,0]*100,color=blue,label='fresh meter, best alignment')
a.scatter([90,100],[100*floor(.9),100*floor(1.)],color=blue)
a.scatter([100],[0],color=orange,marker='D',label='one shared record')
a.set(xlabel='private reader correct (%)',ylabel='minimum difference power (%)',ylim=(-.9,17))
a.legend(loc='upper left',fontsize=8)
angles=np.linspace(-pi/2,pi/2,201)
for theta,color,label in [(pi/4,blue,'100%'),(.5*asin(.8),green,'90%'),(0.,orange,'50%')]:
    b.plot(angles*180/pi,[100*simulate(meter(theta,t))[0] for t in angles],color=color,label=label)
b.set(xlabel='reference misalignment (degrees)',ylabel='difference power (%)',xlim=(-90,90),ylim=(-2,62))
b.legend(fontsize=8,ncol=3,loc='upper center')
finish(fig,'privateread')
