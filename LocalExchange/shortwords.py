"""Four-symbol certificate. All linear inequalities use whole records."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from itertools import product
from math import exp,log,ceil,sqrt
rng=np.random.default_rng(68003)
def allrows(k):
    a=np.zeros((1,2,2**k,2),int)
    a[0,0,0,0]=a[0,1,0,1]=1
    for j in range(k):
        b=np.zeros((3,len(a),2,2**k,2),int)
        b[:,:,:,::2,1]=a[:,:,:2**(k-1),0]
        b[:,:,:,1::2,0]=a[:,:,:2**(k-1),1]
        b[0,:,:,::2]+=a[:,:,:2**(k-1)]
        b[1,:,:,1::2]+=a[:,:,:2**(k-1)]
        b[2]*=2
        a=b.reshape(-1,2,2**k,2)
    return a.sum(3).reshape(-1,2**k)
def lp(k):
    M=allrows(k)
    assert (M.sum(axis=1)==2**k).all()
    w=2**(k-1)
    C=(M[:,:w]+M[:,::-1][:,:w])/2**k
    opt=linprog([-1/w]*w,C,np.zeros(len(C)),bounds=(-1,1),method='highs')
    assert opt.success
    return M,opt

scores=[]
for k in range(1,7):
    M,opt=lp(k)
    scores.append(dict(k=k,programs=len(M),separation=-opt.fun,
        coefficients=' '.join(format(x,'.10g') for x in opt.x)))
save('shortwords-data',scores)

a=np.array([735,611,-1377,707,459,-1377,51,663])
v=np.r_[a,a[::-1]]
assert abs(scores[3]['separation']-59/1377)<1e-9
assert max(allrows(4)@v)==0
M=allrows(3)
m=np.array([2,1,1,1])@M[[0,1,5,9]]
assert (m+m[::-1]==10).all()
# Check all five physical choices by direct optics including common basis change.
U=np.array([np.eye(2),np.array([[1,1],[1,-1]])/sqrt(2)])
Z=np.vstack([U[0],U[1],np.array([[1,1j]])/sqrt(2)])
change=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
def optics(axes,pulse):
    actions=np.array(list(product(range(5),repeat=4)))
    settings=np.array(list(product(range(2),repeat=4)))
    bank=.5*np.broadcast_to(np.eye(2)[None,:,None,:],(len(actions),2,16,2)).copy()
    words=np.zeros(bank.shape[:-1],dtype=int)
    for j in range(4):
        z=pulse[actions[:,j]]
        q=abs(np.einsum('sik,bk->bsi',axes[settings[:,j]],z))**2
        bank+=q[:,None]
        paid=bank>=1-1e-9
        assert (paid.sum(-1)==1).all()
        bank-=paid
        words=words*2+paid.argmax(-1)
    return v[words].sum(-1)
s=optics(U,Z)
assert s.max()==0 and (s==optics(U@change,Z@change.conj())).all()
save('shortwords-check',[dict(aims=''.join(map(str,w)),start_A=x,start_B=y)
     for w,(x,y) in zip(product(range(5),repeat=4),s)])
# Rational grid of incoming fractions. Verify all pairs over .49 separation.
grid=[]
for g in [100,200,400,800]:
    b=51*g//100
    lo=49*g//100
    count=0
    for x in range(b-lo+1):
        for y in range(x+lo,b+1):
            q=np.arange(g+1)
            ok=((q+x)%g<=b)&((q+y)%g<=b)
            d=np.abs((x+q[ok])%g-(y+q[ok])%g)
            assert min(d)>=lo
            nearest=np.abs(q[ok,None]-np.array([0,g//2,g])).min(1)
            assert nearest.max()<=3*g//100
            count+=int(ok.sum())
    grid.append(dict(steps=g,width=b,required_gap=lo,valid_maps=count))
save('shortwords-grid',grid)
# Conditional mean test by a product of nonnegative factors. The independent
# photon model is lower bounded by assigning every imperfect block the worst score.
S=v/1377
delta=S.mean()/32
def risk(penalty,p):
    y=np.r_[-penalty,0.,S]
    mass=np.r_[1-p**10,31*p**10/32,np.full(16,p**10/512)]
    mean=mass@y
    choice=np.arange(1,1000)/1000/penalty
    inv=(1/(1+choice[:,None]*y[None,:]))@mass
    i=inv.argmin()
    n=ceil(log(20000)/-log(inv[i]))+1 if inv[i]<1 else None
    return dict(cost=penalty,p=p,break_even=(penalty/(penalty+delta))**.1,mean=mean,
            tilt=choice[i] if n else '',inverse=inv[i] if n else '',
            blocks=n or '',miss=1000*exp(n*log(inv[i])) if n else '')
P=16*S.max()
riskrows=[risk(c,p) for c in [512*S.max(),P] for p in [1.,.9999999,.9999,.95]]
save('shortwords-risk',riskrows)
print(riskrows)
# Actual payment and reserve histories. A full missing gate invalidates the block.
trials=[]
N=250000
for case in ['photon','feedback','current leak','constant','with miss','fresh']:
    bank=np.zeros((N,2))
    bank[:,0]=.5
    if case=='feedback':bank=.5*np.eye(2)[rng.integers(2,size=N)]
    rec=np.empty((N,10),int)
    for j in range(10):
        setting=rng.integers(2,size=N)
        if case=='photon':
            rec[:,j]=rng.integers(2,size=N)
            continue
        if case=='feedback':k=2*rng.integers(2,size=N)+bank.argmax(1)
        elif case=='current leak':k=2*setting+rng.integers(2,size=N)
        elif case=='fresh':k=rng.integers(4,size=N)
        else:k=np.zeros(N,dtype=int)
        bank+=abs(np.einsum('ijk,ik->ij',U[setting],Z[k]))**2
        paid=bank>=1-1e-9
        bank-=paid
        assert (paid.sum(1)==1).all()
        rec[:,j]=paid.argmax(1)
    H=rec[:,:6].min(1)==rec[:,:6].max(1)
    code=rec[:,6:]@np.array([8,4,2,1])
    y=H*S[code]
    if case=='with miss':
        # One response deliberately omits payment on a negative-score branch.
        bad=H&(S[code]<0)
        y[bad]=-P
    se=y.std(ddof=1)/sqrt(N)
    expected=delta if case in ('photon','feedback','current leak') else None
    if expected is not None:assert abs(y.mean()-expected)<5*se
    else:assert y.mean()<=5*se+1e-9
    trials.append(dict(case=case,N=N,head=H.mean(),score=y.mean(),se=se,target=expected))
save('shortwords-trials',trials)
fig,(a,b)=figure('shortwords','A short test with a severe loss penalty')
a.bar(range(1,7),[r['separation'] for r in scores],color=blue)
a.set(title='Final letters after a long run',xlabel='Length of sequence',ylabel='Best fair mean under the constraints')
x=np.linspace(0,25,301)
for c,col,label in [(P,blue,'Four varied settings'),(512*S.max(),orange,'All setting words')]:
    b.plot(x,1000*((delta+c)*(1-x/1e6)**10-c),color=col,label=label)
b.axhline(0,color=gray,ls=':')
b.set(title='Effect of imperfect payments',xlabel='Bad gates per million, on average',
    ylabel='Mean score × 1,000',ylim=(-1,1.55))
b.legend(loc='lower left',fontsize=8)
finish(fig,'shortwords')
