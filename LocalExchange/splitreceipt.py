"""Separate coincidence counting from absorption inferred on sole flashes."""
from itertools import product
from scipy.stats import binom
from common import np,save,figure,finish,blue,green,orange,gray
name='splitreceipt'
rng=np.random.default_rng(73019)
eps=1e-9
sector,checks,angles,records,power=[],[],[],[],[]
def state(z):
    return np.outer(z,z.conj())
def random(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)
def unit(n):
    return np.linalg.qr(random((n,n)))[0]
def tensor(f):
    M=np.ones((1,1))
    for E in f:
        M=np.kron(M,E)
    return M

def occupancy(n,p,eta):
    # Direct update of a fired mask and the unconditional absorbed mass on each mask.
    m=len(p)
    masks=np.arange(1<<m)
    P=np.zeros(1<<m)
    K=P.copy()
    P[0]=1.
    for _ in range(n):
        P1=P*(1-eta)
        K1=K*(1-eta)
        for j,w in enumerate(p):
            np.add.at(P1,masks|(1<<j),eta*w*P)
            np.add.at(K1,masks|(1<<j),eta*w*(K+P))
        P,K=P1,K1
    S=P[1<<np.arange(m)].sum()
    return P[0],S,1-P[0]-S,K[1<<np.arange(m)].sum()-S

def formula(n,p,eta):
    k=np.arange(1,n+1)
    q=binom.pmf(k,n,eta)
    one=(np.array(p)[:,None]**k).sum(0)
    return np.array([(1-eta)**n,q@one,q@(1-one),q@((k-1)*one)])

for p in (np.ones(2)/2,np.ones(3)/3,np.ones(4)/4,np.ones(8)/8,np.array([.9,.1]),
          np.array([.99,.01]),np.array([.6,.3,.1])):
    for eta in [1.,.8,.22]:
        for n in [0,1,2,3,4,8,16,32,64,128]:
            vec=np.array(occupancy(n,p,eta))
            err=max(abs(vec-formula(n,p,eta)))
            R,S,C,X=vec
            coeff=max(p)/(1-max(p))
            assert err<eps and X<=coeff*C+eps
            sector.append(dict(m=len(p),largest=max(p),eta=eta,n=n,miss=R,sole=S,multiple=C,
                               excess=X,ratio=X/C if C>eps else 0.,bound=coeff,error=err))
# A general passive device. Enumerate the path outputs after the full
# isometry including the unobserved modes. Compare to the normalized effects.
for label in ('balanced','random','weak','trine'):
    for repeat in range(8):
        if label in ('balanced','weak'):
            rot=unit(2)
            T=np.diag([.7,.4 if label=='balanced' else .003])@rot
            blocks=[unit(2)@T/2 for _ in range(4)]
            K=np.vstack(blocks)
            e,U=np.linalg.eigh(np.eye(2)-K.conj().T@K)
            loss=np.diag(np.sqrt(e))@U.conj().T
        elif label=='random':
            V=unit(8)[:,:2]
            blocks=[V[2*j:2*j+2] for j in range(3)]
            loss=V[6:]
        else:
            blocks=[np.array([[1.,np.exp(2j*np.pi*j/3)]])/np.sqrt(3.) for j in range(3)]
            loss=np.zeros((1,2))
        J=[B.conj().T@B for B in blocks]
        Q=sum(J)
        e,U=np.linalg.eigh(Q)
        D=(U/np.sqrt(e))@U.conj().T
        E=[D@A@D for A in J]
        g=max(np.linalg.eigvalsh(A)[-1] for A in E)
        assert np.linalg.norm(sum(E)-np.eye(2))<eps
        comm=max(np.linalg.norm(A@B-B@A) for A in E for B in E)
        for n in [2,3,4]:
            S=np.array([a.bit_count() for a in range(1<<n)])
            B=np.eye(n+1)[S]
            B/=np.linalg.norm(B,axis=0)
            psi=B@random(n+1)
            psi/=np.linalg.norm(psi)
            # Direct tensor map to orthogonal output ports, last port uncounted.
            v=tensor([np.vstack(blocks+[loss])]*n)@psi
            det=np.repeat(np.arange(len(blocks)+1),[len(a) for a in blocks+[loss]])
            masks=np.array([0])
            cnt=np.array([0])
            for _ in range(n):
                masks=(masks[:,None]|np.where(det==len(blocks),0,1<<det)).ravel()
                cnt=(cnt[:,None]+(det<len(blocks))).ravel()
            sole=(masks>0)&((masks&(masks-1))==0)
            C=np.sum(abs(v[(masks>0)&~sole])**2)
            X=abs(v[sole])**2@(cnt[sole]-1)
            # Compare on every nonempty surviving sector.
            err=0.
            for k in range(1,n+1):
                from math import comb
                A=sum(tensor([a]*k) for a in E)
                top=np.linalg.eigvalsh(A)[-1]
                assert top<=g**(k-1)+eps
                W=(U*np.sqrt(e))@U.conj().T
                test=tensor([W]*k+[loss]*(n-k))@psi
                test=test.reshape(2**k,-1)
                mass=comb(n,k)*np.vdot(test,A@test).real
                err=max(err,abs(mass-np.sum(abs(v[sole&(cnt==k)])**2)))
            assert err<eps and X<=g*C/(1-g)+eps
            checks.append(dict(case=label,n=n,g=g,commutator=comm,excess=X,coincidence=C,
                              ratio=X/C if C>1e-14 else 0.,ceiling=g/(1-g),error=err))
