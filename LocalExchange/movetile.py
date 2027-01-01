"""Translate a small commutator over a rectangle. Keep phases in every comparison."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,eigvalsh
from scipy.integrate import quad
from scipy.stats import binom
from scipy.special import rel_entr
name='movetile'
pi=np.pi
rng=np.random.default_rng(72019)
def arc(q,k):
    return np.sin(min(pi/2,k*np.arcsin(np.sqrt(max(0,min(q,1))))))**2
def bump(x):
    return np.exp(-1/(x*(1-x))) if 0<x<1 else 0.
norm=quad(bump,0,1,epsabs=1.e-14)[0]
def edge(k,m):
    return quad(bump,k/(2*m),(k+1)/(2*m),epsabs=1.e-15)[0]/norm
def wave(n,m,ring):
    x=(np.arange(n)+.5)/n if ring else (np.arange(3*n)+.5)/n-1
    f=np.sqrt(np.array([bump(u) for u in x]))*np.exp(8j*pi*x)
    f=f/np.linalg.norm(f)
    def U(v,i):
        return np.roll(v,-i*(n//(2*m)))
    def W(v,j):
        return v*np.exp(-1j*j*pi*x/m)
    def loop(v,a):
        return U(W(U(W(v,-a),-a),a),a)
    phase=-pi/(2*m*m)
    def p(v,a):
        return np.linalg.norm(loop(v,a)-np.exp(1j*phase*a*a)*v)**2/4
    values=np.array([[p(W(U(f,-i),-j),1) for j in range(m)] for i in range(m)])
    return p(f,m),values
rows=[]
tiles=[]
for n in [256,1024,4096]:
    for m in [2,4,8,16]:
        z=np.array([edge(i,m) for i in range(m)])*np.sin(pi/(2*m))**2
        g,v=wave(n,m,True)
        gl,vl=wave(n,m,False)
        err=max(np.max(abs(v-z[:,None])),abs(g-.5),gl,vl.max())
        if n==4096:
            assert err<1.e-6
        upper=arc(v.mean(),m*m)
        wrong=arc(v[0,0],m*m)
        assert g<=upper+1.e-12 and wrong<.5
        rows.append(dict(n=n,m=m,small=v[0,0],moved=v.mean(),expected=z.mean(),
            big=g,ceiling=upper,wrong=wrong,line=gl,error=err))
        if n==4096:
            for i in range(m):
                tiles.append(dict(m=m,i=i,edge=edge(i,m),quad=z[i],array=v[i].mean()))
        if n==4096 and m==4:
            primary=v,vl
save(name+'-data',rows)
save(name+'-tiles',tiles)
def dagger(U):
    return U.conj().T
def ad(U,H):
    return U@H@dagger(U)
def comm(U,W):
    return ad(U,W)@dagger(W)
def power(U,j):
    return np.linalg.matrix_power(U,j)
def entropy(r):
    p=np.linalg.eigvalsh(r)
    return -np.dot(p,np.log(p))
def kl(x,p):
    return rel_entr(x,p)+rel_entr(1-x,1-p)
def matrix(d,m,n,scale):
    def drive():
        a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        return expm(.5j*(a+dagger(a))*scale/np.sqrt(d))
    U,W=drive(),drive()
    E=np.linspace(0,4,d)
    r=np.diag(np.exp(-E))
    r=r/np.trace(r)
    Q=comm(U,W)
    big=comm(power(U,m),power(W,n))
    z=np.exp(-.15j*scale**2)
    def dark(q,y,state):
        a=q-y*np.eye(d)
        return np.trace(ad(a,state)).real/4
    product=np.eye(d)
    wrong=np.eye(d)
    mix=np.zeros((d,d),complex)
    work=[]
    for i in reversed(range(m)):
        for j in range(n):
            a,b=power(U,i),power(W,j)
            V=a@b
            product=product@ad(V,Q)
            wrong=wrong@ad(b@a,Q)
            state=ad(dagger(V),r)
            mix+=state/(m*n)
            work.append(np.dot(E,np.diag(state-r).real))
    p=dark(Q,z,r)
    q=dark(Q,z,mix)
    g=dark(big,z**(m*n),r)
    C=eigvalsh(mix,r)[-1]
    D=np.dot(E,np.diag(mix-r).real)+entropy(r)-entropy(mix)
    err=np.linalg.norm(product-big)
    assert err<1.e-10 and g<=arc(q,m*n)+1.e-11
    assert q<=C*p+1.e-11 and kl(q,p)<=D+1.e-11 and D<=np.mean(work)+1.e-11
    return dict(dim=d,m=m,n=n,drive=scale,product_error=err,wrong_order=np.linalg.norm(wrong-big),
       base=p,average=q,large=g,upper=arc(q,m*n),ratio=C,binary=kl(q,p),relative=D,
       mean_work=np.mean(work))
checks=[matrix(d,m,n,s) for d in [3,7] for m,n in [(2,2),(4,4),(3,5),(5,2)] for s in [.08,.3,.9]]
assert max(r['wrong_order'] for r in checks)>.1
save(name+'-order',checks)
# A clock and shift pair has a scalar commutator, so changing the
# reference by theta/k per tile reaches the angular ceiling.
d=7
U=np.roll(np.eye(d),-1,axis=0)
W=np.diag(np.exp(-2j*pi*np.arange(d)/d))
phase=np.exp(-2j*pi/d)
sharp=[]
for m,n in [(2,2),(4,4),(3,5)]:
    K=m*n
    for theta in [.05,.5,1.,pi/2,pi,1.6*pi]:
        ref=phase*np.exp(1j*theta/K)
        q=np.linalg.norm(comm(U,W)-ref*np.eye(d))**2/(4*d)
        g=np.linalg.norm(comm(power(U,m),power(W,n))-ref**K*np.eye(d))**2/(4*d)
        ceiling=arc(q,K)
        assert g<=ceiling+1.e-11 and (theta>pi or abs(g-ceiling)<1.e-11)
        sharp.append(dict(m=m,n=n,theta=theta,small=q,big=g,ceiling=ceiling,linear=K*q))
save(name+'-sharp',sharp)
trials=[]
a=.001
bias=.0001
for n in [500,50000]:
    for case,v in zip(['circle','line'],primary):
        prob=v.mean() if case=='circle' else 0.
        per=rng.choice(v.flatten(),n)
        y=(rng.random(n)<per).mean()
        se=np.sqrt(prob*(1-prob)/n)
        assert abs(y-prob)<5*se+2/n
        threshold=int(np.ceil(.0004*n))
        false=binom.sf(threshold-1,n,bias)
        miss_log10=binom.logcdf(threshold-1,n,.125*np.sin(pi/8)**2-bias)/np.log(10)
        if not np.isfinite(miss_log10):
            from scipy.special import logsumexp
            miss_log10=logsumexp(binom.logpmf(np.arange(threshold),n,.125*np.sin(pi/8)**2-bias))/np.log(10)
        up=-np.expm1(np.log(a)/n)+bias
        if n==50000:
            assert false<a and miss_log10<-3 and arc(up,16)<.1
        trials.append(dict(n=n,case=case,prob=prob,obs=y,se=se,threshold=threshold,
              false=false,log10miss=miss_log10,zero_upper=up,large_if_zero=arc(up,16)))
save(name+'-trials',trials)
cost=[]
for k in [1,4,16,64,256]:
    critical=np.sin(np.arcsin(np.sqrt(.10))/k)**2
    for b in (0.,bias):
        shots=int(np.floor(np.log(a)/np.log1p(b-critical)))+1 if critical>b else 'impossible'
        cost.append(dict(tiles=k,critical=critical,bias=b,zero_launches=shots))
save(name+'-cost',cost)
fig,(ax,bx)=figure(name,'Which little loops test the large rectangle?',(10.8,4.7))
ax.bar(range(4),primary[0].mean(axis=1),color=[orange,blue,blue,blue])
ax.axhline(primary[0].mean(),color=green,ls='--',label='Random offset average')
ax.set(title='The starting position matters',xticks=range(4),xlabel='Translation index, four by four grid',
       ylabel='Dark probability per tile')
ax.legend(loc='upper left',fontsize=8)
for k,col in [(4,green),(16,blue),(64,orange)]:
    q=np.geomspace(1.e-6,.15,201)
    bx.semilogx(q,[arc(x,k) for x in q],color=col,label=f'{k} tiles')
bx.scatter([primary[0][0,0]],[.5],c=gray,zorder=4,marker='x',label='First tile alone (invalid)')
bx.scatter([primary[0].mean()],[.5],c=blue,zorder=4,label='Measured average (16)')
bx.set(ylabel='Large dark probability bound',xlabel='Average small dark probability',
    title='Sharp upper bound with random offsets')
bx.legend(fontsize=7.6,ncol=3,loc='upper center',bbox_to_anchor=(.51,-.24))
finish(fig,name)
