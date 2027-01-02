"""A full Jones vector. Check representation bounds and the role of additional modes."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import beta,binom
from math import comb
name='keepthephase'
rho=np.sqrt(5)/3
kappa=np.sqrt((1+3*rho)/4)
theta=np.arccos(-.6)
def generators(d):
    j=(d-1)/2
    m=j-np.arange(d)
    z=np.diag(m)
    h=np.diag(np.sqrt(j*(j+1)-m[1:]*(m[1:]+1)),1)
    return (h+h.T)/2,(h-h.T)/(2j),z
def lifts(d):
    return np.array([expm(-1j*theta*s*H) for s in [1,-1] for H in generators(d)])
def tensor(M,n):
    # Compress the ordinary tensor action in the orthonormal, equal-weight basis at each Hamming weight.
    q=np.eye(1)
    for i in range(n):q=np.kron(q,M)
    V=np.zeros((2**n,n+1))
    for j in range(2**n):
        wt=j.bit_count()
        V[j,wt]=1/np.sqrt(comb(n,wt))
    return V.T@q@V
def upper(d):
    coeff={2:1/15,3:37/75}.get(d,rho)
    return np.sqrt((1+(d-1)*coeff)/d)
def floor(a=.475,k=2):
    return max(0.,a*a-kappa**k*a*(1-a))
def band(lo,hi,n):
    u=beta.ppf(.01/3,np.maximum(1,lo),n-lo+1)
    a,b=np.maximum(0,np.minimum(.50,np.where(lo==0,0,u)-.001))
    c=min(1.,beta.isf(.01/3,hi+1,n-hi)+.001) if hi<n else 1.
    return dict(Alo=a,Blo=b,upper=c,lower=max(0.,a*b-kappa**2/4-.005))
def run():
    rng=np.random.default_rng(8621)
    tests=[];rows=[];gates=[];trials=[]
    common=np.full(6,.74)
    phi=rng.uniform(-np.pi,np.pi,6)
    J=lifts(2)
    for d in list(range(2,21))+[25]:
        D=lifts(d)
        if d<=7:
            for U,S in zip(J,D):
                assert np.max(abs(tensor(U,d-1)-S))<1.e-9
        limit=upper(d)
        assert limit<=kappa+1.e-9
        for protocol,ps in [('common',common),('random',phi),('sign',np.pi*rng.integers(2,size=6))]:
            vals=[]
            for q in range(1-d,d,2):
                M=np.einsum('ijk,i->jk',D,np.exp(1j*q*ps))/6
                vals.append(np.linalg.norm(M,2))
            assert max(vals)<=limit+1.e-9
            # Check the scalar-insensitive product on random pairs.
            a=rng.normal(size=(2,d))+1j*rng.normal(size=(2,d))
            v,w=a/np.linalg.norm(a,axis=1)[:,None]
            scalar=np.einsum('k,ikj,j->i',w.conj(),D,v)
            second=(abs(scalar)**2).mean()
            assert second<=limit**2+1.e-9
            tests.append(dict(d=d,model=protocol,maxnorm=max(vals),rms=np.sqrt(second),bound=limit))
    save(name+'-data',tests)
    for t in [1,2,3,6]:
        for a in [.475,.4,.5]:
            rows.append(dict(steps=t,A=a,B=a,full=kappa**t,full_floor=floor(a,t),
                      phase_removed_floor=max(0.,a*a-rho**t*a*(1-a))))
    save(name+'-bounds',rows)
    n=250000
    X=rng.normal(size=(n,2))+1j*rng.normal(size=(n,2))
    X/=np.linalg.norm(X,axis=1)[:,None]
    def step(X):
        which=rng.integers(6,size=n)
        return np.einsum('ijk,ik->ij',J[which],X)*np.exp(1j*phi[which,None])
    Y=step(X);Z=step(Y)
    for tag,Q,steps in [('once',Y,1),('twice',Z,2)]:
        for m in [1,2,73,1049]:
            x=(np.angle(X[:,0])*m/(2*np.pi))%1
            y=(np.angle(Q[:,0])*m/(2*np.pi))%1
            a=x<.475;b=y>.525
            c=np.mean(a&b)
            assert c>floor(.475,steps)-np.sqrt(np.log(16/.01)/(2*n))
            gates.append(dict(case=tag,frequency=m,N=n,A=a.mean(),B=b.mean(),both=c))
    # A second mode that undergoes exactly the same action preserves a private relative phase.
    v=rng.random(n)
    companion=Z*np.exp(2j*np.pi*v[:,None])
    y=(np.angle((Z.conj()*companion).sum(1))/(2*np.pi))%1
    assert np.max(abs(v-y))<1.e-9
    assert not np.any((v<.475)&(y>.525))
    gates.append(dict(case='second mode',frequency=1,N=n,A=np.mean(v<.475),B=np.mean(y>.525),both=0))
    save(name+'-gates',gates)
    n=60000
    a=1-.9999*(.999*.525+.001*.525**2)
    c=2*a-1+.9999**2*(.999*.05+.001*.05**2)
    h=rng.multinomial(n,[1-2*a+c,a-c,a-c,c])
    for s in [1000,5000,10000,20000,40000,n,100000]:
        x=binom.ppf(.01/3,s,a-.001);y=binom.ppf(1-.01/3,s,c+.001)
        trials.append(dict(kind='forecast',n=s,cells='',**band(np.array([x,x]),y,s)))
    trials.append(dict(kind='observed',n=n,cells=' '.join(map(str,h)),**band(h[1:3]+h[3],h[3],n)))
    save(name+'-trials',trials)
    fig,(l,r)=figure(name,'Including the optical phase changes the guarantee',(10.4,4.1))
    for typ,col,mark in [('common',green,'o'),('random',blue,'x'),('sign',gray,'+')]:
        s=[v for v in tests if v['model']==typ]
        l.scatter([v['d'] for v in s],[v['maxnorm'] for v in s],color=col,marker=mark,label=typ)
    l.plot(range(2,26),[upper(d) for d in range(2,26)],color=orange,label='Proved bound')
    l.set(title='Tests on the full wave',xlabel='Representation dimension',ylabel='Largest retained fraction',ylim=(0,1.04))
    l.legend(fontsize=8,ncol=2,loc='lower right')
    it=np.arange(1,11)
    for k,col,title in [(rho,green,'Polarization only'),(kappa,blue,'Full Jones vector')]:
        r.plot(it,.475**2-k**it*.475*.525,'o-',color=col,label=title)
    r.axhline(0,color=orange,ls='--',label='Extra mode can hide all')
    r.set(title='Balanced split at 95% efficiency',xlabel='Fresh private choices',ylabel='Double probability floor',ylim=(-.01,.26))
    r.legend(fontsize=9)
    finish(fig,name)
if __name__=='__main__':run()
