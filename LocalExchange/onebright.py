"""Path and number verification using threshold measurements and a bypass."""
from fractions import Fraction as F
from itertools import product
from scipy.linalg import expm
from common import np,save,figure,finish,blue,orange,green,gray
name='onebright'
rng=np.random.default_rng(73017)
eps=1e-8

def calc(x,e,d,cost=1.):
    m=len(e)
    k=np.sqrt(x)
    b=np.r_[1.,k]
    b/=np.linalg.norm(b)
    I=np.eye(m)
    X=np.zeros((m,m))
    C=np.diag((np.outer(e,e)*(1-I)).ravel())
    Y=cost*C
    for j,(a,t) in enumerate(zip(k,d)):
        h=(I[j+1]-a*I[0])/np.sqrt(1+a*a)
        P=t*np.outer(h,h)
        X+=P
        Y+=np.eye(m*m)-np.kron(I-P,I-P)
    return X,Y,b,C

def fock(n,x,e,d):
    # Basis states, no-click and exactly-one-click effects.
    def configs(z,m):
        if m==1:
            yield (z,)
        else:
            for a in range(z+1):
                for r in configs(z-a,m-1):
                    yield (a,)+r
    S=list(configs(n,len(e)))
    where={s:i for i,s in enumerate(S)}
    N=np.array(S)
    silent=(1-np.array(e))**N
    c=1-silent.prod(axis=1)
    for j,p in enumerate(silent.T):
        c-=(1-p)*np.delete(silent,j,axis=1).prod(axis=1)
    M=np.diag(c)
    for j,(a,t) in enumerate(zip(np.sqrt(x),d),1):
        T=np.zeros_like(M)
        for i,s in enumerate(S):
            if s[j]:
                u=list(s)
                u[j]-=1
                u[0]+=1
                T[where[tuple(u)],i]=np.sqrt(u[0]*s[j])
        V=expm(np.arctan(a)*(T-T.T))
        M+=V.T@np.diag(1-(1-t)**N[:,j])@V
    return M,N

data,controls,cert,trial,power=[],[],[],[],[]
def run(label,x,e,d,check=True):
    X,Y,b,C=calc(x,e,d)
    h1=np.linalg.eigvalsh(X)[1]
    w,V=np.linalg.eigh(Y)
    h2=w[0]
    gap=min(h1,h2)
    m=len(e)
    both=np.kron(b,b)
    coin=both@C@both
    assert np.linalg.norm(X@b)<eps and abs(both@Y@both-coin)<eps
    pair=V[:,0].reshape(m,m)
    if check:
        assert gap>eps and np.linalg.norm(pair-pair.T)<eps
    controls.append(dict(case=label,x=' '.join(map(str,x)),e=' '.join(map(str,e)),
                   d=' '.join(map(str,d)),one=h1,two=h2,gap=gap,matched_two=coin,
                   two_schmidt_max=np.linalg.svd(pair,compute_uv=False)[0]**2,
                   symmetry=np.linalg.norm(pair-pair.T)))
    if check:
        floor=0.
        for n in range(7):
            G,S=fock(n,x,e,d)
            v=np.linalg.eigvalsh(G)
            test=v[0]
            if n==1:
                assert abs(v[1]-h1)<eps
            if n==2:
                Q=np.zeros((m*m,len(S)))
                for i,j in product(range(m),repeat=2):
                    z=np.eye(m,dtype=int)[i]+np.eye(m,dtype=int)[j]
                    Q[i*m+j,np.all(S==z,axis=1)]=1/np.sqrt(1+(i!=j))
                assert np.linalg.norm(Q.T@Y@Q-G)<eps and abs(test-h2)<eps
            assert test>=floor-eps
            floor=test
            a=rng.normal(size=len(S))+1j*rng.normal(size=len(S))
            a/=np.linalg.norm(a)
            data.append(dict(case=label,sector=n,size=len(S),minimum=test,random=np.vdot(a,G@a).real,
                             one_wrong=v[1] if n==1 else '',pair_floor=h2))
    return gap
x=[.70,.30]
eta=.80
gap=run('primary',x,[eta]*3,[eta]*2)
run('held',[.60,.30,.10],[.85,.65,.65,.65],[.6,.6,.6])
run('equal',[.5,.5],[1.]*3,[1.]*2)
run('missing_link',x,[eta]*3,[eta,0],False)
run('one_disabled',x,[eta,eta,0],[eta]*2,True)
run('only_one_live',x,[eta,0,0],[eta]*2,False)
for j in range(12):
    run('random%d'%j,list(rng.uniform(.1,1.,2)),list(rng.uniform(.2,1.,3)),list(rng.uniform(.2,1.,2)))
