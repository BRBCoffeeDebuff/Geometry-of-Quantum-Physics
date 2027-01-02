"""66O. The forbidden right-right quadrant changes the blank probability."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import factorial
from fractions import Fraction as F
from scipy.sparse import diags,eye,kron
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(66015)


def steps(j):
    # Integers denote chain sites. The two side sites are letters.
    # The operator is scaled by 250 after subtracting the carrier.
    if j in ('u','v'):
        return [(0,25),(j,111 if j=='u' else 311)]
    return [(j-1,-250),(j+1,-250)]+([('u',25),('v',25)] if j==0 else [])


def positive(j):
    return isinstance(j,int) and j>0


def exact(n,D=44):
    layer={(0,)*n:1}
    real,imag={},{}
    # Taylor terms to a common denominator for exp(-i 3 H / 2).
    den=500**D*factorial(D)
    for k in range(D+1):
        store=real if k%2==0 else imag
        c=(-1)**((k+1)//2)*3**k*500**(D-k)*(factorial(D)//factorial(k))
        new={}
        for key,a in layer.items():
            if not any(map(positive,key)):
                store[key]=store.get(key,0)+c*a
            if k==D:
                continue
            for i in range(n):
                for j,h in steps(key[i]):
                    target=key[:i]+(j,)+key[i+1:]
                    if sum(map(positive,target))<2:
                        new[target]=new.get(target,0)+a*h
        layer=new
    prob=F(sum(a*a for s in [real,imag] for a in s.values()),den*den)
    err=F(33*n,10)**(D+1)/factorial(D+1)
    return prob,err*(2+err)


def propagate(L,end,count,remote=False,block=True):
    D=2*L+3
    v=np.r_[-np.ones(2*L),0.,0.]
    H=diags([v,v],[-1,1],shape=(D,D)).tolil()
    for i,e in [(-2,.444),(-1,1.244)]:
        H[i,i]=e
        H[L,i]=H[i,L]=.1
    H=H.tocsr()
    right=np.zeros(D,bool)
    right[L+1:-2]=True
    f=np.zeros(D,complex)
    if remote:
        f[L-7:L-3]=np.array([1,1j,-1,-1j])/2
    else:
        f[L]=1
    def evolve(A,q):
        return expm_multiply(-1j*A,q,start=0,stop=end,num=count)
    single=evolve(H,f)
    A=kron(H,eye(D))+kron(eye(D),H)
    mask=~np.kron(right,right) if block else np.ones(D*D,bool)
    B=A.tocsr()[mask,:][:,mask]
    pairs=evolve(B,np.kron(f,f)[mask])
    assert max(abs(np.sum(abs(pairs)**2,axis=1)-1))<1.e-9
    b=np.sum(abs(single[:,~right])**2,axis=1)
    two=np.sum(abs(pairs[:,np.kron(~right,~right)[mask]])**2,axis=1)
    if not block:
        assert max(abs(two-b*b))<1.e-9
    return b,two


one,e1=exact(1)
pair,e2=exact(2)
assert e1+e2<F(1,10**10)
rows=[]
for D in (18,24,32,38,44):
    p,ep=exact(2,D)
    rows.append(dict(degree=D,blank=float(p),error_budget=float(ep),vs_44=float(p-pair)))
save('blockedpair-steps',rows)
checks=[]
for L in (2,4,8,16,32,48):
    b,two=propagate(L,1.5,2)
    checks.append(dict(radius=L,two=two[-1],single=b[-1],pair_error=abs(two[-1]-float(pair)),
                       single_error=abs(b[-1]-float(one))))
assert max(checks[-1]['single_error'],checks[-1]['pair_error'])<1.e-9
save('blockedpair-check',checks)
propagate(12,4,9,block=False)
series=[]
fig,(a,b)=figure('blockedpair','A store that blocks a second crossing can even change the chance of a blank')
for label,ax,remote in [('at link',a,False),('incoming packet',b,True)]:
    q,actual=propagate(48,6.,61,remote)
    times=np.arange(61)/10
    for s,y,z in zip(times,q,actual):
        series.append(dict(input=label,s=s,one=y,pair=z,reset=y*y,difference=z-y*y))
    ax.plot(times,actual,c=blue,label='Simultaneous pair')
    ax.plot(times,q*q,ls='--',c=orange,label='Two resets')
    if not remote:
        ax.axvline(1.5,color=gray,lw=.8)
    ax.set(xlabel='Hopping time',ylabel='Blank probability',title=label.capitalize(),ylim=(0,1.06))
    ax.legend(fontsize=8)
finish(fig,'blockedpair')
save('blockedpair-data',series)
short=[]
for s in [.1,.05,.025,.0125]:
    q,z=propagate(6,s,2)
    short.append(dict(s=s,coefficient=(z[-1]-q[-1]**2)/s**4))
save('blockedpair-short',short)
trials=[]
for name,target in [('two photons',pair),('two reset launches',one**2)]:
    y=rng.binomial(100000,float(target))
    trials.append(dict(case=name,exact_to_rounding=float(target),blank=y,other=100000-y,
                       mean=y/100000))
save('blockedpair-trials',trials)
