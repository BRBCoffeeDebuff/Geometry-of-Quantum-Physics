"""Propagate unit fields through two-port analyzers and pay from actual local totals."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from itertools import product
rng=np.random.default_rng(67026)
eps=1e-9
def basis(a,phase):
    c,s,z=np.cos(a),np.sin(a),np.exp(1j*phase)
    return [[c,z*s],[-s,z*c]]
U=np.array([basis(0,0),basis(np.pi/4,0),basis(.43,1.2),basis(.83,2.3),basis(1.11,.8)])
assert abs(U@U.conj().transpose(0,2,1)-np.eye(2)).max()<eps
def edges(m):
    return np.array([(0,1)] if m==2 else [(i,(i+1)%m) for i in range(m)])
def capacity(V,E):
    return 1-abs((V[E[:,0],0,:].conj()*V[E[:,1],0,:]).sum(1))**2

def matrices(V,thin,swap):
    """Labeled transition kernels from actual amplitudes, including discarded pulses."""
    m=len(V)
    E=edges(m)
    size=2**len(E)
    C=capacity(V,E)
    P=np.zeros((m,3,size,size))
    average=np.zeros((2,2),complex)
    dispatch=1/(2*len(E))
    for x in range(size):
        for e,ab in enumerate(E):
            start=np.zeros(2)
            active=(x>>e)&1
            start[active]=C[e]
            for guess in ab:
                pulse=V[guess,active].conj()
                average+=np.outer(pulse,pulse.conj())*dispatch/size
                for s,B in enumerate(V):
                    q=abs(B@pulse)**2
                    if swap:q=q[::-1]
                    assert abs(q.sum()-1)<eps
                    accept=thin if s in ab else 0.
                    P[s,2,x,x]+=dispatch*(1-accept)
                    if accept==0:continue
                    paid=(start+q>=1-eps).astype(int)
                    final=start+q-paid
                    assert sum(paid)==1 and final.min()>-eps
                    new=int(final.argmax())
                    assert abs(final[new]-C[e])<eps and abs(final[1-new])<eps
                    dest=x^((active^new)<<e)
                    P[s,paid.argmax(),x,dest]+=dispatch*accept
    assert abs(average-np.eye(2)/2).max()<eps
    assert abs(P.sum(axis=(1,3))-1).max()<eps
    return P

def run(V,thin,N=150000,length=4):
    """Independent paths. The actual reserves are propagated as real energies."""
    m=len(V)
    E=edges(m)
    C=capacity(V,E)
    store=np.zeros((N,len(E),2))
    i=np.arange(N)
    r=rng.integers(2,size=(N,len(E)))
    store[i[:,None],np.arange(len(E)),r]=C
    history=[]
    for k in range(length):
        e=rng.integers(len(E),size=N)
        initial=store[i,e,:]
        active=initial.argmax(1)
        guess=E[e,rng.integers(2,size=N)]
        pulse=V[guess,active,:].conj()
        actual=rng.integers(m,size=N)
        q=abs(np.einsum("ijk,ik->ij",V[actual],pulse))**2
        go=(rng.random(N)<thin)&(E[e]==actual[:,None]).any(axis=1)
        waste=q*(~go[:,None])
        available=initial+q-waste
        heat=(available>=1-eps).astype(int)
        store[i,e]=available-heat
        assert np.array_equal(heat.sum(1),go.astype(int))
        assert abs((store[i,e]+waste+heat)-(initial+q)).max()<eps
        assert abs(store[i,e].sum(1)-C[e]).max()<eps and store[i,e].min()>-eps
        history.append(np.where(go,heat.argmax(1),2))
    return np.stack(history,axis=1)

def short(P,p,depth):
    m,_,D,_=P.shape
    # All words of settings and letters, including impossible ones.
    state=np.full((1,D),1/D)
    expected=np.ones(1)
    for k in range(depth):
        state=np.einsum('ki,saij->ksaj',state,P).reshape(-1,D)
        expected=(expected[:,None,None]*np.tile(p,(m,1))[None,:,:]).ravel()
    return len(expected),abs(state.sum(1)-expected).max()

rows=[]
trials=[]
N=150000
def add(case,obs,p):
    se=np.sqrt(p*(1-p)/N)
    assert abs(obs.mean()-p)<=eps+5*se
    trials.append(dict(case=case,N=N,count=obs.sum(),observed=obs.mean(),expected=p,se=se))
for name,V,thin in [('unbiased',U[:2],1.),('complex',U[[1,2]],1.),('three',U[:3],1.),
                    ('four',U[:4],1.),('five',U,1.),('thinned',U,.6)]:
    m=len(V)
    eta=2*thin/m
    p=np.array([eta/2,eta/2,1-eta])
    P=matrices(V,thin,False)
    size=P.shape[-1]
    invariant=abs(P.mean(axis=2)-p[None,:,None]/size).max()
    depth=5 if m==2 else 3
    count,gap=short(P,p,depth)
    assert max(gap,invariant)<eps
    rows.append(dict(case=name,bases=m,eta=eta,swapped_limit=1/m,
        capacity=capacity(V,edges(m)).sum(),hidden=size,stationarity_error=invariant,
        depth=depth,words=count,word_error=gap))
    w=run(V,thin)
    add(name+' AA',(w[:,:2]==0).all(axis=1),p[0]**2)
    add(name+' ABBA',(w==[0,1,1,0]).all(axis=1),p[0]**4)
    add(name+' blank first',w[:,0]==2,p[2])
    add(name+' all blank',(w==2).all(axis=1),p[2]**4)
save('bankswap-data',rows)

# Independently compute every conditional two-letter distribution after physical swaps.
T=np.stack([matrices(U[:2],1.,swap).mean(axis=0) for swap in (False,True)])
cond=[]
for a,b in product(range(2),repeat=2):
    rates=[np.ones(2)@T[a,i]@T[b,j]@np.ones(2)/2 for i,j in product(range(2),repeat=2)]
    cond.append(dict(first_swap=a,second_swap=b,AA=rates[0],AB=rates[1],BA=rates[2],BB=rates[3],
                     repeat=rates[0]+rates[3]))
save('bankswap-check',cond)
assert abs(cond[2]['repeat'])<eps
# Continuous two-gate field simulation. No state transition kernel is used.
def controls(physical,clear=False):
    i=np.arange(N)
    start=rng.integers(2,size=N)
    bank=np.eye(2)[start]*(0 if clear else .5)
    marks=[]
    flags=[]
    for k in range(1 if clear else 2):
        target=start if k==0 else bank.argmax(1)
        g=rng.integers(2,size=N)
        z=U[g,target,:].conj()*np.exp(2j*np.pi*rng.random((N,1)))
        s=rng.integers(2,size=N)
        swap=rng.integers(2,size=N)
        frac=abs(np.einsum('ijk,ik->ij',U[s],z))**2
        if physical:frac=np.where(swap[:,None],frac[:,::-1],frac)
        bank+=frac
        paid=bank>=1-eps
        bank-=paid
        answer=paid.argmax(1)
        if clear:
            add('empty blank',~paid.any(axis=1),.5)
            return
        assert paid.sum(1).min()==1 and paid.sum(1).max()==1
        if not physical:answer=answer^swap
        if not physical and k==0:add('initial store predicts unswapped lamp',(answer^swap)==start,1.)
        marks.append(answer)
        flags.append(swap)
    hit=(flags[0]==1)&(flags[1]==0)&(marks[0]==marks[1])
    add('hardware' if physical else 'software',hit,0 if physical else .125)
controls(False)
controls(True)
controls(False,True)
save('bankswap-trials',trials)
p=(.95*.998)**2/8-.001
risk=[dict(pairs=128,cutoff=4,wave_upper=.001,photon_lower=p,
           false=binom.sf(3,128,.001),miss=binom.cdf(3,128,p))]
save('bankswap-risk',risk)
print(risk)
fig,(a,b)=figure('bankswap','What happens if the wires really move?')
m=np.arange(2,9)
a.plot(m,2/m,'o-',color=blue,label='Fixed connections')
a.plot(m,1/m,'o-',color=orange,label='Swaps available')
a.set(xlabel='Different binary bases',ylabel='Largest imitable absorption',
      title='Arbitrary finite local stores',ylim=(0,1.1))
a.legend()
x=np.arange(4)
b.bar(x-.17,[.5]*4,.34,label='Independent photons',color=green)
b.bar(x+.17,[r['repeat'] for r in cond],.34,label='Half-unit stores',color=blue)
b.set(xticks=x,xticklabels=['00','01','10','11'],title='Two bases at 45 degrees',
      xlabel='Physical swaps on the two gates (1 = yes)',ylabel='Probability of the same lamp twice',
      ylim=(0,.85))
b.legend(fontsize=9)
finish(fig,'bankswap')