# Sharp uniform geometry and an approach to the blind direction.
for p in (.5,.9,.99,.999,.9999):
    for n in range(2,121):
        s=p**n+(1-p)**n
        angles.append(dict(p=p,n=n,angle=np.arccos(np.sqrt(p)),ratio=(n-1)*s/(1-s),
                          two=(p*p+(1-p)**2)/(2*p*(1-p)),limit=p/(1-p)))

m=4
g=.26
B=g/(1-g)
eta=.8
def radius(n,alpha=.001):
    return np.sqrt(np.log(1/alpha)/(2*n))
def trial(n,case):
    live=np.array([1.,0.,0.,0.]) if case=='bypass' else np.ones(4)/4
    if case=='coherent':
        incident=rng.poisson(1.,n)
        off=np.exp(-eta/4)
        R=off**4
        S=4*(1-off)*off**3
        H=S-eta*R
        C=1-R-S
    else:
        incident=rng.choice([0,1,2],size=n,p=[.28,.70,.02])
        R,S,C,X=sum(w*formula(j,live,eta) for j,w in enumerate([.28,.70,.02]))
        H=X
    bins=np.zeros((n,4),int)
    for j in range(max(incident)):
        idx=np.flatnonzero(incident>j)
        lamp=rng.choice(4,size=len(idx),p=live)
        absorb=rng.random(len(idx))<eta
        bins[idx[absorb],lamp[absorb]]+=1
    cnt=(bins>0).sum(1)
    k=bins.sum(1)
    h=(cnt==1)&(k>=2)
    a,b,c,f=np.mean(cnt==0),np.mean(cnt==1),np.mean(cnt>1),np.mean(h)
    for x,y in zip([a,b,c,f],[R,S,C,H]):
        assert abs(x-y)<5*np.sqrt(y*(1-y)/n)+.0001
    r=radius(n,.0005)+.0005
    ceiling=1+B*(c+r)/(b-r)
    observed=k[cnt==1].mean()
    margin=(1+B)*radius(n)+.0005
    records.append(dict(case=case,n=n,none=a,sole=b,multiple=c,flag=f,mean_seen=observed,
                   cap_from_lamps=ceiling,score=f-B*c,expected=H-B*C,
                   threshold=margin,reject=int(f-B*c>margin)))
for n in [5000,300000]:
    for t in ('balanced','coherent','bypass'):
        trial(n,t)
for n in [5000,20000,50000,75000,100000,150000,300000]:
    q=(1+B)*radius(n)+.0005
    power.append(dict(n=n,threshold=q,alternative=.02*eta**2,min_power=.999 if .02*eta**2>2*q else 0.))
for key,rows in zip(('data','checks','angles','trials','power'),(sector,checks,angles,records,power)):
    save(name+'-'+key,rows)
fig,(ax,bx)=figure(name,'How much can one lit counter be hiding?',(10.6,4.1))
for p,c in [(.5,green),(.9,blue),(.99,orange)]:
    y=[r['ratio'] for r in angles if r['p']==p]
    ax.semilogy(range(2,32),y[:30],lw=2.2,color=c,label=f'{p:.0%} / {1-p:.0%}')
ax.set(xlabel='Total number absorbed',ylabel='Excess per coincidence',ylim=(.02,120))
ax.legend(fontsize=9,ncols=2)
for i,r in enumerate(records[-3:]):
    bx.scatter(i-.05,r['mean_seen'],color=blue,s=48,label='Simulated absorption' if i==0 else '')
    bx.scatter(i+.05,r['cap_from_lamps'],color=orange,marker='_',s=220,label='Lamp upper limit' if i==0 else '')
bx.set_xticks(range(3),['Four equal paths','Coherent','Extra input'])
bx.set(ylabel='Mean absorbed on sole flashes',ylim=(.986,1.172))
bx.legend(ncols=2,fontsize=8.5,loc='upper center')
finish(fig,name)
