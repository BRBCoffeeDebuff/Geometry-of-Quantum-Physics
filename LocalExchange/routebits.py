"""Information in a remote record of the middle routes, in bits."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq
from math import log,log1p,exp,sqrt
rng=np.random.default_rng(69003)
tol=1e-9
cap=.0015
def H(p):
    p=np.asarray(p)
    p=p[p>1e-15]
    return -p@np.log2(p)
def S(rho):return H(np.linalg.eigvalsh(rho))
def binent(e):return H([e,1-e])
def maxinfo(m,e):
    Q=m+2
    if not e:return 0.,np.inf
    if e>=(1/3 if m==1 else .5):return float(m),0.
    def stats(beta):
        z=exp(-beta)
        u=(1-z)/(1+z)
        L=C=0
        for k in (m//2+1,(m+1)//2+1):
            L+=k*log1p(z)+log1p(u**k)-log(2)
            C+=k*z/(1+z)*(1-u**(k-1))/(1+u**k)
        return L,C
    b=brentq(lambda x:stats(x)[1]-Q*e,0,40,xtol=1e-13)
    return (stats(b)[0]+b*e*Q)/log(2),b
def parity(k):return k.bit_count()%2
def physical(m):
    N=2**(m+4)
    I=np.eye(N)
    ar=np.arange(N)
    lam=(ar>>2)%(2**m)
    G=[]
    omega=I.copy()
    for j in range(m+2):
        M=I[ar^(5<<j)]*(1-2*((ar>>(j+1))&1))[:,None]
        G.append(M)
        omega=(omega+M@omega)/2
    omega/=4
    C=(I-np.mean(G,axis=0))/2
    return lam,omega,C
def check(m,e):
    top,b=maxinfo(m,e)
    x,pure,C=physical(m)
    d=1<<m
    Hmat=np.array([[(-1)**parity(i&j) for j in range(d)] for i in range(d)])
    # Count sign changes by applying all phase operations to the actual block.
    weights=[]
    for j in range(d):
        h=Hmat[x,j]
        weights.append(np.sum(pure*C*np.outer(h,h))*(m+2))
    p=np.exp(-b*np.array(weights))
    p/=p.sum()
    tag=Hmat*np.sqrt(p)[None,:]
    rho=pure*(tag[x]@tag[x].T)
    E=tag.T@tag/d
    phase=np.sum(C*rho)
    gap=S(rho*(x[:,None]==x[None,:]))-S(rho)
    # Fourier basis read, distinct from the Holevo value.
    channel=(tag@Hmat)**2/d
    read=m-H(channel[0])
    assert abs(S(E)-top)<tol and abs(gap+top-m)<tol
    assert read<=top+tol and abs(phase-e)<tol
    assert np.max(abs(np.diag(rho)-1/len(x)))<tol
    # Lose access to the meter, same state on the pulses.
    assert abs(S(E)-H(p))<tol
    if m==1:
        # If pulses 2 and 4 were given away their X product gives route 3.
        j=np.arange(len(x))
        assert abs(np.sum(pure[j,j^10]*(1-2*x))-1)<tol
    return dict(m=m,e=e,exact=top,tag_entropy=S(E),reading=read,absent=0.,
                entropy_gain=gap,negative=phase,enumeration=H(p),residual=abs(gap+top-m))
data=[]
for m in (1,2,3,4,5,6,8,12,16,24,48,100,400,1000,10000):
    for e in (0.,cap,.01,.07,.20,1/3,.5):
        top,b=maxinfo(m,e)
        rare=m*min(1,e*(3 if m==1 else 2))
        assert rare<=top+tol and top<=(m+2)*binent(e)+tol
        data.append(dict(m=m,e=e,bits=top,per_route=top/m,rare=rare,
                         uncapped_bound=(m+2)*binent(e),limit=binent(e),beta=b if e else ''))
save('routebits-data',data)
save('routebits-checks',[check(m,e) for m in (1,2,3,4,5) for e in (cap,.03,.2)])
rows=[]
for m in [1,2,3,4]:
    x,omega,C=physical(m)
    gaps=[]
    # Purify mixtures with a complex matrix, then condition the outside register.
    for t in [0.,.001,.02,.09,.6,1.]:
        for _ in range(6):
            g=rng.normal(size=(len(x),7))+1j*rng.normal(size=(len(x),7))
            g/=np.linalg.norm(g)
            lam,V=np.linalg.eigh(omega)
            M=np.c_[sqrt(t)*g,sqrt(1-t)*V[:,-4:]/2]
            rho=M@M.conj().T
            e=np.sum(C*rho).real
            h=S(M.conj().T@M)
            for i in np.unique(x):
                W=M[x==i]
                F=W.conj().T@W
                p=F.trace().real
                h-=p*S(F/p)
            gap=maxinfo(m,max(0.,e))[0]-h
            assert gap>=-tol
            gaps.append(gap)
    rows.append(dict(m=m,states=len(gaps),smallest_slack=min(gaps),nonideal=min(gaps[6:])))
save('routebits-random',rows)
rows=[]
for m in [1,4,12]:
    # Sample pure tags in their eigenbasis and score surprisal independently.
    w=np.array([(k^(k<<2)).bit_count() for k in range(2**m)])
    top,b=maxinfo(m,cap)
    p=np.exp(-b*w)
    p/=sum(p)
    for n in [30000,300000]:
        u=rng.choice(len(p),size=n,p=p)
        v=-np.log2(p)
        se=sqrt(p@((v-top)**2)/n)
        assert abs(v[u].mean()-top)<5*se
        rows.append(dict(m=m,draws=n,exact=top,mean=v[u].mean(),se=se))
save('routebits-trials',rows)
fig,(a,b)=figure('routebits','How much can an outside meter contain?',(10.3,3.9))
ee=np.linspace(0,.03,160)
a.plot(100*ee,[maxinfo(4,z)[0] for z in ee],color=blue,label='maximum in meter')
a.plot(100*ee,[6*binent(z) for z in ee],color=gray,ls='--',label='ignore parity')
a.plot(100*ee,8*ee,color=orange,label='rare full copy')
a.scatter([100*cap],[maxinfo(4,cap)[0]],color=green,zorder=4)
a.set(xlabel='negative triples (%)',ylabel='bits about four middle routes',xlim=(0,3),ylim=(0,1.25))
a.legend(fontsize=8,loc='upper left')
for e,c in [(cap,blue),(.01,orange)]:
    r=[u for u in data if u['e']==e and u['m']>=2]
    b.semilogx([u['m'] for u in r],[u['per_route'] for u in r],marker='o',ms=3,color=c,label=f'{100*e:g}% negative')
    b.axhline(binent(e),color=c,ls=':',lw=1.3)
b.set(xlabel='interior route count',ylabel='maximum bits per route',ylim=(0,.095))
b.legend(fontsize=8,loc='center right')
finish(fig,'routebits')
