"""92M. Infer mode occupation with a loss-budgeted position alphabet."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.stats import beta,binom
from scipy.optimize import brentq
name='manyroutes'
rng=np.random.default_rng(92013)


def success(M,m):
    return ((np.sqrt(M-(M-1)*m)+(M-1)*np.sqrt(m))/M)**2


def needed(M,p):
    return np.maximum(0,np.sqrt(p)-np.sqrt((1-p)/(M-1)))**2


def lower(M,p,c):
    return np.maximum(0,(.19*needed(M,p)-c)/.09)


def check(M,k):
    # Pure states including a memory and a shared vacuum, actual optical
    # components with occupation 1, 2, 5, 19. Compress only the used span via SVD.
    z=rng.normal(size=(5,2))+1j*rng.normal(size=(5,2))
    z[0]*=10**rng.uniform(-1,1)
    z/=np.linalg.norm(z)
    V=np.zeros((2+8*M,M),complex)
    V[:2,:]=z[0,:,None]
    for j in range(M):
        V[2+j*8:2+(j+1)*8,j]=z[1:].ravel()
    w=np.linalg.norm(z,axis=1)**2
    C=w@(1-.9**np.array([0,1,2,5,19]))
    u,_,v=np.linalg.svd(V,full_matrices=False)
    basis=u@v
    R=basis.conj().T@V
    score=(np.abs(np.diag(R))**2).mean()
    Y=R@np.diag(np.diag(R).conj())/M
    slack=min(np.linalg.eigvalsh(Y-np.outer(y,y.conj())/M)[0] for y in R.T)
    assert np.linalg.norm(Y-Y.conj().T)+abs(np.trace(Y)-score)<1e-8 and slack>=-1e-8
    assert abs(score-success(M,1-w[0]))<1e-8 and abs(needed(M,score)-1+w[0])<1e-8
    lo=lower(M,score,C)
    assert lo<=w[1]+1e-8
    return dict(M=M,k=k,vacuum=w[0],F=w[1],score=score,C=C,lower=lo,dual_gap=np.trace(Y).real-score,
                slack=slack)


save(name+'-data',[check(M,k) for M in [2,3,4,8,15,24] for k in range(30)])
# Gate events. Even when no signal triggers, symmetric backgrounds alone give chance.
def reader(M,t,q):
    factor=-np.expm1(M*np.log1p(-q))/(M*q) if q else 1
    return t*factor+(1-t)/M


def all_gates(M,t,q):
    p=t+(1-t)*q
    r=binom.pmf(np.arange(M),M-1,q)
    return p*(r@(1/np.arange(1,M+1)))+(1-p)*r[0]/M


grid=[]
for M in (2,3,16,64,256,2048):
    for q in (0,1e-5,.002,.08):
        for t in (0,.02,.8,1):
            p=reader(M,t,q)
            a=all_gates(M,t,q)
            assert abs(p-a)<1e-8
            grid.append(dict(M=M,q=q,t=t,summed=a,formula=p))
save(name+'-gates',grid)
prior=np.array([.005,.994,.001])
dark=1e-5
def click(h):
    return 1-prior@((1-h)**np.arange(3))

C=1-(1-dark)*(1-click(.1))
def design(k,loss):
    M=2**k
    t=click(.97*.98*(1-loss)**k)
    p=reader(M,t,dark)
    f=lower(M,p,C)
    return dict(k=k,M=M,loss=loss,signal=t,accuracy=p,occupied=needed(M,p),F=f,
                falsely_incoherent=(M*p-1)/(M-1),ideal_scaling=lower(M,reader(M,click(.97*.98),0),C))


table=[design(k,loss) for k in range(1,17) for loss in [0,.001,.01]]
save(name+'-design',table)
def binary_four(loss):
    d=2*design(1,loss)['accuracy']-1
    def fn(s):
        def trial(t):
            z=(d-s-t)/(1-s-t)
            return .1*s+.19*t+(1-.9**4)*(1-s-t)*(1-np.sqrt(1-z*z))
        from scipy.optimize import minimize_scalar
        return min(trial(0),trial(d-s),minimize_scalar(trial,bounds=(0,d-s),method='bounded').fun)-C
    return 0 if fn(0)<=0 else brentq(fn,0,d)
save(name+'-price',[dict(loss=loss,binary_four=binary_four(loss),
    best=max(r['F'] for r in table if r['loss']==loss),
    exits=max((r for r in table if r['loss']==loss),key=lambda r:r['F'])['M']) for loss in [0,.001,.01]])
controls=[]
for m in [.01,.2,.5,1]:
    for M in (2,4,64):
        p=success(M,m)
        controls.append(dict(kind='pure',M=M,actual=m,accuracy=p,wrong=(M*p-1)/(M-1),inferred=needed(M,p)))
for mu in (.1,1,3):
    t=1-np.exp(-mu*.98*.97*.999**6)
    p=reader(64,t,dark)
    v=1-(1-dark)*np.exp(-mu*.1)
    assert lower(64,p,v)<=mu*.97*np.exp(-mu)+1e-8
    controls.append(dict(kind='laser',M=64,actual=1-np.exp(-mu*.97),accuracy=p,wrong=(64*p-1)/63,inferred=needed(64,p)))
controls.append(dict(kind='leaked',M=64,actual=0,accuracy=1,wrong=1,inferred=1))
save(name+'-controls',controls)


def test(loss):
    N=2000000
    p=design(6,.001)['accuracy']
    A=rng.binomial(N,p*(1-loss),10000)
    B=rng.binomial(N,C*(1-loss)+loss,10000)
    u=beta.ppf(.0025,A,N+1-A)-.001
    v=beta.ppf(.9975,B+1,N-B)+.001
    f=lower(64,u,v)
    return dict(N=N,P=p,C=C,missing=loss,mean=f.mean(),q05=np.quantile(f,.05),
                q95=np.quantile(f,.95),power=(f>.70).mean())


fore=[test(m) for m in [0,.0005,.001,.0015,.002,.0025,.003,.004,.005,.01]]
save(name+'-power',fore)
fig,(ax,bx)=figure(name,'Do extra destinations pay for themselves?',(10.3,3.85))
ms=np.linspace(0,1,300)
for M,col in [(2,orange),(8,green),(64,blue)]:
    ax.plot(ms,success(M,ms),label=str(M)+' exits',color=col)
ax.plot(ms,ms,ls='--',color=gray,label='Infinite limit')
ax.legend(fontsize=8)
ax.set(xlabel='Probability of nonempty transmission',ylabel='Best route accuracy')
for loss,col in [(0,blue),(.001,green),(.01,orange)]:
    rs=[r for r in table if r['loss']==loss]
    bx.plot([r['k'] for r in rs],[r['F'] for r in rs],marker='.',color=col,label=f'{100*loss:g}% per stage')
bx.axhline(binary_four(.001),color=gray,ls='--',label='Two exits, four phases (0.1%)')
bx.set(xlabel='Switch stages (six gives 64 exits)',ylabel='Lower limit on accepted single weight')
bx.legend(fontsize=8)
finish(fig,name)
