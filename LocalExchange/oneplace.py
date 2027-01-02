"""One station, nested port sets and phase twins. Independent number-sector checks."""
from common import np,figure,finish,save,green,blue,orange,gray
from scipy.stats import nbinom
from itertools import product
name='oneplace'
eta=.6
def coeff(mu):
    if not mu:return 1.
    k=int(np.floor(mu));p=1/(1+mu)
    return p*(nbinom.sf(k-1,2,p)-nbinom.sf(k,1,p))
def geom(n,mu):
    if not n:return np.array([0]),np.ones(1)
    p=1/(1+mu)
    k=np.arange(2+int(nbinom.ppf(1-1e-14,n+1,p)))
    return k,nbinom.pmf(k,n,p)
def uniform(n,k,mu):
    if not k:return 0.
    if not mu:return eta*(k-1)/n
    x,p=geom(1,mu);y,q=geom(k-1,mu)
    return eta*(p@abs((k-1)*x[:,None]-y)@q)/(2*n*mu*(1+mu))
def tv(A):return abs(np.linalg.eigvalsh(A)).sum()/2
def direct(u,v,modes,mu):
    n=len(u);k=len(modes)
    # Explicit partial trace on the full binary Fock embedding.
    def reduced(w):
        pulse=np.zeros(2**n,complex)
        pulse[1<<np.arange(n)]=w
        order=list(modes)+[i for i in range(n) if i not in modes]
        R=pulse.reshape((2,)*n).transpose([n-1-i for i in order]).reshape(2**k,-1)
        G=R@R.conj().T
        sel=2**np.arange(k-1,-1,-1)
        return G[np.ix_(sel,sel)],G[0,0].real
    a,x=reduced(u);b,y=reduced(v)
    assert abs(x-y)<1e-10
    cutoff=int(nbinom.ppf(1-2e-12,k+1,1/(1+mu)))+1
    # Direct sum of full returned operators on each total photon sector.
    D=[a,a-b]
    if np.allclose(abs(u),1/np.sqrt(n)):D.append(a-np.eye(k)/n)
    t=np.zeros(len(D))
    for m in range(cutoff+1):
        basis=[l for l in product(range(m+1),repeat=k) if sum(l)==m]
        idx={l:i for i,l in enumerate(basis)}
        mats=np.array([-mu*np.trace(d)*np.eye(len(basis),dtype=complex) for d in D])
        for col,l in enumerate(basis):
            for j,val in enumerate(l):
                if not val:continue
                for i in range(k):
                    nxt=list(l);nxt[j]-=1;nxt[i]+=1
                    factor=np.sqrt(val*nxt[i])
                    mats[:,idx[tuple(nxt)],col]+=factor*np.array([d[i,j] for d in D])
        weight=(mu/(1+mu))**m/(1+mu)**k
        t+=np.array([tv(H) for H in mats])*weight*eta/(mu*(1+mu))
    f=1-x
    cross=np.vdot(u[modes],v[modes])
    target=[eta*f*coeff(mu),eta*np.sqrt(max(0,f*f-abs(cross)**2))/(1+2*mu)]
    if len(D)==3:target.append(uniform(n,k,mu))
    err=max(abs(t-target))
    assert err<1e-8, (t,target)
    return dict(n=n,seen=k,mu=mu,weight=f,blank=t[0],phase=t[1],mixed=t[-1] if len(D)==3 else '',
                cut=cutoff,tail=2*nbinom.sf(cutoff-1,k+1,1/(1+mu)),err=err)
checks=[]
for mu in (.25,1.3):
    a=np.ones(4)/2
    b=a*np.array([1,1,-1,-1])
    for modes in [[0],[0,1],[0,3]]+([[0,2,3]] if mu==.25 else []):
        checks.append(direct(a,b,modes,mu))
    a=np.sqrt([.1,.2,.3,.4])*np.exp(1j*np.arange(4))
    b=a*np.exp(1j*np.array([.2,1.3,.75,1.6]))
    checks.append(direct(a,b,[0,3] if mu==1.3 else [0,1,3],mu))
save(name+'-checks',checks)
rows=[];bad=[]
for mu in (0.,.25,1.3):
    for k in range(17):
        n=16;f=k/n
        a=min(8,k)/n;b=max(0,k-8)/n
        phase=2*eta*np.sqrt(a*b)/(1+2*mu)
        rows.append(dict(k=k,mu=mu,weight=f,blank=eta*f*coeff(mu),mixed=uniform(n,k,mu),phase=phase))
        if mu==0:
            # Discarding shots with no arrived photon changes both denominators.
            bad.append(dict(k=k,early_signal_probability=eta*f,phase_full=phase,
                            phase_given_arrival=(phase/(eta*f) if k else '')))
save(name+'-data',rows);save(name+'-selection',bad)
fig,(a,b)=figure(name,'One station can only use the ports that have reached it',(11,4.15))
rr=[r for r in rows if r['mu']==.25]
for key,l,col in [('blank','Blank',green),('mixed','Random site',blue),('phase','Late phase flip',orange)]:
    a.plot(range(17),[r[key] for r in rr],'o-',color=col,ms=4,label=l)
a.set(title='Thermal mean 0.25 per port',ylabel='Best alarm contrast against each alternative')
b.plot(range(17),[r['phase_full'] for r in bad],'o-',color=blue,label='All launches',ms=4)
b.plot(range(1,17),[r['phase_given_arrival'] for r in bad[1:]],'s--',color=orange,label='Only arrived photons',ms=4)
b.set(title='Vacuum background and a late phase flip',ylabel='Apparent contrast')
for ax in (a,b):
    ax.set(xticks=[0,4,8,12,16],xlabel='Number of input ports available by the deadline')
    ax.legend(fontsize=8)
finish(fig,name)
print(max(t['err'] for t in checks))
