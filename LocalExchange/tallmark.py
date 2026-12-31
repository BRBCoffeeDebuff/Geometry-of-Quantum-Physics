"""66N. Explicit bosonic Fock space and material store, checked in finite volume."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre
from scipy.linalg import eigh
from scipy.stats import binom,poisson
from itertools import combinations_with_replacement
rng=np.random.default_rng(66014)
gap=2.25
energies=np.array([.5,.5,.5,.5,.611,.811])
right=np.array([0,0,1,1,0,0])
edges=[(0,1,-.25),(1,2,-.25),(2,3,-.25),(1,4,.025),(1,5,.025)]
one=np.diag(energies)
for i,j,g in edges:
    one[i,j]=one[j,i]=g
w,V=eigh(one)


def system(n,limit,second=1.):
    # Include every position of the store even if dynamically inaccessible.
    states=[(tuple(np.bincount(a,minlength=6)),b)
            for a in combinations_with_replacement(range(6),n) for b in range(limit+1)]
    index={s:j for j,s in enumerate(states)}
    H=np.zeros((len(states),len(states)))
    for col,(m,b) in enumerate(states):
        counts=np.array(m)
        H[col,col]=counts@(energies+gap*(1-right))+gap*b
        for i,j,g in edges:
            delta=right[j]-right[i]
            if m[i] and b+delta<=limit:
                u=counts.copy()
                u[i]-=1
                u[j]+=1
                row=index[(tuple(u),b+delta)]
                amp=g*np.sqrt(m[i]*(m[j]+1))
                if delta and b==1:
                    amp*=second
                H[row,col]=H[col,row]=amp
    load=np.array([b for m,b in states])
    nr=np.array([np.dot(m,right) for m,b in states])
    init=(((0,n,0,0,0,0)),0)
    z=index[init]
    eig,U=eigh(H)
    times=np.arange(101)/10
    X=U@(U[z,:,None]*np.exp(-2j*np.pi*eig[:,None]*times))
    prob=abs(X)**2
    assert max(abs(prob.sum(axis=0)-1))<1.e-9
    assert abs(prob[load!=nr]).sum()<1.e-9
    assert max(abs(((H@X)*X.conj()).sum(axis=0)-H[z,z]))<1.e-9
    mass=np.stack([prob[load==i].sum(axis=0) for i in range(n+1)])
    Y=V@(V[1,:,None]*np.exp(-2j*np.pi*w[:,None]*times))
    q=abs(Y[2:4])**2
    expected=binom.pmf(np.arange(n+1)[:,None],n,np.minimum(q.sum(axis=0),1.))
    error=abs(mass-expected).max()
    if n==1 or (n<=limit and second==1.):
        assert error<1.e-9
    if n==1:
        for j in range(6):
            idx=index[(tuple(np.eye(6,dtype=int)[j]),right[j])]
            assert max(abs(X[idx]-np.exp(-2j*np.pi*gap*times)*Y[j]))<1.e-9
    return dict(n=n,capacity=limit,second_link=second,max_error=error,
                largest_two=mass[2:].sum(axis=0).max(),empty_at_one=mass[0,10])


checks=[system(n,c,g) for n in (1,2,3) for c,g in [(1,1.),(3,1.),(3,.5)]]
save('tallmark-check',checks)


def single(n,grid=False):
    z,W=roots_legendre(n) if not grid else ((np.arange(n)+.5)*2/n-1,np.full(n,2/n))
    x=.011+np.arange(5)[:,None]/5+.00005*z
    v=np.sqrt(x*(1-x))
    V=.025**2*(1/(x-.611)+1/(x-.811))
    return np.sum(v*v/(v*v+V*V)*(W*np.cos(np.pi*z/2)**2/5))


p=single(64)
assert abs(p-single(192,True))<1.e-9


def read(g):
    q=np.exp(-.02)
    zero=q**2*g(.2)
    quiet=q*g(.6)
    return np.array([zero,quiet-zero,quiet-zero,1-2*quiet+zero])


rows=[]
trials=[]
for name,g in [('one',lambda x:1-p+p*x),('two',lambda x:(1-p+p*x)**2),
               ('coherent',lambda x:np.exp(2*p*(x-1))),('bit ceiling',lambda x:x)]:
    law=read(g)
    pmf={'one':binom.pmf(np.arange(32),1,p),'two':binom.pmf(np.arange(32),2,p),
         'coherent':poisson.pmf(np.arange(32),2*p),'bit ceiling':np.eye(32)[1]}[name]
    brute=np.array([read(lambda x:x**i) for i in range(32)])
    assert abs(pmf@brute-law).max()<1.e-11
    rows.append(dict(case=name,p=p,blank=pmf[0],one=pmf[1],multiple=pmf[2:].sum(),
                     quiet=law[0],only_a=law[1],only_b=law[2],both=law[3]))
    count=rng.multinomial(4000,law)
    trials.append(dict(case=name,quiet=count[0],only_a=count[1],only_b=count[2],both=count[3],
                       frequency=count[3]/4000))
save('tallmark-data',rows)
save('tallmark-trials',trials)
fig,(a,b)=figure('tallmark','Two stores agree on every single photon and diverge on brighter light')
for r,col,x in zip(rows[:3],[green,blue,orange],range(3)):
    a.bar(np.arange(3)+(x-1)*.24,[r['blank'],r['one'],r['multiple']],width=.23,
          color=col,label=['One photon','Two photons','Coherent'][x])
a.set(xticks=[0,1,2],xticklabels=['Blank','One step','More'],ylabel='Probability for a tall store',ylim=(0,.83))
a.legend(ncol=2,fontsize=8)
x=np.linspace(0,1,201)
b.plot(x,read(lambda y:(1-x+x*y)**2)[3],color=blue,label='Two photons')
b.plot(x,read(lambda y:np.exp(2*x*(y-1)))[3],color=orange,label='Coherent, mean two')
b.axhline(rows[-1]['both'],ls='--',c=gray,label='One-step ceiling')
b.axvline(p,ls=':',color=green)
b.set(xlabel='One-photon activation probability',ylabel='Both counters fire',ylim=(0,.46))
b.legend(fontsize=8)
finish(fig,'tallmark')
