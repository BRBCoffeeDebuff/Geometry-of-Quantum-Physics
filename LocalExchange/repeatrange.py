"""Joint range for a complex comparison and a sequential probability."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import block_diag
from scipy.stats import binom
name='repeatrange'
rng=np.random.default_rng(76012)


def complete(d,phases):
    # Orthonormal Fourier columns with uniform first column.
    F=np.fft.fft(np.eye(d))/np.sqrt(d)
    U=(F*np.r_[1.,np.conjugate(phases)])@F.conj().T
    P=np.array([np.diag(s) for s in np.eye(d)])
    Q=U@P@U.conj().T
    return P,Q,np.ones((d,1))/np.sqrt(d)


def combine(s1,s2,t):
    P,Q,Z=s1
    R,S,W=s2
    return tuple(np.array([block_diag(a,b) for a,b in zip(X,Y)])
                 for X,Y in [(P,R),(Q,S)])+(np.vstack([Z*np.sqrt(t),W*np.sqrt(1-t)]),)


def system(d,z,y):
    # z inside disk in normalized coordinates. y linearly interpolates
    # repeat probabilities. Implement all mixtures by pure direct sums.
    a=abs(z)
    rot=z/a if a else 1.
    n=d-1
    top=combine(complete(d,[rot]*n),complete(d,[-rot]*n),(1+a)/2)
    if d==2:return top
    if n%2:
        s=1
        pref=[s]
        x=(n*a-s)/(n-1)
    else:
        pref=[]
        x=a
    x=np.clip(x,-1,1)
    phases=pref+[x+1j*np.sqrt(1-x*x),x-1j*np.sqrt(1-x*x)]*(n//2)
    bot=complete(d,np.array(phases)*rot)
    return combine(top,bot,y)


def read(case,model,sharp=True):
    P,Q,Z=model
    d=len(P)
    a=P@Z
    b=Q@Z
    # Complex overlap of the two paths from independent phase settings.
    zero=np.linalg.norm(a-b)**2/4
    quad=np.linalg.norm(a-1j*b)**2/4
    g=1-2*zero+1j*(1-2*quad)
    assert abs(g-np.vdot(b,a))<1.e-10
    rho=Z@Z.conj().T
    states=P@rho@P.conj().transpose(0,2,1)
    effects=Q.conj().transpose(0,2,1)@Q
    joint=np.einsum('iab,jba->ij',states,effects).real
    assert abs(joint.sum()-1)<1.e-10 and joint.min()>-1.e-10
    r=np.trace(joint)
    top=1-4*zero/d
    low=abs(g)**2 if d>2 else top
    if sharp:
        assert low-1.e-9<=r<=top+1.e-9 and abs(g-1/d)<=1-1/d+1.e-9
        # Independent squared distances to the row averages.
        paths=Q[:,None,:,:]@a[None,:,:,:]
        slack=0.
        for j in range(d):
            off=np.delete(paths[j],j,axis=0)
            slack+=np.linalg.norm(off-off.mean(0))**2
        assert abs(top-r-(d-1)*slack/d)<1.e-9
    return dict(case=case,d=d,minus=zero,quarter=quad,real=g.real,imag=g.imag,
                repeat=r,low=low,high=top,excess=r-top)


rows=[]
for d in [2,3,4,5,7]:
    for radius in [0.,.1,.45,.8,1.]:
        for theta in [0.,.63,np.pi/2,np.pi,5.47]:
            z=radius*np.exp(1j*theta)
            for f in [0.,.25,.5,1.]:
                row=read('construct',system(d,z,f))
                assert abs(row['real']+1j*row['imag']-(1+(d-1)*z)/d)<1.e-9
                assert abs(row['repeat']-(1-f)*row['low']-f*row['high'])<1.e-9
                rows.append(row)
save(name+'-data',rows)
scan=[]
for d in [2,3,4,5,7]:
    for rep in range(150):
        n=d+rep%3
        X=rng.normal(size=(n,n))
        W=rng.normal(size=(n,2))
        if rep%2:
            X=X+1j*rng.normal(size=(n,n))
            W=W+1j*rng.normal(size=W.shape)
        V,_=np.linalg.qr(X)
        P=np.array([np.diag((np.arange(n)%d==k).astype(float)) for k in range(d)])
        Q=V@P@V.conj().T
        Z=W/np.linalg.norm(W)
        scan.append(read('complex' if rep%2 else 'real',(P,Q,Z)))
save(name+'-scan',scan)
P,Q,Z=complete(3,[-1.,-1.])
controls=[read('commuting',(P,P,Z)), read('unsharp identical',(np.tile(np.eye(3)/np.sqrt(3),(3,1,1)),)*2+(Z,),False)]
controls.append(read('phase',(P,np.exp(1j*np.arccos(-.2))*P,Z),False))
R=np.array([np.linalg.matrix_power(np.roll(np.eye(3),1,axis=0),i)@p for i,p in enumerate(P)])
controls.append(read('reprepare',(R,Q,Z),False))
B,C,W=combine((P,Q,Z),(P,P,Z),.5)
u=np.r_[np.full(3,2/3)-np.eye(3)[1],-2*np.eye(3)[1]]/np.sqrt(5)
L=np.outer(u,u)
assert np.linalg.norm(C[1]@L-L)<1.e-10
for t in [0.,1.e-5,.0001,.001,.01,.03,.1]:
    A=C.copy()
    A[0]+=np.sqrt(t)*L
    A[1]+=(np.sqrt(1-t)-1)*L
    assert np.linalg.eigvalsh(A).min()>-1.e-9
    assert np.linalg.norm((A@A).sum(0)-np.eye(6))<1.e-10
    row=read('unsharp '+str(t),(B,A,W),False)
    assert abs(row['repeat']-(5/9-t/6))<1.e-9
    if t==.01:assert row['excess']>0
    controls.append(row)
save(name+'-controls',controls)
# Target d=3 h=.60. Simulate independent groups and compute exact size by sums.
N,n=20000,600
rad=np.sqrt(np.log(1000)/(2*n))+.01
def limit(k):
    lo=k/n-rad
    return np.where(lo>2/3,-1.,np.minimum(1.,1-4*lo/3))


def exact(h,r):
    k=np.arange(n+1)
    return binom.pmf(k,n,h)@binom.sf(np.floor((limit(k)+rad)*n),n,r)


trials=[]
for tag,h,r in [('upper',.6,.2),('lower',.6,.04),('adverse null',.61,.21),
                ('imitation',.60,1.),('adverse imitation',.59,.99)]:
    k=rng.binomial(n,h,N)
    j=rng.binomial(n,r,N)
    weak=np.minimum(1.,(1/3+np.sqrt(10*np.maximum(0.,2/3-k/n+rad)))**2)
    trials.append(dict(law=tag,n=n,campaigns=N,rejected=(j/n-rad>limit(k)).sum(),
                       exact=exact(h,r),old_rejected=(((j/n-rad)>weak)|(k/n-rad>2/3)).sum()))
save(name+'-trials',trials)
fig,(l,r)=figure(name,'How often can two sharp readings agree?',(11.45,4.4))
x=np.linspace(0,2/3,500)
lo=(1-2*x)**2
hi=1-4*x/3
l.fill_between(x,lo,hi,color=blue,alpha=.14)
l.plot(x,lo,color=blue,lw=2,label='Lowest rate')
l.plot(x,hi,color=green,lw=2,label='Highest rate')
z=[a for a in scan if a['d']==3]
l.scatter([t['minus'] for t in z],[t['repeat'] for t in z],s=7,color=gray,alpha=.4)
l.plot([.6,.6],[.04,.20],color=orange,marker='o',lw=3,label='Test at 60%')
l.set(xlabel='Fraction at minus exit',ylabel='Probability of repetition',
      xlim=(-.01,.68),ylim=(-.03,1.04),title='Three labels, no other calibration data')
l.legend(fontsize=8)
theta=np.linspace(0,2*np.pi,501)
for d,col in [(5,green),(3,blue),(2,orange)]:
    z=1/d+(1-1/d)*np.exp(1j*theta)
    r.plot(z.real,z.imag,color=col,lw=2,label=str(d)+' labels')
r.axhline(0,color=gray,lw=.7)
r.axvline(0,color=gray,lw=.7)
r.scatter([-.2],[0],color=orange,s=40,zorder=3)
r.set(aspect='equal',xlabel='Real overlap',ylabel='Imaginary overlap',
      title='A quarter-turn also constrains the phase',xlim=(-.7,1.07),ylim=(-.9,.9))
r.legend(fontsize=8,loc='center left',bbox_to_anchor=(1.01,.5))
finish(fig,name)
