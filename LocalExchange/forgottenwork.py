"""Lost pulse address and entropy. Entropies in nats, energies in bond units."""
from common import np,figure,finish,save,orange,green,blue
from scipy.linalg import logm,expm
from scipy.special import gammaln,logsumexp
name='forgottenwork'
def bridge(td,a):
    if td<1e-15: return 0.
    L=max(2.,np.log(1/td)/a)
    return 6*L*td+4*np.exp(-a*L)/a
def ent(p):
    return -p@np.log(p)
def trace(a): return np.trace(a).real
def direct(n,dis):
    # Assemble spin operators by Kronecker products.
    def embed(j,h):
        return np.kron(np.eye(2**j),np.kron(h,np.eye(2**(n-j-1))))
    X=[embed(i,[[0.,1.],[1.,0.]]) for i in range(n)]
    Z=[embed(i,np.diag([1.,-1.])) for i in range(n)]
    g=.7+dis*.32*np.cos(1.93*np.arange(n))
    W=[.8*x+.6*z if dis else x for x,z in zip(X,Z)]
    H=-sum(z@Z[i-1]+g[i]*X[i] for i,z in enumerate(Z))
    beta=.45
    a=min(1.,1/(2*beta*(2+abs(g).max())*2))
    rho=expm(-beta*H)
    rho/=trace(rho)
    p,B=np.linalg.eigh(rho)
    P=[w@rho@w.T for w in W]
    for label,v in [('uniform',np.ones(n)),('ramp',np.arange(n)+1.),('known',np.eye(n)[0])]:
        v/=v.sum()
        Q=sum(w*y for w,y in zip(v,P))
        q,A=np.linalg.eigh(Q)
        z=np.log(q[:,None])-np.log(p)
        prob=q[:,None]*(A.T@B)**2
        d=(prob*z).sum()
        moment=(prob*np.exp(a*z)).sum()
        orig=sum(w*((p[:,None]*(B.T@u@B)**2)*
                    (p[:,None]/p)**a).sum() for u,w in zip(W,v))
        td=abs(np.linalg.eigvalsh(Q-rho)).sum()/2
        actual=trace(Q@(logm(Q)-logm(rho)))
        gain=ent(q)-ent(p)
        heat=beta*trace(H@(Q-rho))
        hell=(prob*np.expm1(-z*.5)**2).sum()
        err=max(abs(d-actual),abs(gain+d-heat),hell-2*td,d-bridge(td,a),
                moment-orig,orig-4,abs(prob.sum()-1))
        assert err<1e-8
        yield dict(n=n,disorder=dis,law=label,eff=1/(v@v),tv=td,beta_work=heat,
                   gain=gain,D=d,order_minus_one=a,moment=moment,individual_avg=orig,
                   hell_sq=hell,cap=bridge(td,a),error=err)
rows=[r for n in range(4,8) for dis in (0,1) for r in direct(n,dis)]
save(name+'-checks',rows)
def logbin(n,r):
    k=np.arange(n+1)
    p=gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)+k*np.log(r)+(n-k)*np.log1p(-r)
    return p-logsumexp(p)
def binary(n):
    # Level spacing beta gap = 1. All microstates at a fixed k have the same likelihood.
    k=np.arange(n+1)
    r=1/(1+np.e)
    p=logbin(n,r)
    rev=p[::-1]
    small=np.log((k/n)*np.e+(1-k/n)/np.e)
    large=np.logaddexp(np.log1p(-1/n)+p,rev-np.log(n))-p
    out=dict(n=n,beta_work=1-2*r)
    for tag,z in [('one',small),('allrare',large)]:
        q=np.exp(p+z)
        td=abs(q-np.exp(p)).sum()/2
        d=q@z
        gain=1-2*r-d
        a=.5
        lm=logsumexp(p+(1+a)*z)
        if tag=='one':
            assert d<bridge(td,a)+1e-9 and lm<np.log(4)
        else:
            h=-np.log1p(-1/n)*(1-1/n)+np.log(n)/n
            assert gain<h+1e-8 and td<1/n+1e-9
        assert abs(q.sum()-1)<1e-8 and abs((q-np.exp(p))@k-out['beta_work'])<1e-7
        out.update({tag+'_tv':td,tag+'_D':d,tag+'_gain':gain,tag+'_logmoment':lm})
    return out
data=[binary(2**j) for j in range(1,17)]
save(name+'-data',data)
fig,(a,b)=figure(name,'Equal mean work, different information left behind',(10.8,4.05))
n=[r['n'] for r in data]
for tag,label,col in [('one','One spin per shot',blue),('allrare','All spins, probability 1/n',orange)]:
    a.loglog(n,[r[tag+'_tv'] for r in data],'o-',color=col,label=label,ms=4)
    b.semilogx(n,[r[tag+'_D'] for r in data],'o-',color=col,label=label,ms=4)
for u in (a,b):
    u.set_xlabel('Number of independent spins')
    u.legend(fontsize=8)
a.set(title='Both signals become hard to see',ylabel='Maximum probability difference')
b.set(title='Only one loses its relative entropy',ylabel='Relative entropy to equilibrium (nats)')
finish(fig,name)
print(data[-1]);print(rows[18])
