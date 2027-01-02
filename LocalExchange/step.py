"""A single energetic memory. Simulate the full gate and a separate Jacobi matrix."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.sparse import diags,eye,kron
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh_tridiagonal
from scipy.special import jv
def full(n,m,d,t,compensate=False):
    L=diags(np.ones(n-1),-1,shape=(n,n))
    b=diags(np.eye(n-1)[m-1],-1,shape=(n,n))
    F=kron(L-b,eye(2))+kron(b,np.array([[0,1],[1,0]]))
    H=F+F.T+kron(eye(n),np.diag([0,d]))
    if compensate:
        H=H-kron(diags(d*(np.arange(n)>=m)),eye(2))
    y=np.zeros(2*n)
    y[0]=1
    z=expm_multiply(-1j*t*H.tocsr(),y).reshape(n,2)
    return sum(abs(z[:,0])**2)
def scalar(n,m,d,times):
    e,V=eigh_tridiagonal(d*(np.arange(n)>=m),np.ones(n-1))
    ix=e<d-2-1.e-10
    stationary=(V[0,ix]**2)@np.sum(V[:m,ix]**2,axis=0)
    a=(V[:m,:]*V[0])@np.exp(-1j*np.outer(e,times))
    return np.sum(abs(a)**2,axis=0),sum(ix),stationary

def critical(m): return 4*np.sin(np.pi/(4*m+2))**2
steps,rows,curves=[],[],[]
t=np.linspace(0.,120.,481)
for m in (1,3,6):
    c=critical(m)
    levels=4*np.sin(np.arange(1,2*m,2)*np.pi/(4*m+2))**2
    for ratio in [0.,.5,1.,2.,4.]+([1.5] if m==1 else [14.]):
        d=ratio*c
        pred=sum(levels<d-1.e-10)
        u=full(256,m,d,60)
        control=full(256,m,d,60,True)
        for n in (64,160,320,640):
            a,num,stat=scalar(n,m,d,t if n==640 else [60.])
            v=a[240] if n==640 else a[0]
            steps.append(dict(m=m,cost=d,length=n,below=num,miss_average=stat,
                              miss60=v,difference=abs(v-u)))
        assert num==pred and abs(v-u)<1.e-8
        if m==1:
            assert abs(stat-(max(0.,1.-1./d**2)**2 if d else 0.))<1.e-9
            if ratio==1: assert max(abs(a-jv(0,2*t)**2-jv(1,2*t)**2))<1.e-9
        free=scalar(192,m,0.,[60])[0][0]
        assert abs(control-free)<1.e-8
        rows.append(dict(m=m,threshold=c,factor=ratio,gap=d,predicted_count=pred,below=num,
                         mean_miss=stat,miss60=u,compensated=control))
        if m==1 and ratio in (.5,1.,1.5):
            curves.extend(dict(time=x,gap=d,miss=y) for x,y in zip(t,a))
save('step-data',rows)
save('step-series',curves)
save('step-steps',steps)
fig,(a,b)=figure('step','Even a small energy cost can keep the memory from settling',size=(10.2,3.8))
x=np.arange(1,19)
a.plot(x,critical(x),'o-',color=blue,markersize=4)
a.set(title='Largest cost for certain late reading',xlabel='Bond carrying the flip',ylabel='Energy in hopping units',yscale='log',xticks=[1,3,6,9,12,15,18])
for d,col in zip([.5,1.,1.5],[blue,orange,green]):
    band=[r for r in curves if abs(r['gap']-d)<1.e-9 and r['time']>=2]
    b.semilogy([r['time'] for r in band],[r['miss'] for r in band],color=col,label=f'Gap {d:g}')
b.set(title='First bond, three different costs',xlabel='Time in inverse hopping units',ylabel='Probability of reading zero',ylim=(1.e-8,1.15))
b.legend(fontsize=8,ncol=3,loc='lower center')
finish(fig,'step')
