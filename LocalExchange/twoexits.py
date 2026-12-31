"""Two arms and a bypass. Note 68P. Detection errors are unconditional."""
from math import exp,sqrt,log
from common import np,save,figure,finish,blue,orange,green,gray
rng=np.random.default_rng(68016)
eps=1e-9
# Joint decision set before trials. 1800 main, 1800 bypass.
N=1800
large=.12
small=.009
bias=.002
def tail(a,b):
    return exp(-N*(a*log(a/b)+(1-a)*log((1-a)/(1-b))))
alpha=max(tail(large,.09+bias),tail(small,.0225-bias))
miss=tail(large,.16608-bias)+2*tail(small,bias)
assert alpha<.001 and miss<.001
def proj(x):return x@x.conj().T
def light(z):
    z=np.array(z)
    return z/np.linalg.norm(z)
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def record(P,Q,W):
    I=np.eye(len(P))
    T=I-P
    # Columns are incident fields with weights in their squared norms.
    def power(Z):return np.linalg.norm(Z)**2
    p=power(T@Q@W)
    m=power(T@(I-Q)@W)
    d=power(T@W)
    assert abs(sqrt(p)-sqrt(m))<=sqrt(d)+eps
    assert sqrt(d)<=sqrt(p)+sqrt(m)+eps
    assert abs(p-m)<=sqrt(d)+eps
    assert abs(p+m+power(P@Q@W)+power(P@(I-Q)@W)-1)<eps
    return np.array([p,m,d])
def basis(x):
    V=np.vstack([np.eye(len(x)),np.zeros((len(x),len(x)))])
    U=np.vstack([np.diag(x),np.diag(np.sqrt(1-x*x))])
    return V,proj(V),proj(U)
examples=[]
for tag,x,w in [('angles',np.r_[np.ones(11),np.full(289,8/17)],None),
                 ('diagonal impostor',np.array([1.,0.]),[.25,.75]),
                 ('all equal',np.array([.5,.5,.5]),None)]:
    if w is None:w=np.ones(len(x))/len(x)
    X,P,Q=basis(x)
    W=X*np.sqrt(w)
    p,m,d=record(P,Q,W)
    y=np.dot(w,x**4)
    assert abs(np.dot(w,x*x)-y-p)<eps and abs(p-m)<eps
    examples.append(dict(case=tag,plus=p,minus=m,bypass=d,first=np.dot(w,x*x),back=y))
l=examples[0]['minus']
assert l>.16608
# Replace Q's successful operation by a state reset into common direction e0.
# Equivalent probabilities from a one-record-per-input dilation.
x=np.r_[np.ones(11),np.full(289,8/17)]
X,P,Q=basis(x)
W=X/np.sqrt(len(x))
src=Q@W
v=X[:,0]
new=np.outer(v,np.sqrt((abs(src)**2).sum(0)))
assert abs(np.linalg.norm(new)**2-.25)<eps and np.linalg.norm((np.eye(len(P))-P)@new)<eps
examples.append(dict(case="reset Q",plus=0.,minus=l,bypass=0.,first=.25,back=.25))
save("twoexits-data",examples)
# Independent random principal directions and coherent mixtures.
for _ in range(1000):
    x=rng.uniform(size=5)
    X,P,Q=basis(x)
    A=light(rng.normal(size=(5,3))+1j*rng.normal(size=(5,3)))
    U=unit(10)
    a=record(proj(U@X),U@Q@U.conj().T,U@X@A)
    ref=(abs(A)**2).sum(1)@(x*x*(1-x*x))
    assert max(abs(a-np.array([ref,ref,0.])))<eps
    record(P,Q,light(rng.normal(size=(10,2))+1j*rng.normal(size=(10,2))))
# Bound on the signed imbalance, saturated by a suitable real reflection.
rows=[]
P=np.diag([1.,0.])
for d in [0.,.001,.01,.0225,.25,.81,1.]:
    a=np.array([[sqrt(1-d)],[sqrt(d)]])
    e=np.array([[0.],[1.]])
    v=light(a-e) if d<1 else np.array([[1.],[0.]])
    Q=proj(v)
    f=record(P,Q,a)
    g=record(P,Q,np.diag(a.ravel()))
    assert abs(f[1]-f[0]-sqrt(d))<eps
    for n in [32,128,512,2048]:
        r=np.arange(n)*np.pi/n
        # Direct two component products with real orientation sweep.
        p=(np.sin(r)*(np.cos(r)*a[0,0]+np.sin(r)*a[1,0]))**2
        m=(np.cos(r)*(-np.sin(r)*a[0,0]+np.cos(r)*a[1,0]))**2
        assert max(m-p)<=sqrt(d)+eps
        rows.append(dict(delta=d,n=n,grid=max(m-p),sharp=f[1]-f[0],incoherent=g[1]-g[0],
                        error=sqrt(d)-max(m-p)))
save("twoexits-grid",rows)
trials=[]
for tag,p,m,d in [('ideal',l,l,0.),('reset',0.,l,0.),('reset adverse',bias,l-bias,bias),
                    ('one arm lost',0.,l,0.),('both reset',0.,0.,0.),
                    ('commuting',0.,0.,0.),('threshold stress',.0205,.092,.0205)]:
    blocks=50000
    j=rng.multinomial(N,[p,m,1-p-m],size=blocks)/N
    k=rng.binomial(N,d,blocks)/N
    for z,b in zip([j[:,0],j[:,1],k],[p,m,d]):
        assert abs(z.mean()-b)<=5*sqrt(b*(1-b)/(N*blocks))+eps
    reject=(j[:,0]<small)&(j[:,1]>large)&(k<small)
    trials.append(dict(case=tag,blocks=blocks,N_each=N,plus=p,minus=m,bypass=d,
                  observed_plus=j[:,0].mean(),observed_minus=j[:,1].mean(),
                  observed_bypass=k.mean(),reject=reject.sum(),alpha=alpha,miss=miss))
save('twoexits-trials',trials)
fig,(ax,bx)=figure("twoexits","A dark output reveals a change inside one arm",(10,3.9))
s=np.arange(len(examples))
ax.bar(s-.18,[b["plus"] for b in examples],.36,color=blue,label="Q arm")
ax.bar(s+.18,[b["minus"] for b in examples],.36,color=orange,label="other arm")
ax.set_xticks(s,["original","uneven\nsource","equal\nangles","reset Q"])
ax.set(ylabel="fraction outside P",ylim=(0,.27))
ax.legend(ncol=2,fontsize=8,loc="upper left")
t=np.linspace(0,.22,400)
for k,c in [(.0225,green),(.001,blue)]:
    bx.fill_between(t,np.maximum(0,np.sqrt(t)-np.sqrt(k))**2,
                    (np.sqrt(t)+np.sqrt(k))**2,alpha=.18,color=c,label=f"leak at most {k:g}")
bx.plot(t,t,color=gray,lw=1)
bx.scatter([0],[l],color=orange,label="reset Q",clip_on=False)
bx.set(xlabel="Q arm outside P",ylabel="other arm outside P",xlim=(0,.22),ylim=(0,.25))
bx.legend(loc='lower right',fontsize=8)
finish(fig,'twoexits')