# Exact arithmetic for the primary gap. Similarity by diag(1,sqrt(x1),sqrt(x2)).
def exact():
    x=[F(7,10),F(3,10)]
    e=F(4,5)
    I=np.array([[F(i==j) for j in range(3)] for i in range(3)],dtype=object)
    B=np.kron(I,I)
    Y=np.diag([e*e*(i!=j) for i in range(3) for j in range(3)])
    X=I*0
    for i,z in enumerate(x,1):
        P=I*0
        P[0,0],P[0,i],P[i,0],P[i,i]=z,-z,F(-1),F(1)
        P=P*(e/(1+z))
        X=X+P
        Y=Y+B-np.kron(I-P,I-P)
    R=np.diag([F(1)]+x)
    mode=np.array([F(1)]+x)
    # Lift the zero eigenvalue of X to 1 using its metric projector.
    A=R@X+np.outer(mode,mode)/sum(mode)
    lo=F(int(gap*10**6),10**6)
    for label,mat,metric in [('one',A,R),('two',np.kron(R,R)@Y,np.kron(R,R))]:
        for z in [lo,lo+F(1,10**6)]:
            H=mat-metric*z
            assert np.array_equal(H,H.T)
            for i in range(len(H)):
                t=H[i,i]
                cert.append(dict(sector=label,shift=str(z),index=i,numerator=t.numerator,
                                 denominator=t.denominator,positive=int(t>0)))
                if z==lo:
                    assert t>0
                if t<=0:
                    break
                H[i+1:,i+1:]-=np.outer(H[i+1:,i],H[i,i+1:])/t
    assert any(not r['positive'] for r in cert)
    return float(lo)
h=exact()

path=np.array([.5,.35,.15])
mix=[.295,.7,.005]
tol=.006
def radius(n):
    return (3+3/h)*np.sqrt(np.log(1/.001)/(2*n))
def theory(src):
    if src=='coherent':
        off=np.exp(-eta*path)
        A=1-off.prod()
        C=A-sum((1-off[i])*np.delete(off,i).prod() for i in range(3))
        return A,C,1/np.e
    A=mix[1]*eta+mix[2]*(2*eta-eta**2)
    C=mix[2]*eta**2*(1-path@path)
    return A,C,mix[1]
def test(n,src):
    A,C,p=theory(src)
    choice=rng.integers(3,size=n)
    number=rng.poisson(1.,n) if src=='coherent' else rng.choice(3,n,p=mix)
    # Choose the analysis optics on every trial and sample its output channels.
    outcomes=np.zeros((n,3),bool)
    for j in range(3):
        y=np.sqrt(path)
        if j:
            k=np.sqrt(x[j-1])
            y[[0,j]]=np.array([[1,k],[-k,1]])@y[[0,j]]/np.sqrt(1+k*k)
        for l in range(max(number)):
            idx=np.flatnonzero((number>l)&(choice==j))
            dyn=idx[rng.random(len(idx))<eta]
            outcomes[dyn,rng.choice(3,size=len(dyn),p=y**2)]=True
    count=outcomes.sum(1)
    direct=choice==0
    anyhit=direct&(count>0)
    coinc=direct&(count>1)
    dark=(choice!=0)&outcomes[np.arange(n),choice]
    for obs,prob in [(anyhit,A/3),(coinc,C/3),(dark,0.)]:
        assert abs(obs.mean()-prob)<5*np.sqrt(prob*(1-prob)/n)+.0001
    Z=3*(anyhit-(coinc.astype(float)+dark)/h)
    lower=(Z.mean()-radius(n)-tol)/eta
    trial.append(dict(n=n,case=src,direct=direct.sum(),miss=(direct&(count==0)).sum(),
                      sole=(direct&(count==1)).sum(),coinc=coinc.sum(),dark=dark.sum(),
                      A=A,C=C,expected=A-C/h,score=Z.mean(),radius=radius(n),
                      lower=max(0.,lower),classical_cap=1/np.e,reject=int(lower>1/np.e),truth=p))
for n in (5000,100000,500000):
    for src in ('primary','coherent'):
        test(n,src)
A,C,p=theory('primary')
for n in (5000,10000,20000,50000,100000,200000,300000,500000):
    minimum=(A-C/h-2*tol-2*radius(n))/eta
    power.append(dict(n=n,safe_gap=h,ideal=(A-C/h)/eta,worst=minimum,
                      power=.999 if minimum>1/np.e else 0.))
for label,rows in zip(('data','controls','exact','trials','power'),(data,controls,cert,trial,power)):
    save(name+'-'+label,rows)
fig,(ax,bx)=figure(name,'Which optical states can pass both tests?',(10.5,4.05))
for kind,c,label in [('primary',blue,'70/30'),('held',orange,'60/30/10'),('equal',green,'50/50, ideal counters')]:
    y=[r['minimum'] for r in data if r['case']==kind]
    ax.plot(range(7),y,color=c,label=label,lw=1.8,marker='o',ms=5)
ax.set(xlabel='Number of photons in the input',ylabel='Smallest possible total error')
ax.legend(fontsize=9)
for i,t in enumerate(['primary','coherent']):
    y=[r['lower'] for r in trial if r['case']==t]
    bx.bar(np.arange(3)+(i-.5)*.34,y,width=.32,color=[blue,orange][i],
           label=['Mixture','Coherent'][i])
bx.axhline(1/np.e,color=gray,ls='--',lw=1.4,label='Classical limit')
bx.set_xticks(range(3),['5,000','100,000','500,000'])
bx.set(xlabel='Number of launches',ylabel='Lower bound on matched one-photon weight',ylim=(0,.83))
bx.legend(ncols=3,fontsize=8.5,loc='upper center')
finish(fig,name)
