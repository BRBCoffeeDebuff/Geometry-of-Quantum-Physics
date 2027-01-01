"""Recoverability from one outgoing probability with and without a pure start."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom,beta
import math
name='oneexit'
rng=np.random.default_rng(73011)
scan,checks,cases,trial,power=[],[],[],[],[]
def floor(d,a):
    v=d*a
    k=math.floor(v)
    return max(1.,(k+math.sqrt(max(0.,v-k)))**2)/d**2
def chan(d,a):
    # First conditional map is the component in a fixed outgoing direction.
    k=math.floor(d*a)
    D=np.zeros((d+1,d,d))
    if k==0:
        for i in range(d):
            D[i+1,0,i]=1.
        D[0,0,0]=np.sqrt(d*a)
        D[1,0,0]=np.sqrt(1-d*a)
        Y=np.diag([1/d]+[0.]*(d-1))
    else:
        s=np.clip(d*a-np.arange(d),0,1)**.5
        D[0]=np.diag(s)
        for i in range(1,d):
            D[i,0,i]=np.sqrt(max(0.,1-s[i]**2))
        Y=np.diag(s*s.sum()/d)
    return D,Y
def choi(A):
    r,m,d=A.shape
    assert np.linalg.norm(np.einsum('jma,jmb->ab',A.conj(),A)-np.eye(d))<1e-9
    v=A.transpose(2,1,0).reshape(d*m,r)/np.sqrt(d)
    return v@v.conj().T
def score(A,ops,Y=None):
    r,m,d=A.shape
    J=choi(A)
    assert np.linalg.norm(sum(B.conj().T@B for B in ops)-np.eye(m))<1e-9
    Z=np.zeros((d*d,d*d),complex)
    trace=0.
    for B in ops:
        L=np.kron(np.eye(d),B)
        Z+=L@J@L.conj().T
        trace+=sum(abs(np.trace(B@C))**2 for C in A)/d**2
    bell=np.eye(d).ravel()/np.sqrt(d)
    F=(bell@Z@bell).real
    err=abs(F-trace)
    if Y is not None:
        v=np.linalg.eigvalsh(np.kron(np.eye(d),Y)-J)[0]
        err=max(err,-v,abs(F-np.trace(Y).real/d))
    assert err<1e-9
    return F,err
def quat(A):
    U=[np.eye(2),np.array([[0,1j],[1j,0]]),np.array([[0,1],[-1,0]]),np.diag([1j,-1j])]
    X=np.array([[np.trace(B@C) for B in U] for C in A])
    t,V=np.linalg.eigh((X.conj().T@X).real/4)
    B=sum(b*u for b,u in zip(V[:,-1],U))
    assert abs(t[-1]-score(A,[B])[0])<1e-9
    return t[-1]
def random(rows,cols):
    return np.linalg.qr(rng.normal(size=(rows,cols))+1j*rng.normal(size=(rows,cols)))[0]
for d in [2,3,4,7]:
    sites=np.unique(np.clip(np.r_[np.linspace(0,1,101),
                        [i/d+eps for i in range(d+1) for eps in [-1e-6,0.,1e-6]]],0,1))
    for a in sites:
        A,Y=chan(d,a)
        F,error=score(A,[np.eye(d)],Y)
        assert abs(F-floor(d,a))<1e-9
        assert abs(np.linalg.norm(A[0])**2/d-a)<1e-9
        if d==2:
            assert abs(quat(A)-F)<1e-9
        scan.append(dict(d=d,a=a,return_opt=F,guarantee=floor(d,a),
                         inverse_floor=a*a,dual_and_trace_error=error))
    for j in range(24):
        m=d+j%2
        r=2+j%3
        A=random(m*r,d).reshape(r,m,d)
        # Tilt the basis toward the most likely outcome in half the cases.
        if j%4<2:
            L=A.reshape(r,-1)
            Q=np.linalg.eigh(L@L.conj().T)[1][:,::-1]
            A=(Q.conj().T@L).reshape(r,m,d)
        a=np.linalg.norm(A[0])**2/d
        u,s,v=np.linalg.svd(A[0],full_matrices=True)
        dec=[v.conj().T@u[:,:d].conj().T]
        for y in u[:,d:].T:
            dec.append(np.outer(np.eye(d)[0],y.conj()))
        F,err=score(A,dec)
        term=(s.sum()/d)**2
        assert F>=term-1e-9 and max(F,1/d**2)>=floor(d,a)-1e-9
        best=quat(A) if d==2 and m==2 else None
        if best is not None:
            assert best>=F-1e-9
        checks.append(dict(d=d,out=r,memory=m,a=a,minimum=floor(d,a),
                      one_term=term,polar=F,qubit_opt=best,trace_error=err))
# Independent mixed switch, kept in M. P and a zero target are swapped only on success.
# Kraus rows include a purifier of the classical switch, erased in the retained map.
for a in np.linspace(.5,1.,51):
    prob=2*a-1
    swap=np.zeros((2,2,2,2),complex)
    idle=np.zeros_like(swap)
    for i in range(2):
        for k in range(2):
            swap[k,i,i,k]=1
            idle[i,k,i,k]=1
    A=np.zeros((2,2,2,2,2),complex)
    A[0,:,0]=np.sqrt(prob)*swap[:,:,:,0]
    A[1,:,1]=np.sqrt(1-prob)*idle[:,:,:,0]
    measured=np.linalg.norm(A[:,0])**2/2
    A=A.reshape(4,4,2)
    Y=np.diag([prob,prob,(1-prob)/2,0.])
    opt,err=score(A,[np.eye(4)[:2],np.eye(4)[2:]],Y)
    D,T=chan(2,a)
    pure,err2=score(D,[np.eye(2)],T)
    wrong=score(D,[np.diag([1.,-1.])])[0]
    assert abs(measured-a)<1e-9 and abs(opt-(prob+(1-prob)/4))<1e-9
    cases.append(dict(a=a,switch=prob,pure_opt=pure,mixed_opt=opt,
                      phase_error=wrong,dual_and_trace_error=max(err,err2)))
alpha=.0005
def lo(k,n):
    return beta.ppf(alpha,k,n+1-k) if k else 0.
def hi(k,n):
    return beta.ppf(1-alpha,k+1,n-k) if k<n else 1.
a=.625
for n in (5000,100000):
    k=rng.binomial(n,a)
    lower=max(0.,lo(k,n)-.002)
    for tag,v in [('pure',.5625),('switch',.4375),('wrong_phase',.0625)]:
        z=rng.binomial(n,v)
        high=min(1.,hi(z,n)+.003)
        for i,q in [(k,a),(z,v)]:
            assert abs(i/n-q)<5*np.sqrt(q*(1-q)/n)+.0001
        trial.append(dict(n=n,case=tag,calibration=k,a_low=lower,minimum=floor(2,lower),
                     returned=z,upper=high,reject=int(high<floor(2,lower))))
for n in (500,1000,2000,5000,10000,20000,50000,100000):
    k=int(binom.ppf(.0005,n,.623))
    b=floor(2,max(0.,lo(k,n)-.002))
    top=int(binom.ppf(alpha,n,b-.003))-1
    assert hi(top,n)+.003<b
    power.append(dict(n=n,minimum_calibration=k,prediction=b,max_returns=top,
                       lower_power=.9995*binom.cdf(top,n,.4405)))
for tag,rows in [('data',scan),('checks',checks),('switch',cases),('trials',trial),('power',power)]:
    save(name+'-'+tag,rows)
fig,(ax,bx)=figure(name,'What one outgoing probability can guarantee',(10.5,4.1))
for d,c in [(2,blue),(3,green),(7,gray)]:
    sel=[r for r in scan if r['d']==d]
    ax.plot([r['a'] for r in sel],[r['return_opt'] for r in sel],color=c,label=str(d)+' labels')
x=np.linspace(0,1,400)
ax.plot(x,x*x,color=orange,ls='--',label='Inverse guarantee')
ax.legend(fontsize=9)
ax.set(xlabel='Probability of one specified outgoing state',ylabel='Least possible optimal return',ylim=(-.02,1.03))
x=[r['a'] for r in cases]
for name_key,c,l in [('pure_opt',blue,'Pure start'),('mixed_opt',orange,'Random switch')]:
    bx.plot(x,[r[name_key] for r in cases],color=c,label=l,lw=2)
bx.axhline(.5,color=gray,ls='--',label='Classical ceiling')
bx.scatter([.625,.625],[.5625,.4375],color=[blue,orange],zorder=4)
bx.set(xlabel='Same outgoing probability, two labels',ylabel='Optimal return',ylim=(.18,1.04))
bx.legend(fontsize=9)
finish(fig,name)
