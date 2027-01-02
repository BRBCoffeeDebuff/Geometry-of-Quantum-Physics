"""91P. One absent column and the timing of conclusive decisions."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.linalg import dft,hadamard
from scipy.optimize import brentq,minimize
name="unusedwave"
rng=np.random.default_rng(91016)


def tails(U):
    n=len(U)
    z=U[:,0]
    assert np.min(abs(U[-1]))>1e-8
    ratios=U[-1,1:]/z[-1]
    bad=abs(U[:,1:]-np.outer(z,ratios))>1e-9
    return np.max(bad*np.arange(1,n+1)[:,None],axis=0),abs(ratios)**2


def firstslots(L):
    n,m=L.shape
    first=np.full(m,n)
    for k in range(1,n):
        H=np.linalg.pinv(L[:k])@L[:k]
        first[(first==n)&(np.real(np.diag(H))>1-1e-10)]=k
    return first


def optimize(L,first):
    # Upper bound using only eligibility by prefix span, and positivity
    # at the last deadline before completion. No missing column used.
    G=L[:-1].conj().T@L[:-1]
    m=len(first)
    benefit=(len(L)-first)/m

    def margin(p):
        return np.linalg.eigvalsh(G-np.diag(p))[0]

    def jac(p):
        return -abs(np.linalg.eigh(G-np.diag(p))[1][:,0])**2

    sol=minimize(lambda p:-benefit@p,np.zeros(m),jac=lambda p:-benefit,
                 bounds=[(0,1)]*m,method="SLSQP",options=dict(ftol=1e-11,maxiter=600),
                 constraints=dict(type="ineq",fun=margin,jac=jac))
    assert sol.success and margin(sol.x)>-1.e-8
    return -sol.fun


def study(U,case):
    n=len(U)
    m=n-1
    L=U[:,1:]
    assert np.max(abs(U.conj().T@U-np.eye(n)))<1e-8
    first,w=tails(U)
    verify=firstslots(L)
    assert np.array_equal(first,verify)
    ell=n-first
    root=np.sqrt(ell/w)
    a=brentq(lambda a:np.dot(w,np.maximum(0,root/a-1))-1,1e-12,max(root),xtol=1e-14)
    p=np.maximum(0,1-a/root)
    assert abs(np.dot(w,p/(1-p))-1)<1e-8
    save_time=ell@p/m
    opt=optimize(L,verify)
    assert abs(save_time-opt)<1e-8
    err=0
    for k in range(1,n):
        G=L[:k].conj().T@L[:k]
        available=first<=k
        assert min(np.linalg.eigvalsh(G-np.diag(available*p)))>-1e-8
        for _ in range(8):
            x=rng.random(m)*available
            if rng.random()<.3:
                x=rng.random(m)
            x*=rng.uniform(.01,.99)
            true=min(np.linalg.eigvalsh(G-np.diag(x)))>=-1e-9
            predicted=not np.any(x[~available]) and w@(x/(1-x))<=1
            err+=int(true!=predicted)
    assert err==0
    return dict(case=case,n=n,first_slot=min(first),mean_slot=n-save_time,
                slot_saving=save_time,independent=opt,early_probability=p.mean(),
                discrepancies=err),first,w,p


rows=[]
slots=[]
for n in [3,4,6,8,12,16]:
    cases=[('Fourier',dft(n,scale='sqrtn'))]
    if n in [4,8,16]:
        cases.append(('Sylvester',hadamard(n)/np.sqrt(n)))
    if n==12:
        cases.append(('product',np.kron(dft(3),hadamard(4))/np.sqrt(n)))
    for lab,U in cases:
        for j in range(6):
            order=np.arange(n) if j==0 else rng.permutation(n)
            row,k,w,p=study(U[order],lab)
            rows.append(dict(**row,shuffle=j,order=' '.join(str(i+1) for i in order)))
            if j==0:
                slots.extend(dict(case=lab,n=n,label=i+1,eligible=k[i],weight=w[i],
                                  conditional=p[i]) for i in range(n-1))
save(name+'-data',rows)
save(name+'-slots',slots)
controls=[]
for n in [4,5,7,9]:
    for j in range(5):
        U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        row,k,w,p=study(U,'unequal')
        controls.append(dict(**row,test=j))
save(name+'-unequal',controls)
L=hadamard(4)[:,2:]/2
assert min(np.linalg.eigvalsh(L[:3].T@L[:3]-.5*np.eye(2)))>-1e-8

V=dft(8,scale='sqrtn')[:4,1:]
H=np.linalg.pinv(V)@V
conf=np.diag(H).real
h=max(conf)
assert abs(h-(.5+(2+np.sqrt(2))/16))<1e-8
for j in range(7):
    b=np.linalg.solve(V@V.conj().T,V[:,j])
    y=abs(b.conj()@V)**2
    assert abs(y[j]/sum(y)-conf[j])<1e-8
save(name+'-confidence',[dict(label=i+1,max_confidence=x) for i,x in enumerate(conf)])
N=100000
crit=.001+np.sqrt(np.log(200)/(2*N))
power=[]
for eta in [1.,.95,.75,.5,.3,.2]:
    for dark in [0,.002,.02]:
        c=eta/14*(1-dark)
        w=dark
        vals=rng.multinomial(N,[c,w,1-c-w],size=20000)[:,:2]@np.array([1-h,-h])/N
        hit=vals>crit
        power.append(dict(eta=eta,corrupt=dark,N=N,h=h,limit=crit,mean=c*(1-h)-w*h,
                          simulated=vals.mean(),power=hit.mean(),mc_se=hit.std()/np.sqrt(len(hit))))
save(name+'-power',power)
fig,(ax,bx)=figure(name,'One unused pattern tells us when to listen',(10.6,3.95))
for j,col in enumerate([blue,green,orange]):
    row=hadamard(8)[:,[4,2,1][j]]
    ax.step(np.arange(1,10)-.5,np.r_[row,row[-1]]*.25+2-j,where='post',color=col,lw=2)
    start=np.max(np.flatnonzero(row!=row[-1]))+1
    ax.fill_between([start+.5,8.5],1.6-j,2.4-j,color=col,alpha=.13)
ax.set(yticks=[0,1,2],yticklabels=['One slot','Two slots','Four slots'],
       xticks=range(1,9),xlabel='Slot',title='Final stretch of matching signs',xlim=(.4,8.6))
for lab,col in [('Sylvester',blue),('Fourier',orange)]:
    rr=[r for r in slots if r['case']==lab and r['n']==8]
    k=np.arange(1,8)
    prob=[sum(r['conditional'] for r in rr if r['eligible']<=i)/7 for i in k]
    bx.step(k,100*np.array(prob),color=col,where='post',label=lab)
    bx.scatter(k,100*np.array(prob),color=col,s=22)
bx.set(xlabel='Last received slot',ylabel='Already answered (%)',xticks=range(1,8),
       title='Shortest mean wait, before slot eight',ylim=(-.5,16))
bx.legend(fontsize=8,loc='upper left')
finish(fig,name)
