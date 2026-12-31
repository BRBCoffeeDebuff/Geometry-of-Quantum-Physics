"""65I. Independent propagation with an internal two-dimensional zero-energy register."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize
rng=np.random.default_rng(65009)
J=np.array([[6,10],[0,1]])/np.sqrt(137)
K=np.array([[10,-6],[1,0]])/np.sqrt(137)
R=np.array([[136,10],[10,1]])/137
simple=2/np.sqrt(27)
exact=84875/137**2.5


def apparatus(j,k):
    d=len(j)
    # Receipt, response, residual clock and register, input band, old clock and register.
    a=np.zeros((2,2,2,d,2,2,d))
    for band,old in np.ndindex(2,2):
        for y in range(2):
            weight=(-1)**(old*y)/np.sqrt(2)
            a[band,y,old,:,band,old,:]=weight*(np.eye(d) if old==band else j)
            if old!=band:
                a[old,y,band,:,band,old,:]=weight*k
    for b,y,l,r,c,i,h in zip(*np.nonzero(a)):
        assert b+l==c+i
    u=a.reshape(-1,4*d)
    assert abs(u.T@u-np.eye(4*d)).max()<1.e-10
    m=a.reshape(4,2*d,2,2*d)
    return np.stack([(m[:,:,0,:]+s*m[:,:,1,:])/np.sqrt(2) for s in [1,-1]])


def propagate(m,r,n,erase=False):
    # Unnormalized states sorted only by latest source sign. Receiver never sees it.
    d=len(r)
    state=[np.kron(np.eye(2)/4,r)]*2
    answers=[]
    for slot in range(n):
        score=0.
        carry=[0.,0.]
        for old,rho in enumerate(state):
            for s,t in enumerate(m):
                branches=t@rho@t.swapaxes(1,2)/2
                score+=(-1)**(old+s)*branches.trace(axis1=-2,axis2=-1)@np.array([1,-1,1,-1])
                carry[s]+=branches.sum(axis=0)
        if erase:
            mask=np.kron(np.ones((2,2)),np.eye(d))
            carry=[x*mask for x in carry]
        state=carry
        assert abs(np.trace(sum(state))-1)<1.e-9
        if slot:
            answers.append(score)
    return np.array(answers)


def sample(m,r,n,count):
    val,vec=np.linalg.eigh(r)
    register=vec.T[rng.choice(len(r),p=val,size=count)]
    old=rng.integers(2,size=count)
    x=(np.eye(2)[old,:,None]*register[:,None,:]).reshape(count,-1)
    total=np.zeros(count)
    for slot in range(n):
        sign=rng.integers(2,size=count)
        y=np.einsum('bcij,bj->bci',m[sign],x)
        prob=(y*y).sum(axis=-1)
        assert np.max(abs(prob.sum(axis=1)-1))<1.e-10
        pick=(rng.random(count)[:,None]>prob.cumsum(axis=1)).sum(axis=1)
        loc=(np.arange(count),pick)
        if slot:
            total+=1-2*(sign^previous^(pick%2))
        x=y[loc]/np.sqrt(prob[loc])[:,None]
        previous=sign
    return total/(n-1)


def receipt(z):
    # Previous receipt r, current memory level k. Control depends on both.
    angles=z.reshape(2,2)
    w=np.sin(angles)
    transition=np.zeros((4,4))
    for r,k in np.ndindex(2,2):
        transition[2*k+k,2*r+k]=.5
        transition[2*k+1-k,2*r+k]=.5*w[r,k]**2
        transition[2*(1-k)+k,2*r+k]=.5*(1-w[r,k]**2)
    p=np.linalg.solve(np.eye(4)-transition+1,np.ones(4)).reshape(2,2)
    return np.sin(angles.sum(axis=1))@((p*w).sum(axis=0))/2


def internal(z):
    u,_,v=np.linalg.svd(z.reshape(4,2),full_matrices=False)
    j,k=np.split(u@v,2)
    i=np.eye(2).ravel()
    r=np.linalg.solve(np.eye(4)+np.outer(i,i)-np.kron(j,j)-np.kron(k,k),i).reshape(2,2)
    return np.trace((k@r+r@k.T)@(k.T@j+j.T@k))/4


base=apparatus(np.array([[1/np.sqrt(3)]]),np.array([[np.sqrt(2/3)]]))
full=apparatus(J,K)
n=32
limit=.404+.383/(n-1)
rows=[]
for label,m,r,erase in [('single',base,np.ones((1,1)),False),('internal',full,R,False),
                         ('unprepared',full,np.eye(2)/2,False),('measured',full,R,True)]:
    scores=propagate(m,r,128,erase)
    if label=='single':
        assert np.max(abs(scores-simple))<1.e-8
    if label=='internal':
        assert np.max(abs(scores-exact))<1.e-8
    for i,x in enumerate(scores):
        rows.append(dict(design=label,slot=i+2,contrast=x,mean=np.mean(scores[:i+1])))
save('relaylimit-data',rows)
count=30000
observations=[]
for label in ('single','internal','delayed'):
    if label=='single':
        scores=sample(base,np.ones((1,1)),n,count)
        expected=simple
    elif label=='internal':
        scores=sample(full,R,n,count)
        expected=exact
    else:
        # Common-phase average of a product sign-basis measurement.
        f=np.cos(2*np.pi*rng.random((count,1)))
        noise=2*(rng.random((count,n))<(1+f)/2)-1
        scores=(noise[:,:-1]*noise[:,1:]).mean(axis=1)
        expected=.5
    observations.append(dict(device=label,expected=expected,observed=scores.mean(),
                             se=scores.std(ddof=1)/np.sqrt(count),bound=limit,
                             reject=int(scores.mean()>limit+.03)))
assert [s['reject'] for s in observations]==[0,0,1]
save('relaylimit-trials',observations)
search=[]
for i in range(10):
    fit=minimize(lambda z:-receipt(z),rng.uniform(.1,1.4,4),method='L-BFGS-B',
                 bounds=[(.001,np.pi/2-.001)]*4,options={'ftol':1.e-12})
    other=minimize(lambda z:-internal(z),rng.normal(size=8),method='BFGS',tol=1.e-8)
    search.append(dict(run=i,receipt=-fit.fun,receipt_success=int(fit.success),
                       internal=-other.fun,internal_success=int(other.success),
                       vector='/'.join(f'{a:.12g}' for a in other.x)))
save('relaylimit-search',search)
fig,(a,b)=figure('relaylimit','A memory with two directions at each energy')
devices=[('single','One direction',gray),('internal','Two directions',blue),
         ('measured','Register read each time',orange)]
for name,label,c in devices:
    z=[r for r in rows if r['design']==name and r['slot']<=16]
    a.plot([r['slot'] for r in z],[r['contrast'] for r in z],'.-',label=label,color=c)
a.set(xlabel='Pulse number',ylabel='Relative sign contrast',
      xticks=[2,4,6,8,10,12,14,16],ylim=(.33,.413))
a.legend(fontsize=8,loc='lower left')
n=np.arange(3,129)
b.plot(n,.404+.383/(n-1),color=green,label='Certified upper bound')
b.axhline(.404,ls=':',color=green,label='Upper limit as length grows')
b.axhline(exact,color=blue,label='Explicit two-direction example')
b.axhline(simple,color=gray,ls='--',label='Constant angle')
b.set(xlabel='Pulses per block',ylabel='Mean contrast',ylim=(.38,.61))
b.legend(fontsize=8,loc='upper right')
finish(fig,'relaylimit')
