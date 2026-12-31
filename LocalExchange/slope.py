"""Integrated Heisenberg equation using a local X and Y read with an active contact."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(621235)
I=np.eye(2);X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
B=np.diag([0.,1.])
plus=np.array([1.,1j])/np.sqrt(2)
T=2/3
def run(H,psi,L,n):
    w,V=np.linalg.eigh(H)
    s,r=leggauss(n)
    a=V@((V.conj().T@psi)[:,None]*np.exp(-1j*np.outer(w,np.r_[0,L,(1+s)*L/2])))
    x,y=[np.sum(a.conj()*(np.kron(np.eye(len(H)//2),q)@a),axis=0).real for q in [X,Y]]
    return x[0],x[1],y[2:]@r/2,min(y)
def model(n,d,a,theta=0.):
    k=np.diag(np.ones(n-1),1); k[0,1]=0.
    C=np.zeros((n,n)); C[0,1]=C[1,0]=1.
    return np.kron(k+k.T+np.diag((a-d)*(np.arange(n)>0)),I)+np.kron(np.eye(n),d*B)+np.kron(C,np.cos(theta)*X+np.sin(theta)*Y)
def confidence(dx,y):
    q=[(dx+s*.048)/(T*(y+b*.024)) for s in [-1,1] for b in [-1,1]]
    return min(q),max(q)
rows=[];series=[];tests=[]
for n in [2,12,36]:
    for a in [.5,1.5]:
        for d in [.25,1.25]:
            psi=np.kron(np.eye(n)[0],plus)
            for theta in [0.,.4,np.pi/2]:
                H=model(n,d,a,theta)
                x0,x1,y,_=run(H,psi,T,18)
                lo,hi=confidence(x1-x0,y)
                est=(x1-x0)/T/y
                rows.append(dict(n=n,step=a,gap=d,axis=theta,start=x0,end=x1,meanY=y,gap_estimate=est,
                                 lower=lo,upper=hi))
                if theta==0:
                    assert abs(est-d)<1.e-8 and y>=np.sinc(np.hypot(2,1.25)*T/np.pi)-1.e-9
            if n==36 and a==1.5:
                for theta in [0.,np.pi/2]:
                    for t in np.linspace(.04,2.,65):
                        u,v,y,_=run(model(n,d,a,theta),psi,t,24)
                        series.append(dict(d=d,angle=theta,t=t,x=v,meanY=y,ratio=(v-u)/t/y if abs(y)>.01 else ''))
                u,v,y,_=run(model(n,d,a),np.kron(np.eye(n)[0],[1.,0.]),T,18)
                assert max(abs(u),abs(v),abs(y))<1.e-9
for d in [.25,1.25]:
    x0,x1,y,_=run(d*B+X,plus,T,24)
    bound=np.sinc(np.hypot(2,d)*T/np.pi)
    assert abs(y-bound)<1.e-9
    x0,x1,y,_=run(d*B,plus,2*np.pi/d,24)
    assert abs(x1-x0)+abs(y)<1.e-9
def herm(n):
    H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    H=H+H.conj().T
    return H/np.linalg.norm(H,2)
for i in range(30):
    n=4
    d=rng.uniform(.05,1.25)
    F,R,C,D=[herm(n) for _ in range(4)]
    def H(t):return np.kron(7*F+5*np.sin(6*t)*R,I)+np.kron(.5*(C+np.cos(9*t)*D),X)+np.kron(np.eye(n),d*B)
    x,y=[np.kron(np.eye(n),q) for q in (X,Y)]
    psi=np.kron(np.eye(n)[0],plus)
    for tol in (1.e-6,1.e-11):
        sol=solve_ivp(lambda t,v:-1j*H(t)@v,(0,T),psi,dense_output=True,atol=tol/10,rtol=tol,method="DOP853")
        assert sol.success
        Xend=np.vdot(sol.y[:,-1],x@sol.y[:,-1]).real
        for k in [3,8,24,48]:
            p,r=leggauss(k)
            a=sol.sol((p+1)*T/2)
            mean=np.sum(a.conj()*(y@a),axis=0).real@r/2
            tests.append(dict(case=i,gap=d,tol=tol,nodes=k,meanY=mean,error=abs(Xend-d*T*mean)))
    assert tests[-1]['error']<1.e-8 and mean>=np.sinc(np.hypot(2,d)*T/np.pi)-1.e-9
save('slope-data',rows)
save('slope-series',series)
save('slope-tests',tests)
fig,(a,b)=figure('slope','A local equation can isolate the detector frequency',size=(10.6,3.85))
for d,col in [(.25,blue),(1.25,orange)]:
    r=[v for v in series if v['d']==d and v['angle']==0]
    a.plot([v['t'] for v in r],[v['x'] for v in r],color=col,label=f'Gap {d:g}')
for ang,col,label in [(0.,blue,'Aligned'),(np.pi/2,orange,'Wrong axis')]:
    r=[v for v in series if v['d']==1.25 and v['angle']==ang and v['ratio']!='' and v['t']<1.4]
    b.plot([v['t'] for v in r],[v['ratio'] for v in r],label=label,color=col)
a.set(title='A wave remains near the detector',ylabel='Mean X reading',xlabel='Interval length in inverse hopping units')
b.set(title='Gap inferred from the two quadratures',ylabel='Inferred gap in hopping units',xlabel='Interval length in inverse hopping units')
for ax in (a,b):
    ax.axvline(T,color=gray,ls=':',alpha=.7)
    ax.legend(fontsize=8)
finish(fig,'slope')
