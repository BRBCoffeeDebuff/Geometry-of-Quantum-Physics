"""92B. A late binary phase choice and the meter that is still free."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import minimize_scalar
name='lastsign'
rng=np.random.default_rng(92002)
L=9/32
W=1+L


def error(x,A,O,d):
    return W/2-d*(1-d)*(A+L*(1+x)/2)-L*d*np.sqrt(
        np.maximum(0,(1-x)**2-d*(2-d)*(1-x-2*O)**2))/2


def credit(high,low,d):
    op=d*(2-d)*high-d*d*low
    return np.maximum(0,np.linalg.eigvalsh(op)).sum()/2


def sample(dim,rank,k):
    x=rng.uniform() if k>1 else float(k)
    times=x*rng.dirichlet(np.ones(8))
    A=times@np.arange(8,0,-1)/8
    B=rng.normal(size=(dim,rank))+1j*rng.normal(size=(dim,rank))
    B*=np.sqrt(1-x)/np.linalg.norm(B)
    O=np.linalg.norm(B[1::2])**2
    U=np.diag((-1.)**np.arange(dim))
    H=B@B.conj().T
    H2=U@H@U
    d=rng.choice([1.,.5,rng.random()])
    first=.5-d*(1-d)*A
    def direct(gain):
        return first+L*(.5-d*(1-d)*x-gain)
    measured=direct(credit(H,H2,d))
    h=B.flatten()
    l=(U@B).flatten()
    pure=direct(credit(np.outer(h,h.conj()),np.outer(l,l.conj()),d))
    bound=error(x,A,O,d)
    assert abs(pure-bound)<1e-8 and measured>=bound-1e-8
    return dict(dim=dim,rank=rank,sample=k,x=x,A=A,O=O,d=d,predicted=bound,
                joint=pure,accessible=measured)


save(name+'-data',[sample(dim,rank,k) for dim,rank in [(2,1),(5,1),(6,3),(9,4)]
                   for k in range(70)])
x=.25; A=26/128
scan=[]
for O in np.linspace(0,.75,151):
    res=minimize_scalar(lambda d:error(x,A,O,d),bounds=(0,1),method='bounded',
                        options=dict(xatol=1e-13))
    d=res.x
    for n in [1,3,9]:
        h=np.zeros(n+1)
        h[[0,n]]=np.sqrt([.75-O,O])
        l=(-1.)**np.arange(n+1)*h
        g=credit(np.outer(h,h),np.outer(l,l),d)
        calc=W/2-d*(1-d)*(A+L*x)-L*g
        assert abs(calc-res.fun)<1.e-8
    # Discarding the phase destroys all late sign information.
    dephased=W/2-d*(1-d)*(A+L)
    causal=error(x,A,.375,d)
    assert causal<=calc+1.e-8<=dephased+2.e-8
    scan.append(dict(O=O,setting=d,optical=calc,bound=res.fun,
                     dephased=dephased,sign_wire=causal))
save(name+'-curve',scan)


def certified(AU,xL,xU,OL,n=512):
    # Whole intervals, not a finite list of settings. Use upper saving.
    t=np.maximum(0,2*OL-(1-xL))
    m=1-xL
    if np.any(t>m+1.e-10):
        raise ValueError("inconsistent inputs")
    lo=np.arange(n)/n
    hi=lo+1/n
    mid=np.clip(.5,lo,hi)
    C=AU+L*(1+xU)/2
    gain=np.zeros_like(C)
    for j in range(n):
        R=np.maximum(0,m*m-lo[j]*(2-lo[j])*t*t)
        gain=np.maximum(gain,mid[j]*(1-mid[j])*C+L*hi[j]*np.sqrt(R)/2)
    return W/2-gain-1.e-12


grid=[]
for n in [8,32,128,512,2048,8192,32768]:
    z=certified(A, x,x,.5,n)
    assert z<=scan[100]['optical']+1.e-10
    grid.append(dict(intervals=n,lower=z,rotation=scan[100]['optical'],
                     causal=certified(A,x,x,0,n)))
save(name+'-grid',grid)
# Direct histories. On a late monitor the odd arm is read intact.
def forecast(missing):
    N=500000
    repeats=10000
    law=[];loss=[];early=[];flag=[]
    for y,s in [(1,1),(0,-1)]:
        for k in range(4):
            law.append(1/32);flag.append(1);early.append(1-k/8)
            loss.append(y*k/8+(W-k/8)/4)
        for f in [1,-1]:
            law.append((.5+s*f/np.sqrt(2))**2/4)
            amount=(.5+f/np.sqrt(2))**2/1.5
            loss.append(y+L*(amount-y)**2);flag.append(0);early.append(0)
    assert abs(np.dot(law,loss)-.47265625)<1.e-8 and abs(np.dot(law,early)-A)<1.e-8
    rec=rng.multinomial(N,np.r_[np.array(law)*(1-missing),missing],size=repeats)/N
    odd=rng.binomial(N,.5*(1-missing),size=repeats)/N
    radius=np.sqrt(np.log(1000)/(2*N))
    AU=np.minimum(1,rec@np.r_[early,1]+radius+.0005)
    xL=np.maximum(0,rec@np.r_[flag,0]-radius-.0005)
    xU=np.minimum(1,rec@np.r_[flag,1]+radius+.0005)
    OL=np.maximum(0,odd-radius-.002)
    high=rec@np.r_[loss,W]+W*radius+.0015
    bound=certified(AU,xL,xU,OL)
    no_parity=certified(AU,xL,xU,0.)
    reject=high<bound
    return dict(missing=missing,N=N,score_upper=high.mean(),optical_floor=bound.mean(),
                causal_floor=no_parity.mean(),power=reject.mean(),mc_se=reject.std()/np.sqrt(repeats),
                causal_power=(high<no_parity).mean())


power=[forecast(v) for v in [0,.002,.004,.006,.008,.01,.012,.014,.02]]
save(name+'-power',power)
fig,(ax,bx)=figure(name,'Choose the sign only after the early readings are sealed',(10.8,4.2))
t=[j['O'] for j in scan]
ax.plot(t,[j['bound'] for j in scan],color=blue,label='Best common size')
ax.axhline(scan[75]['bound'],color=gray,ls=':',label='Knowing the final sign freely')
ax.axhline(.47265625,color=green,ls='--',label='Variable at the chosen point')
ax.scatter([.5],[scan[100]['bound']],color=orange,zorder=4)
ax.set(xlabel='Probability of both no start and odd late number',
       ylabel='Weighted error',title='Only the late parity balance enters')
ax.legend(fontsize=8)
for key,c,label in [('power',blue,'With late parity'),('causal_power',gray,'Ignoring late parity')]:
    bx.plot([100*j['missing'] for j in power],[j[key] for j in power],color=c,marker='o',label=label)
bx.set(xlabel='Missing records (%)',ylabel='Rejection probability',
       title='Simulated variable load at the same early rates',ylim=(-.05,1.05))
bx.legend(fontsize=8)
finish(fig,name)
